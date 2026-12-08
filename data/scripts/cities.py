"""The pilot cities and how each one is matched in each source.

Owner names were taken from a group-by-OWNER query on the Utah Points of Diversion
layer (2026-12-08). Only names that are clearly the city government are included.
Excluded on purpose: HYDE PARK CITY (different city), PARK CITY WATER SERVICE DISTRICT
(a separate district), private companies and churches with "Park City" in the name,
and the two Park City geothermal "C/O" records.
"""

CITIES = {
    "lehi": {
        "name": "Lehi City",
        "service_area_fid": 221,          # CulinaryWaterServiceAreas, DWSYSNUM UTAH25015
        "dwsysnum": "UTAH25015",
        "owners": [
            "LEHI CITY",
            "LEHI CITY CORPORATION",
            "LEHI CITY CORP",
            "LEHI CITY CORP.",
            "LEHI CITY A MUNICIPAL CORPORATION",
            "LEHI CITY A UTAH MUNICIPAL CORPORATION",
            "MUNICIPAL BUILDING AUTHORITY OF LEHI CITY",
        ],
    },
    "park_city": {
        "name": "Park City",
        "service_area_fid": 236,          # DWSYSNUM UTAH22011
        "dwsysnum": "UTAH22011",
        "owners": [
            "PARK CITY MUNICIPAL CORPORATION",
            "PARK CITY MUNICIPAL CORP.",
            "PARK CITY MUNICIPAL CORP",
            "PARK CITY MUNICIPAL",
            "PARK CITY MUNICIPAL WATER",
            "PARK CITY CORPORATION",
            "PARK CITY CORP INCORPORATED",
            "PARK CITY MUNICIPAL BUILDING AUTHORITY",
            "MUNICIPAL BUILDING AUTHORITY OF PARK CITY",
            "PARK CITY MUNICIPAL CORP.  EQUITY PROPERTIES CORP",
            "PARK CITY MUNI. CORP. WITH EQUITY PROPERTIES",
            "PARK CITY MUNICIPAL CORP. AND EQUITY PROPERTIES CO",
        ],
    },
}

# Basin outlets for river networks: USGS gauges near each river's mouth.
BASINS = {
    "provo": {"gauge": "USGS-10163000", "label": "Provo River at Provo"},
    "weber": {"gauge": "USGS-10141000", "label": "Weber River near Plain City"},
}
