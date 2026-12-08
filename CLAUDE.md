# Upstream Utah

A map-first information hub for people making construction and development decisions in Utah. It is built as independent **layers** on one shared map. Each layer ships on its own and is useful (and postable) by itself.

Owner: Hunter. This is a nights-and-weekends project. Sessions are often short and far apart, so always read "Current status" below before starting, and update it before ending.

## Vision

Answer, for any place in Utah: where does the water come from, what is this parcel, can I build on it, what is being built nearby, and what will it cost to connect.

- The **water layer** is the free, shareable front door (built for X and LinkedIn).
- **Parcels and buildability** are the useful core for developers, brokers, GCs and lenders.
- Long-term target user: someone deciding whether a site is worth pursuing, especially small bay flex industrial and commercial land.

## Layers (build in this order)

1. **Water**: service areas, sources (wells, springs, surface intakes), water rights, rivers and canals, snowpack. Hook: trace any address back to the snow that fills its tap.
2. **Parcels**: statewide parcel records (size, value, use). Start with Utah County, then Summit and Wasatch.
3. **Buildability**: zoning, sewer and power proximity, flood zones, slope. Answers "can I build here?"
4. **Activity**: building permits and where construction is happening.
5. **Costs**: impact fees and connection fees by city.

Do not start a layer until the one before it is shipped and deployed. "Shipped" means live on the deploy URL with a methods note.

## Data sources

Find the current endpoints for each source, then record the exact URL, the date pulled and any license notes in `data/SOURCES.md`. Never invent an endpoint. If one can't be reached, stop and say so.

| Layer | Source | Notes |
|---|---|---|
| Water | UGRC Culinary Water Service Areas | Address to water provider |
| Water | Utah Division of Water Rights, points of diversion | Search by owner (e.g. "Lehi City") to find a city's wells and springs with flow and priority date. Exact drinking-water source locations are often withheld for security, so this is the workaround. |
| Water | Utah Division of Drinking Water, plus each system's Consumer Confidence Report | Source mix and verification |
| Water | USGS NHDPlus / NHD flowlines, NLDI | Rivers and upstream tracing |
| Water | UGRC canals and aqueducts | Lets trace lines follow real conveyance |
| Water | NRCS SNOTEL | Snowpack, daily |
| Water | USGS stream gauges | Live flow, about every 15 minutes |
| Water | Bureau of Reclamation, Utah Division of Water Resources | Reservoir storage |
| Parcels | UGRC statewide parcels (LIR) | Owner names may be missing in some counties |
| Buildability | City zoning maps, FEMA flood maps | No statewide zoning layer exists, so zoning is gathered city by city |
| Activity | Kem C. Gardner Policy Institute permit data | Check terms of use |

## Stack

- Frontend: Vite + vanilla TypeScript (or Next.js if routing gets real), MapLibre GL, deck.gl for animated lines.
- Data: Python scripts in `/data/scripts`, output to static GeoJSON or PMTiles in `/public/data`. Prefer static files over a backend.
- Live data: a scheduled job (GitHub Actions or a Cloudflare Worker cron) that writes small JSON snapshots. The browser never calls government APIs directly.
- Deploy: Vercel or Cloudflare Pages, deployed on every push to main.
- Starting point: `prototype/upstream.html` is the first visual prototype (Natural Earth rivers, hand-placed Wasatch streams, sample sourcing). Port its look and interaction, not its data.

## Design rules

Reference: headwatts.rmcentush.com (the US power version that inspired this).

1. **One headline number per view.** Like "38% coal." For water, something like "71% Uinta snowmelt" or "This water fell as snow about 14 months ago."
2. **Lines follow real paths.** Trace along actual rivers, canals and pipelines. Never straight lines or decorative arcs in the shipped product.
3. **Typical day, right now.** Show today against a normal day for this date when live data is thin.
4. **Restraint.** Few colors, fine lines, lots of air. The map is the picture. Color by source type: snowmelt blue, reservoir teal, groundwater amber, imported project water violet.
5. **Works on a phone.** Most people will open it from a social post.
6. **Copy:** plain and short. No em dashes anywhere in user-facing text.

## How to work

- One job per session. Don't build several layers or features at once.
- **Data before design.** After any data pull, stop and show record counts plus a sample before building on it.
- Check facts against primary sources (CCRs, district reports). Water professionals will scrutinize this, so accuracy beats coverage.
- Label anything estimated or simplified, both in the UI and in the methods page.
- Keep a `METHODS.md` that becomes the public "How this works" page.
- Commit small, with clear messages.

## Current status

_Update this section at the end of every session._

- 2026-12-08 (session 4, done): Location policy added: `precision` (exact / approximate / unplaced) and `confidence` on every source; wells and springs are 500 m to 1 km grid-snapped zones (`data/scripts/build_source_zones.py` -> `public/data/water/sources_public.geojson`, table `data/sdwis/source_precision.csv`). Name-to-point matches moved out of the deployed folder to `data/derived/`. Lehi: 4 wells zoned (500 W, 1200 E, Airport, Mitchells Hollow), 3 unplaced (Dry Creek, Gray, Sand Pit); springs one zone. Task 3 done: CUWCD path to Lehi in `data/CONVEYANCE_CUWCD_LEHI.md` (Jordanelle, Deer Creek, Olmsted, AA-1, DACRWTP, then likely CWP 800 North Aqueduct; Strawberry via Diamond Fork and SFPRCP as an alternate inflow; CWP deep wells also serve Lehi). Open: source mix and the last-mile connection, ask CUWCD. Also open: `public/data/water/water_rights_pods.geojson` and `municipal_sources.geojson` still hold exact state water-right points (public state data) in the deployed folder; decide before deploy. Next: get UGRC canal/aqueduct lines for the path legs, then start the frontend port.
- 2026-12-08 (session 4, task 2 of 3): Sources matched to clusters (`data/scripts/match_sources.py` -> `data/sdwis/source_matches.csv`, `public/data/water/matched_sources.geojson`). Park City: 4 exact (Judge, Spiro, Thiriot, Park Meadows), 1 likely (JSSD via Ontario No. 2 tunnel), 3 unmatched (Rockport intake, Middle School, Divide); Summit Water kept as secondary. Lehi: 3 springs likely (right 55-4296, 13 points), 7 wells and CUWCD unmatched. Next: task 3 (CUWCD conveyance path to Lehi). Lehi well locations need a named source: city records, DDW, or the Water Rights site by hand.
- 2026-12-08 (session 4, task 1 of 3): EPA SDWIS facilities pulled (`data/scripts/pull_sdwis.py`, `data/sdwis/`). Lehi matches its CCR exactly (7 wells, 3 springs, CUWCD). Park City CCR (2025 data, `data/ccr/`) lists 8 sources; SDWIS shows Judge Tunnel, Spiro Tunnel and Thiriot Spring inactive and adds a Summit Water connection. See `data/sdwis/COMPARISON.md`. Next: task 2 (match sources to clusters), then task 3 (CUWCD conveyance path to Lehi).
- 2026-12-08 (session 3): Filtered to active municipal rights and clustered at 50 m (`data/scripts/cluster_sources.py`, output `municipal_sources.geojson`). Lehi 158 clusters (41 drilled wells by Well ID) vs 7 wells, 3 springs and CUWCD water in its 2025 CCR. Park City CCR not obtained: parkcity.gov blocks automated downloads, so Hunter needs to download it by hand. Comparison in `data/CCR_COMPARISON.md`. Next step: get the Park City CCR, then match each CCR source to a specific cluster (by name in the right text, Well ID, or Drinking Water source records) so the map shows only real culinary sources.
- 2026-12-08 (session 2): Water data pipeline done for Lehi and Park City. Scripts in `data/scripts` (stdlib Python, run from that folder), output in `public/data/water`, sources in `data/SOURCES.md`, draft `METHODS.md`. Counts: Lehi 1,225 points of diversion (398 rights), Park City 270 (56 rights); 569 Provo and 1,762 Weber flowlines. Network: the cloud environment "waterbuild" allows the ArcGIS, Utah Water Rights and USGS hosts. Next step: filter points of diversion to active culinary sources (drop abandoned, withdrawn, lapsed; check USES codes against a Water Rights codebook) and verify each city's source list against its latest CCR. Still no frontend.
- 2026-12-08: Project defined. Prototype exists (`prototype/upstream.html`). Next step: water layer data pipeline for Lehi City and Park City only (water rights owned by each, service area polygons, NHD flowlines for the Provo and Weber basins). Show counts and samples before any frontend work.

## Ideas parking lot

- Water travel time ("your water fell as snow X months ago")
- Great Salt Lake impact framing for launch
- Water rights for sale near a parcel
- Water demand estimate by building type (for buildability)
- Launch window: around April 1 (peak snowpack, runoff news cycle)
