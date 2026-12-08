# How this works

Draft. This becomes the public methods page.

## Water layer (pilot: Lehi and Park City)

**Service areas.** Each city's water service boundary comes from the state's Culinary Water Service Areas map, kept by the Utah Division of Water Resources. These are general boundaries, not legal ones.

**Water rights.** We list the points of diversion (wells, springs, surface intakes) on water rights owned by each city, from the Utah Division of Water Rights. We match owner names exactly against a hand-checked list, so names like "Hyde Park City" or private companies with "Park City" in their name are left out. A separate entity, Park City Water Service District, is also left out.

Things to know:
- A point of diversion is not the same as a source in use. The data includes abandoned wells, withdrawn and lapsed rights, and rights changed by later filings. Before any map shows "where your water comes from," these get filtered and checked against each city's Consumer Confidence Report.
- Owning a water right is not the same as the water a city delivers. Both cities also buy water from wholesale suppliers, which water rights alone do not show. (Simplified; not yet quantified.)

**Rivers.** River lines are USGS NHDPlus V2 flowlines, traced upstream from a stream gauge near each river's mouth using the USGS Network Linked Data Index.
- Provo: everything upstream of the Provo River at Provo gauge. Basin area 1,753 km², against 1,770 km² for the Provo HUC8 watershed.
- Weber: everything upstream of the Weber River near Plain City gauge. Basin area 5,362 km². The Upper and Lower Weber HUC8 watersheds total 6,442 km²; the difference is land that drains straight to the Great Salt Lake below the gauge. (Simplified.)

**From water rights to sources.** We keep only active rights (approved or perfected) with municipal use, drop abandoned wells and stock-watering stream segments, and merge points within 50 meters into one site. This still overcounts real sources: a right lists every permitted well location, drilled or not, and municipal use can include irrigation water. Lehi's 2025 water quality report lists 7 wells and 3 springs; the filtered rights give 41 drilled wells. Each city's report is the authority on which sources deliver drinking water. (Simplified.)

**Matching official sources to sites.** The EPA drinking water database and each city's water quality report name the sources but publish no locations. We place a source only when a water right names it (for example "Park Meadows Well", "Spiro Tunnel"), and we mark each one exact, likely or unmatched. Unmatched sources get no map location. Lehi's seven wells are not named in any water right, so they are unmatched for now. Where the EPA record and a city's report disagree, we follow the city's latest report and note the conflict.
