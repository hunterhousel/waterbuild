# Data sources

Every endpoint below was reached and queried on the date shown. Nothing here is guessed.

## Water layer

### Culinary Water Service Areas
- Endpoint: https://services.arcgis.com/ZzrwjTRez6FJiOq4/arcgis/rest/services/CulinaryWaterServiceAreas/FeatureServer/0
- ArcGIS Online item: dc62a286013f447e88fc45480077c944 (catalog page: https://gis.utah.gov/products/sgid/utilities/retail-culinary-water/)
- Steward: Utah Division of Water Resources, distributed through UGRC (SGID).
- Pulled: 2026-12-08. Script: `data/scripts/pull_service_areas.py`. Output: `public/data/water/service_areas.geojson`.
- Records used: FID 221 (Lehi City, UTAH25015), FID 236 (Park City Water System, UTAH22011).
- License: CC BY-SA. The item says the boundaries are not legal descriptions, are a work in progress, and must be cited with source and date.

### Utah Points of Diversion (water rights)
- Endpoint: https://services.arcgis.com/ZzrwjTRez6FJiOq4/arcgis/rest/services/Utah_Points_of_Diversion/FeatureServer/0
- ArcGIS Online item: 7bf556ebe3bc4362ab07d8945332c940 (Utah DNR organization, which also hosts other Division of Water Rights layers).
- Pulled: 2026-12-08. Script: `data/scripts/pull_water_rights.py`. Output: `public/data/water/water_rights_pods.geojson`.
- Filter: exact OWNER match against the lists in `data/scripts/cities.py`.
- License: none stated on the item. Treat as public state record; confirm terms with the Division of Water Rights before launch.
- Field codes (USES letters, STATUS values) are not yet checked against a Division of Water Rights codebook.

### NHDPlus V2 flowlines and basins, via USGS NLDI
- Endpoint pattern: https://api.water.usgs.gov/nldi/linked-data/nwissite/{gauge}/navigation/UT/flowlines?distance=9999 and .../{gauge}/basin
- Anchors: USGS-10163000 (Provo River at Provo, comid 10376596) and USGS-10141000 (Weber River near Plain City, comid 10273232).
- Pulled: 2026-12-08. Script: `data/scripts/pull_flowlines.py`. Outputs: `public/data/water/flowlines_{provo,weber}.geojson`, `basin_{provo,weber}.geojson`.
- License: USGS, public domain.

### HUC8 boundaries (used for checking only, not saved)
- Endpoint: https://hydro.nationalmap.gov/arcgis/rest/services/wbd/MapServer/4
- Used 2026-12-08 to compare NLDI basin areas against HUC8 areas.

### Water Rights field definitions (codebook)
- https://waterrights.utah.gov/gisinfo/wrpod.htm, page revised 2026-03-24. Read 2026-12-08.
- Defines SUMMARY_ST (A Approved, P Perfected, T Terminated, U Unapproved), USES (D, I, M, S, P, X), TYPE and STATUS codes.

### Consumer Confidence Reports
- Lehi City 2025 Drinking Water Quality Report (2024 data): https://www.lehi-ut.gov/media/yvyjg0mv/2025-lehi-water-quality-report.pdf. Downloaded 2026-12-08.
- Park City 2026 Water Quality Report (2025 data), file "26_PCMC_WaterReport_Digital-updated_6-23-26.pdf". parkcity.gov blocks automated downloads, so Hunter downloaded it by hand; saved as `data/ccr/park-city-2026-water-report.pdf` (2026-12-08).

### EPA SDWIS facilities (Envirofacts)
- Endpoint: https://data.epa.gov/efservice/WATER_SYSTEM_FACILITY/PWSID/{PWSID}/JSON for UTAH25015 and UTAH22011.
- Pulled: 2026-12-08. Script: `data/scripts/pull_sdwis.py`. Output: `data/sdwis/wsf_*.json`, `data/sdwis/sources.csv`.
- License: US EPA, public domain. SDWIS federal data is reported by the state and can lag it.
- The WATER_SYSTEM table was read once to confirm the system name; not saved, since it carries staff contact details.

### Utah Well Logs (Well ID lookup)
- Endpoint: https://services.arcgis.com/ZzrwjTRez6FJiOq4/arcgis/rest/services/Utah_Well_Logs/FeatureServer/0
- Queried 2026-12-08 to confirm owner and legal location for Well IDs (WIN) 2455, 25599 and 2002. Fields: WIN, WRCHEX, Owner, Location, Log_Type. No well names. Not saved.
- Checked and not usable for matching: the Water Rights printout page (waterrights.utah.gov/asp_apps/wrprint) loads its data through internal page scripts; not scraped.

### Public location clues for source zones (read 2026-12-08)
- USGS place names via UGRC: https://services1.arcgis.com/99lidPhWCzftIe9K/arcgis/rest/services/UtahGNISPlaceNames/FeatureServer/0 ("Mitchells Hollow", "Lehi Airport (historical)", "Dry Creek Canyon").
- UGRC Utah Roads: https://services1.arcgis.com/99lidPhWCzftIe9K/arcgis/rest/services/UtahRoads/FeatureServer/0 (500 W and 1200 E in the Lehi address system).
- USGS NHD flowlines and waterbodies: https://hydro.nationalmap.gov/arcgis/rest/services/nhd/MapServer layers 6 and 12 (Dry Creek; Weber River and Rockport Lake, for the reservoir inlet).
- Mountain Regional Water, Signal Hill treatment plant: https://www.mtnregionalwaterutah.gov/the-signal-hill-water-treatment-plant-project (pumping from near the Rockport inlet; seen in search results).
- USGS Open-File Report 96-494, Snyderville Basin and Park City water resources: https://pubs.usgs.gov/of/1996/0494/report.pdf (Middle School Well in section 4, T2S R4E; seen in a search result only, report not read in full).
