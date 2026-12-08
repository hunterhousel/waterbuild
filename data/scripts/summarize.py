"""Print record counts and samples for the pulled water layer data."""
import json
from collections import Counter
from common import OUT

def load(n):
    return json.loads((OUT / n).read_text())

sa = load("service_areas.geojson")
print("SERVICE AREAS")
for f in sa["features"]:
    p = f["properties"]
    print(f"  {p['DWNAME']} ({p['DWSYSNUM']}), {p['COUNTY']} Co., basin {p['BASIN']}, geometry {f['geometry']['type']}")

pods = load("water_rights_pods.geojson")["features"]
print("\nWATER RIGHTS (points of diversion)")
for city in ("lehi", "park_city"):
    fs = [f["properties"] for f in pods if f["properties"]["city"] == city]
    nogeo = sum(1 for f in pods if f["properties"]["city"] == city and not f.get("geometry"))
    print(f"\n  {city}: {len(fs)} points, {len({p['WRNUM'] for p in fs})} unique water rights, {nogeo} without location")
    for fld in ("TYPE", "STATUS", "TYPE_OF_RIGHT", "SOURCE"):
        print(f"    {fld}: {Counter(p[fld] for p in fs).most_common(6)}")
    uses = Counter(u for p in fs for u in (p["USES"] or "").split() )
    print(f"    USES codes: {uses.most_common(8)}")
    pr = sorted(p["PRIORITY"] for p in fs if p["PRIORITY"])
    print(f"    PRIORITY range: {pr[0] if pr else None} to {pr[-1] if pr else None}")
    for p in fs[:3]:
        print("    sample:", {k: p[k] for k in ("WRNUM","STATUS","TYPE","PRIORITY","USES","CFS","ACFT","SOURCE","LOCATION")})

print("\nFLOWLINES")
for b in ("provo", "weber"):
    fl = load(f"flowlines_{b}.geojson")
    print(f"  {b}: {len(fl['features'])} flowlines upstream of {fl['metadata']['anchor']}; sample props {fl['features'][0]['properties']}")
