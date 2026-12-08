"""Pull EPA SDWIS facility rows (WATER_SYSTEM_FACILITY) for the pilot systems
from the Envirofacts REST API. Saves raw JSON plus a source-only CSV."""
import csv
import json
from common import ROOT, get_json
from cities import CITIES

API = "https://data.epa.gov/efservice/WATER_SYSTEM_FACILITY/PWSID/{}/JSON"
OUT = ROOT / "data" / "sdwis"
OUT.mkdir(parents=True, exist_ok=True)
FIELDS = ["pwsid", "facility_id", "state_facility_id", "facility_name", "facility_type_code",
          "facility_activity_code", "facility_deactivation_date", "is_source_ind", "water_type_code",
          "availability_code", "seller_pwsid", "seller_pws_name"]

rows = []
for key, c in CITIES.items():
    data = get_json(API.format(c["dwsysnum"]))
    (OUT / f"wsf_{c['dwsysnum']}.json").write_text(json.dumps(data, indent=1))
    src = [r for r in data if r["is_source_ind"] == "Y"]
    print(f"{c['name']}: {len(data)} facilities, {len(src)} sources ({sum(r['facility_activity_code']=='A' for r in src)} active)")
    rows += src
with open(OUT / "sources.csv", "w", newline="") as f:
    w = csv.DictWriter(f, FIELDS, extrasaction="ignore")
    w.writeheader()
    w.writerows(sorted(rows, key=lambda r: (r["pwsid"], r["facility_activity_code"], r["state_facility_id"])))
