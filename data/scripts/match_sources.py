"""Match each active SDWIS / CCR source to a cluster in municipal_sources.geojson.

Order of evidence: (1) source name in the water right SOURCE text, (2) Well ID (WIN),
(3) nearest location. SDWIS publishes no source coordinates, so step 3 was never
possible; nothing here is placed by guess.

match levels:
  exact     name (or name + Well ID) points to one physical site
  likely    name evidence, but several candidate sites or an indirect link
  unmatched no evidence ties the source to a site; no coordinates are given
Matches are hand-checked against the evidence noted in each row. Re-run after
cluster_sources.py; the script fails loudly if a cluster no longer holds the
water right it is matched on.
"""
import csv
import json
from common import ROOT, OUT, write_geojson, today

S = lambda *ids: list(ids)
MATCHES = [
    # ---- Lehi (UTAH25015), 2025 CCR: 7 wells, 3 springs, CUWCD ----
    *[dict(pwsid="UTAH25015", sdwis_id=i, name=n, kind="well", role="primary", level="unmatched",
           cluster=None, candidates=[], via_right=None,
           evidence="No water right names this well and SDWIS has no coordinates. 41 Lehi clusters hold a drilled well (Well ID); none can be tied to this name.")
      for i, n in [("WS001", "500 West Well"), ("WS007", "1200 East Well"), ("WS013", "Airport Well"),
                   ("WS014", "Gray Well"), ("WS016", "Lehi Sand Pit Well")]],
    dict(pwsid="UTAH25015", sdwis_id="WS010", name="Dry Creek Well", kind="well", role="primary", level="unmatched",
         cluster=None, candidates=[], via_right=None,
         evidence="Right 55-6925 'Dry Creek (Bull River Ditch)' is a surface irrigation diversion, not this well. No other name evidence."),
    dict(pwsid="UTAH25015", sdwis_id="WS015", name="Mitchells Hollow Well", kind="well", role="primary", level="unmatched",
         cluster=None, candidates=[], via_right=None,
         evidence="Right 55-12415 'Mitchell Springs' is a spring for irrigation, not this well. No other name evidence."),
    *[dict(pwsid="UTAH25015", sdwis_id=i, name=n, kind="spring", role="primary", level="likely",
           cluster=None, candidates=[f"lehi-{k}" for k in range(144, 157)], via_right="55-4296",
           evidence="Right 55-4296 'School House Birch Hamongog Spring' (perfected, municipal) names all three springs on 13 points about 1.2 km across, sections 7 and 8, T4S R2E. The data does not say which point is which spring.")
      for i, n in [("WS005", "School House Spring"), ("WS006", "Hamongog Spring"), ("WS008", "Birch Spring")]],
    dict(pwsid="UTAH25015", sdwis_id="WS017", name="Central Utah WCD - Utah Valley (purchased)", kind="purchased", role="primary",
         level="unmatched", cluster=None, candidates=[], via_right=None,
         evidence="Wholesale water from UTAH25112. Not a Lehi-owned diversion, so there is no site in the city's water rights. Conveyance path is task 3."),

    # ---- Park City (UTAH22011), 2026 report (2025 data): 8 sources ----
    dict(pwsid="UTAH22011", sdwis_id="WS001", name="Judge Tunnel", kind="tunnel", role="primary", level="exact",
         cluster="park_city-005", candidates=["park_city-048"], via_right="35-4704",
         evidence="Right 35-4704 'Judge Tunnel(or Anchor Tunnel)'. Right 35-3340 'Underground Water - Judge Tunnel' gives the same survey corner (SE cor. sec 21 = SW cor. sec 22, T2S R4E) but plots about 120 m away as park_city-048.",
         epa_conflict="SDWIS lists WS001 inactive since 2013-12-12; the 2026 report says the 3Kings WTP treats Judge Tunnel water."),
    dict(pwsid="UTAH22011", sdwis_id="WS006/WS008", name="Spiro Tunnel", kind="tunnel", role="primary", level="exact",
         cluster="park_city-011", candidates=[], via_right="35-2708",
         evidence="Right 35-2708 'Spiro Tunnel': the one Surface point is the tunnel diversion. Its 8 Rediversion points downstream (re-diverting released water) are not the source.",
         epa_conflict="SDWIS lists WS006 and WS008 inactive since 2019-09-27; the 2026 report says the 3Kings WTP treats Spiro Tunnel water."),
    dict(pwsid="UTAH22011", sdwis_id="WS003", name="Thiriot Springs", kind="spring", role="primary", level="exact",
         cluster="park_city-002", candidates=[], via_right="35-11077",
         evidence="One legal location (S650 W1450 E4 08 2S 4E) named 'Theriot/Theroit Spring' on rights 35-10628, 35-10629, 35-10630, 35-8491 and 35-11077 (typed Spring on 35-11077).",
         epa_conflict="SDWIS lists WS003 inactive since 2023-12-01; the 2026 report says the 3Kings WTP treats Thiriot Springs water."),
    dict(pwsid="UTAH22011", sdwis_id="WS013", name="Rockport Reservoir Intake (Weber River)", kind="surface intake", role="primary",
         level="unmatched", cluster=None, candidates=[], via_right=None,
         evidence="No active Park City right names Rockport or the Weber River. The report cites Weber Basin's Surface Water Source Protection Plan, so the water right is probably not the city's."),
    dict(pwsid="UTAH22011", sdwis_id="WS005", name="Park Meadows Well", kind="well", role="primary", level="exact",
         cluster="park_city-001", candidates=[], via_right="35-5463",
         evidence="Right 35-5463 'Park Meadows Well' at S70 W30 NE 08 2S 4E, Well ID 2455 (state well log, owner Park City Municipal Corporation)."),
    *[dict(pwsid="UTAH22011", sdwis_id=i, name=n, kind="well", role="primary", level="unmatched",
           cluster=None, candidates=["park_city-003"], via_right=None,
           evidence="No water right names this well. park_city-003 holds an unnamed drilled city well (Well ID 2002, N648 W180 SE 04 2S 4E) that could be this well or the other; not enough to choose.")
      for i, n in [("WS007", "Middle School Well"), ("WS010", "Divide Well")]],
    dict(pwsid="UTAH22011", sdwis_id="WS011", name="Jordanelle SSD (purchased)", kind="purchased", role="primary", level="likely",
         cluster="park_city-035", candidates=[], via_right="55-12433",
         evidence="The report says JSSD water is conveyed through the Ontario No. 2 Drain Tunnel. Park City owns right 55-12433 'Ontarion Drain Tunnel #2' at that site. The site marks the tunnel; the water is bought from JSSD and treated at its Keetley WTP."),
    dict(pwsid="UTAH22011", sdwis_id="WS014", name="Summit Water Distribution Co (purchased)", kind="purchased", role="secondary",
         level="unmatched", cluster=None, candidates=[], via_right=None,
         evidence="Active in SDWIS, not in the 2026 report. Treated as a secondary connection, not a primary source."),
]

clusters = {f["properties"]["source_id"]: f for f in json.loads((OUT / "municipal_sources.geojson").read_text())["features"]}
feats, rows = [], []
for m in MATCHES:
    m.setdefault("epa_conflict", "")
    for cid in ([m["cluster"]] if m["cluster"] else []) + m["candidates"]:
        assert cid in clusters, f"{m['name']}: cluster {cid} missing"
        if m["via_right"] and cid == m["cluster"]:
            assert m["via_right"] in clusters[cid]["properties"]["rights"], f"{m['name']}: {cid} lost right {m['via_right']}"
    rows.append({**m, "candidates": ";".join(m["candidates"])})
    if m["cluster"]:  # location comes from the water right, never estimated
        feats.append({"type": "Feature", "geometry": clusters[m["cluster"]]["geometry"],
                      "properties": {k: v for k, v in m.items()}})

with open(ROOT / "data" / "sdwis" / "source_matches.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
write_geojson("../../../data/derived/matched_sources.geojson", feats, {"built": today(), "note": "Only sources matched to a single site. Location = centroid of the water-right cluster. Unmatched sources are in data/sdwis/source_matches.csv with no coordinates."})
from collections import Counter
for p in ("UTAH25015", "UTAH22011"):
    print(p, dict(Counter(m["level"] for m in MATCHES if m["pwsid"] == p and m["role"] == "primary")),
          "| secondary:", sum(m["role"] == "secondary" for m in MATCHES if m["pwsid"] == p))
