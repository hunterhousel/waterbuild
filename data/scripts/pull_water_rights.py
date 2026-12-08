"""Pull points of diversion for water rights owned by the pilot cities."""
from common import arcgis_query, write_geojson, today
from cities import CITIES

URL = "https://services.arcgis.com/ZzrwjTRez6FJiOq4/arcgis/rest/services/Utah_Points_of_Diversion/FeatureServer/0"

out = []
for key, c in CITIES.items():
    names = ",".join("'" + o.replace("'", "''") + "'" for o in c["owners"])
    feats = arcgis_query(URL, f"OWNER IN ({names})")
    for f in feats:
        f["properties"]["city"] = key
    print(f"{c['name']}: {len(feats)} points of diversion")
    out.extend(feats)
write_geojson("water_rights_pods.geojson", out, {"source": URL, "pulled": today(),
              "note": "One row per point of diversion. A water right can have several points, and one point can serve several rights."})
