"""Build the public source layer with a precision field.

Policy (see METHODS.md, "Where we put sources"): exact points only for tunnels,
surface intakes, reservoirs and treatment plants. Wells and springs are shown as
zones 500 m to 1 km across, never as points. Zone centers are snapped to a
0.005 degree grid (about 400 x 550 m) so a zone around one well does not reveal it.
Unplaced sources get no geometry at all.
"""
import csv
import json
import math
from common import ROOT, OUT, write_geojson, today

GRID = 0.005
R_MIN, R_MAX, MARGIN = 500, 1000, 250
LAT0 = 40.5

clusters = {f["properties"]["source_id"]: f["geometry"]["coordinates"]
            for f in json.loads((OUT / "municipal_sources.geojson").read_text())["features"]}
pods = {f["properties"]["OBJECTID"]: f for f in json.loads((OUT / "water_rights_pods.geojson").read_text())["features"]}


def m(p):
    return p[0] * 111320 * math.cos(math.radians(LAT0)), p[1] * 110540


def circle(c, r, n=48):
    kx, ky = 111320 * math.cos(math.radians(c[1])), 110540
    ring = [[round(c[0] + r * math.cos(2 * math.pi * i / n) / kx, 5),
             round(c[1] + r * math.sin(2 * math.pi * i / n) / ky, 5)] for i in range(n)]
    return {"type": "Polygon", "coordinates": [ring + [ring[0]]]}


def zone(points, anchor=None, r_min=R_MIN):
    """Snap the center of points (and anchor) to the grid; radius covers all points plus margin."""
    pts = points + ([anchor] if anchor else [])
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    # try the four grid nodes around the center; keep the one needing the smallest zone
    nodes = [[(math.floor(cx / GRID) + i) * GRID, (math.floor(cy / GRID) + j) * GRID] for i in (0, 1) for j in (0, 1)]
    # full margin when the zone hides one site; a smaller one when it spans several
    margin = MARGIN if len(points) <= 1 else 100
    need, c = min((max(math.dist(m(n), m(p)) for p in pts) + margin, n) for n in nodes)
    c = [round(c[0], 3), round(c[1], 3)]
    if need > R_MAX:
        raise ValueError(f"points need a {need:.0f} m zone, over the {R_MAX} m limit")
    r = max(r_min, min(R_MAX, math.ceil(need / 50) * 50))
    return circle(c, r), r


S = []  # one row per source


def add(pwsid, sdwis_id, name, kind, role, precision, confidence, basis, geom=None, radius=None, note=""):
    S.append(dict(pwsid=pwsid, sdwis_id=sdwis_id, name=name, kind=kind, role=role, precision=precision,
                  confidence=confidence, zone_radius_m=radius, basis=basis, note=note, geometry=geom))


def zadd(*a, pts, anchor=None, r_min=R_MIN, **k):
    # zones resting on a place name alone, or shared by sources of unknown location, use the full 1 km
    if not pts:
        r_min = R_MAX
    g, r = zone(pts, anchor, r_min)
    add(*a, geom=g, radius=r, **k)


L, P = "UTAH25015", "UTAH22011"
# ---------------- Lehi ----------------
zadd(L, "WS001", "500 West Well", "well", "primary", "approximate", "low",
     pts=[clusters["lehi-028"]],
     basis="Name: 500 West (Lehi street grid). Three drilled city well sites lie within 150 m of 500 West; this zone covers lehi-028, whose state well log (Well ID 3339) is the oldest of the three, matching the low EPA source number WS001.",
     note="Alternates on 500 West: lehi-158 (Well ID 29316), lehi-015 (Well ID 438124).")
zadd(L, "WS007", "1200 East Well", "well", "primary", "approximate", "low",
     pts=[clusters["lehi-029"]],
     basis="Name: 1200 East (Lehi street grid). Four drilled sites lie within 160 m of 1200 East; this zone covers lehi-029, whose well log (Well ID 3349) is the oldest, and close in number to the 500 West well's.",
     note="Alternates on 1200 East: lehi-012, lehi-013, lehi-116.")
zadd(L, "WS013", "Airport Well", "well", "primary", "approximate", "medium",
     pts=[clusters[k] for k in ("lehi-016", "lehi-019", "lehi-005")], anchor=[-111.835488, 40.4118947],
     basis="Name: 'Lehi Airport (historical)' in the USGS place names (UGRC GNIS layer). The zone covers the place and the three drilled city well sites within 550 m of it.")
zadd(L, "WS015", "Mitchells Hollow Well", "well", "primary", "approximate", "low",
     pts=[], anchor=[-111.8154873, 40.3899507],
     basis="Name: 'Mitchells Hollow' (valley) in the USGS place names. No drilled city well site lies within 800 m, so the zone rests on the place name alone.")
for i, n, why in [("WS010", "Dry Creek Well", "Dry Creek crosses Lehi for about 10 km with four drilled city well sites near it, more than 3 km apart. No single zone under 1 km fits."),
                  ("WS014", "Gray Well", "The name is a person's, not a place. No public location clue."),
                  ("WS016", "Lehi Sand Pit Well", "No place record for 'Sand Pit' in Lehi. City plans mention a Sand Pit tank but give no location.")]:
    add(L, i, n, "well", "primary", "unplaced", "none", why)
pts = [pods[o]["geometry"]["coordinates"] for o in range(274129, 274142)]
assert all(pods[o]["properties"]["WRNUM"] == "55-4296" for o in range(274129, 274142))
for i, n in [("WS005", "School House Spring"), ("WS006", "Hamongog Spring"), ("WS008", "Birch Spring")]:
    zadd(L, i, n, "spring", "primary", "approximate", "medium", pts=pts,
         basis="One shared zone around the 13 points of water right 55-4296, 'School House Birch Hamongog Spring'.")
add(L, "WS017", "Central Utah WCD - Utah Valley (purchased)", "purchased", "primary", "unplaced", "none",
    "Purchased wholesale water. Shown as a conveyance path, not a point. See data/CONVEYANCE_CUWCD_LEHI.md.")

# ---------------- Park City ----------------
for i, n, cid, why in [("WS001", "Judge Tunnel", "park_city-005", "Water right 35-4704 'Judge Tunnel (or Anchor Tunnel)'."),
                       ("WS006/WS008", "Spiro Tunnel", "park_city-011", "Water right 35-2708 'Spiro Tunnel', the tunnel diversion point.")]:
    add(P, i, n, "tunnel", "primary", "exact", "high", why, geom={"type": "Point", "coordinates": clusters[cid]},
        note="EPA SDWIS lists this source inactive; the 2026 report says the 3Kings WTP treats it. Following the report.")
add(P, "WS011", "Jordanelle SSD (purchased)", "tunnel (purchased)", "primary", "exact", "medium",
    "Placed at the Ontario No. 2 Drain Tunnel (Park City water right 55-12433), which the 2026 report names as JSSD's source.",
    geom={"type": "Point", "coordinates": clusters["park_city-035"]}, note="Water is bought from JSSD and treated at its Keetley WTP.")
zadd(P, "WS003", "Thiriot Springs", "spring", "primary", "approximate", "high", pts=[clusters["park_city-002"]],
     basis="Water rights name 'Theriot Spring' at one legal location.",
     note="EPA SDWIS lists this source inactive; the 2026 report says the 3Kings WTP treats it. Following the report.")
zadd(P, "WS005", "Park Meadows Well", "well", "primary", "approximate", "high", pts=[clusters["park_city-001"]],
     basis="Water right 35-5463 'Park Meadows Well', Well ID 2455.")
for i, n in [("WS007", "Middle School Well"), ("WS010", "Divide Well")]:
    zadd(P, i, n, "well", "primary", "approximate", "low", pts=[clusters["park_city-003"]], r_min=R_MAX,
         basis="One shared zone for both wells, around the only unnamed drilled city well in active municipal rights (Well ID 2002, section 4, T2S R4E). A USGS groundwater report places the Middle School Well in that section (search result only; report not read in full).",
         note="The Divide Well's location is not published; it may lie outside this zone.")
zadd(P, "WS013", "Rockport Reservoir Intake (Weber River)", "surface intake", "primary", "approximate", "medium",
     pts=[], anchor=[-111.37383, 40.7534],
     basis="The 2026 report says the water is taken from the Weber River upstream of Rockport Reservoir. Mountain Regional Water describes pumping from near the Rockport inlet. The zone sits where the Weber River enters the reservoir in USGS NHD.",
     note="Intakes are exact under our policy, but no exact intake location is published, so this one is a zone.")
add(P, "WS014", "Summit Water Distribution Co (purchased)", "purchased", "secondary", "unplaced", "none",
    "Secondary connection, not a primary source. Not in the 2026 report.")

# one feature per distinct geometry; shared zones list all their sources
feats, seen = [], {}
for s in S:
    if not s["geometry"]:
        continue
    key = json.dumps(s["geometry"])
    props = {k: v for k, v in s.items() if k != "geometry"}
    if key in seen:
        f = seen[key]["properties"]
        f["name"] += "; " + s["name"]
        f["sdwis_id"] += "; " + s["sdwis_id"]
        f["shared"] = True
    else:
        seen[key] = {"type": "Feature", "geometry": s["geometry"], "properties": {**props, "shared": False}}
        feats.append(seen[key])
write_geojson("sources_public.geojson", feats, {"built": today(), "policy": "Exact points only for tunnels, intakes, reservoirs and treatment plants. Wells and springs are zones of 500 m to 1 km, centers snapped to a 0.005 degree grid. Unplaced sources have no geometry."})
with open(ROOT / "data" / "sdwis" / "source_precision.csv", "w", newline="") as f:
    w = csv.DictWriter(f, [k for k in S[0] if k != "geometry"])
    w.writeheader()
    w.writerows({k: v for k, v in s.items() if k != "geometry"} for s in S)
from collections import Counter
for p in (L, P):
    print(p, dict(Counter(s["precision"] for s in S if p == s["pwsid"])))
for s in S:
    print(f"  {s['pwsid'][-5:]} {s['name']:<42} {s['precision']:<11} {s['confidence']:<6} r={s['zone_radius_m']}")
