"""Filter city-owned points of diversion to active municipal rights and cluster
points within ~50 m into single physical sources.

Codes come from the Division of Water Rights WRPOD field definitions
(https://waterrights.utah.gov/gisinfo/wrpod.htm, revised 2026-03-24):
  SUMMARY_ST: A=Approved, P=Perfected, T=Terminated, U=Unapproved
  USES: D=Domestic, I=Irrigation, M=Municipal, S=Stock, P=Power, X=Mining
  TYPE: UNDERGROUND = wells, tunnels, sumps and underground drains;
        POINT TO POINT = not a developed diversion (stock watering on a stream segment).
"""
import json
import math
from collections import Counter
from common import OUT, write_geojson, today

RADIUS_M = 50
ACTIVE = {"A", "P"}
DROP_TYPES = {"Abandonded Well", "Point to Point"}   # "Abandonded" is the source's spelling


def keep(p):
    return p["SUMMARY_ST"] in ACTIVE and "M" in (p["USES"] or "") and p["TYPE"] not in DROP_TYPES


def to_m(lon, lat, lat0):
    return lon * 111320 * math.cos(math.radians(lat0)), lat * 110540


def cluster(feats):
    lat0 = sum(f["geometry"]["coordinates"][1] for f in feats) / len(feats)
    xy = [to_m(*f["geometry"]["coordinates"], lat0) for f in feats]
    parent = list(range(len(feats)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i in range(len(xy)):
        for j in range(i + 1, len(xy)):
            if math.dist(xy[i], xy[j]) <= RADIUS_M:
                parent[find(i)] = find(j)
    groups = {}
    for i in range(len(feats)):
        groups.setdefault(find(i), []).append(feats[i])
    return list(groups.values())


def inside(pt, ring):
    x, y = pt
    c = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def kind(types):
    t = set(types)
    if t <= {"Underground"}:
        return "well or tunnel"
    if t <= {"Spring"}:
        return "spring"
    if t <= {"Surface", "Rediversion"}:
        return "surface"
    return "mixed: " + "/".join(sorted(t))


pods = json.loads((OUT / "water_rights_pods.geojson").read_text())["features"]
areas = {f["properties"]["city"]: f["geometry"] for f in json.loads((OUT / "service_areas.geojson").read_text())["features"]}

out = []
for city in ("lehi", "park_city"):
    allc = [f for f in pods if f["properties"]["city"] == city]
    kept = [f for f in allc if keep(f["properties"])]
    groups = cluster(kept)
    poly = areas[city]
    rings = [poly["coordinates"][0]] if poly["type"] == "Polygon" else [p[0] for p in poly["coordinates"]]
    for n, g in enumerate(sorted(groups, key=lambda g: -len(g))):
        xs = [f["geometry"]["coordinates"] for f in g]
        cx, cy = sum(x for x, _ in xs) / len(xs), sum(y for _, y in xs) / len(xs)
        ps = [f["properties"] for f in g]
        out.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [cx, cy]}, "properties": {
            "city": city, "source_id": f"{city}-{n+1:03d}", "kind": kind(p["TYPE"] for p in ps),
            "n_points": len(ps), "n_rights": len({p["WRNUM"] for p in ps}),
            "rights": sorted({p["WRNUM"] for p in ps}),
            "pod_objectids": sorted(p["OBJECTID"] for p in ps),
            "types": dict(Counter(p["TYPE"] for p in ps)),
            # CFS and ACFT belong to the water right and repeat on each of its points,
            # so take one value per right, never a sum over points.
            "max_cfs": max(p["CFS"] or 0 for p in ps),
            "rights_acft": round(sum({p["WRNUM"]: p["ACFT"] or 0 for p in ps}.values()), 2),
            "wins": sorted({p["WIN"] for p in ps if p["WIN"]}),
            "drilled_well": any(p["WIN"] and p["TYPE"] == "Underground" for p in ps),
            "sources_text": sorted({p["SOURCE"] for p in ps})[:5],
            "in_service_area": any(inside((cx, cy), r) for r in rings),
        }})
    print(f"{city}: {len(allc)} points -> {len(kept)} active municipal points ({len({f['properties']['WRNUM'] for f in kept})} rights) -> {len(groups)} clusters")

write_geojson("municipal_sources.geojson", out, {
    "pulled_from": "water_rights_pods.geojson", "built": today(), "cluster_radius_m": RADIUS_M,
    "filter": "SUMMARY_ST in (A,P), USES contains M, TYPE not Abandoned Well or Point to Point",
    "note": "Single-linkage clusters: points chained within 50 m merge. Simplified; one cluster is not proof of one physical source."})
