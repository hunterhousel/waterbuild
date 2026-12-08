"""Pull culinary water service area polygons for the pilot cities."""
from common import arcgis_query, write_geojson, today
from cities import CITIES

URL = "https://services.arcgis.com/ZzrwjTRez6FJiOq4/arcgis/rest/services/CulinaryWaterServiceAreas/FeatureServer/0"

fids = ",".join(str(c["service_area_fid"]) for c in CITIES.values())
feats = arcgis_query(URL, f"FID IN ({fids})", out_fields="FID,WRENAME,DWNAME,DWSYSNUM,SYSTEMTYPE,COUNTY,BASIN,SUBAREANAM,WRLINK,DATASOURCE,SOURCEDATE,EDITDATE,STATUS")
by_fid = {c["service_area_fid"]: k for k, c in CITIES.items()}
for f in feats:
    p = f["properties"]
    p["city"] = by_fid[p["FID"]]
    assert p["DWSYSNUM"] == CITIES[p["city"]]["dwsysnum"], p
write_geojson("service_areas.geojson", feats, {"source": URL, "pulled": today()})
