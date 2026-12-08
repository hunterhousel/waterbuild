"""Pull NHDPlus V2 flowlines upstream of each basin's outlet gauge, via USGS NLDI."""
from common import get_json, write_geojson, today
from cities import BASINS

NLDI = "https://api.water.usgs.gov/nldi/linked-data/nwissite"

for key, b in BASINS.items():
    site = get_json(f"{NLDI}/{b['gauge']}")["features"][0]["properties"]
    print(f"{key}: anchor {site['identifier']} {site['name']} comid {site['comid']}")
    fl = get_json(f"{NLDI}/{b['gauge']}/navigation/UT/flowlines", {"distance": 9999}, timeout=300)
    feats = fl["features"]
    for f in feats:
        f["properties"]["basin"] = key
    write_geojson(f"flowlines_{key}.geojson", feats, {
        "source": f"{NLDI}/{b['gauge']}/navigation/UT/flowlines?distance=9999",
        "pulled": today(), "anchor": site["name"], "anchor_comid": site["comid"]})
    basin = get_json(f"{NLDI}/{b['gauge']}/basin", {"simplified": "false"}, timeout=300)
    write_geojson(f"basin_{key}.geojson", basin["features"], {
        "source": f"{NLDI}/{b['gauge']}/basin", "pulled": today(), "anchor": site["name"]})
