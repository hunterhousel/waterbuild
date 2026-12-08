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

## Where we put sources (a deliberate security choice)

Drinking water wells and springs are critical infrastructure. Utah and many water systems withhold their exact locations for that reason, and we follow the same line on purpose.

- **Exact points:** tunnels, surface water intakes, reservoirs and treatment plants. These are large, well known and already public.
- **Zones:** wells and springs are shown as circles 500 meters to 1 kilometer across, never as points. The center of each circle is moved to a fixed grid (about 400 by 550 meters), so a circle drawn around a single well does not give the well away.
- **Not shown:** sources we cannot place from public clues. We never guess.

Every source carries a precision label (exact, approximate or unplaced) and a confidence label (high, medium, low), with the reason in plain words. Zones come from public clues only: the source's name (a street, a place name like "Mitchells Hollow"), the place names in the USGS Geographic Names database, and the drilled wells named in public water rights. A zone means "the source is somewhere in here," not "here."

If a published location is not precise enough, an item that would normally be exact is shown as a zone instead. The Rockport intake on the Weber River is one: it is shown as a 1 km zone where the river enters the reservoir.
