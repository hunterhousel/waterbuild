# Clustered water-right sources vs. Consumer Confidence Reports

Built 2026-12-08 by `data/scripts/cluster_sources.py` -> `public/data/water/municipal_sources.geojson`.

Filter: summary status A (Approved) or P (Perfected), use codes include M (Municipal), point type not Abandoned Well or Point to Point. Codes from https://waterrights.utah.gov/gisinfo/wrpod.htm (revised 2026-03-24). Points within 50 m are chained into one cluster (single linkage).

| | Lehi: 2025 CCR (2024 data) | Lehi: our clusters | Park City: CCR | Park City: our clusters |
|---|---|---|---|---|
| Active municipal rights / points | | 147 rights, 621 points | | 15 rights, 73 points |
| Clusters (50 m) | | 158 | | 48 |
| **Wells** | **7** | 125 underground clusters; **41** with a Well ID (drilled) | not read (site blocks download) | 14 underground clusters; **2** with a Well ID (3 IDs) |
| **Springs** | **3** | 0 typed Spring (state files springs as surface or underground); 33 clusters whose right text names a spring | not read | 1 typed Spring (Thiriot); 40 clusters whose right text names a spring |
| **Tunnels** | 0 | 0 | not read | Named in rights: Spiro, Judge (or Anchor), Ontario Drain #2 |
| **Surface (own rights)** | not listed as its own | 24 surface clusters | not read | 31 surface clusters; East Canyon Reservoir rights |
| **Purchased water** | Central Utah Water Conservancy District (surface) | not in data (wholesale water is not a Lehi-owned right) | not read | not in data |

Quote, Lehi 2025 report: "Our water sources include seven (7) wells, three (3) springs and Central Utah Water Conservancy District provides Lehi City with surface water."
Source: https://www.lehi-ut.gov/media/yvyjg0mv/2025-lehi-water-quality-report.pdf (downloaded 2026-12-08).

Park City: parkcity.gov answered HTTP 403 to every document request from this pipeline. The report has to be supplied by hand.

## Why the counts don't match
- A municipal right lists every permitted point, including proposed wells never drilled ("Underground Water Wells (14)", "1 existing 3 proposed"). Clusters count paper locations.
- "Municipal" use is not the same as drinking water. A city's municipal rights can also feed its pressurized irrigation system. Not yet checked for Lehi.
- Many small rights were bought from private wells and changed to municipal use; their old well sites remain as points.
- Springs are under-typed: the state's Spring type is rarely used; spring sources show up as Surface or Underground.
- Purchased wholesale water never appears in a city's own water rights.
- A Well ID marks a well with a state well log, which is the best sign of a real, drilled well. It still includes wells that are not culinary sources.
