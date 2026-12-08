# EPA SDWIS sources vs. Consumer Confidence Reports

SDWIS pulled 2026-12-08 from https://data.epa.gov/efservice/WATER_SYSTEM_FACILITY/PWSID/{PWSID}/JSON.
Type codes as used in the rows: WL well, SP spring (Park City also files its mine tunnels here), IN surface intake, TP treatment, CC purchased (consecutive) connection with a seller system. Activity A = active, I = inactive.

## Lehi (UTAH25015): 2025 CCR, 2024 data

| Source | CCR | SDWIS | Agree? |
|---|---|---|---|
| Wells | 7 | 7 active: 500 West, 1200 East, Dry Creek, Airport, Gray, Mitchells Hollow, Lehi Sand Pit | Yes |
| Springs | 3 | 3 active: School House, Hamongog, Birch | Yes |
| Purchased | Central Utah WCD surface water | 1 active: CUWCD Utah Valley (UTAH25112), surface water | Yes |
| Inactive in SDWIS | | 6 wells (incl. Point of the Mountain, off 2023-09-12; Traverse Mountain 1, off 2012), 1 spring (Grove) | n/a |

## Park City (UTAH22011): 2026 report, 2025 data ("eight sources and three water treatment plants")

| Source in CCR | Treated at | SDWIS row | Agree? |
|---|---|---|---|
| Judge Tunnel | 3Kings WTP | WS001 Judge Tunnel, **inactive** since 2013-12-12 | **No** |
| Spiro Tunnel | 3Kings WTP | WS006 / WS008 Spiro Tunnel, **inactive** since 2019-09-27 | **No** |
| Thiriot Springs | 3Kings WTP | WS003 Thiriot Spring, **inactive** since 2023-12-01 | **No** |
| Weber River above Rockport Reservoir | Quinns Junction WTP | WS013 Rockport Reservoir Intake, active | Yes |
| Park Meadows Well | Creekside WTP | WS005, active (groundwater under influence of surface water) | Yes |
| Middle School Well | chlorine only | WS007, active | Yes |
| Divide Well | chlorine only | WS010, active | Yes |
| Jordanelle SSD (purchased; Ontario No. 2 Drain Tunnel, Keetley WTP) | JSSD | WS011 CC Jordanelle SSD (UTAH26086), active | Yes |
| not in CCR | | WS014 CC Summit Water Distribution Co (UTAH22059), active | **SDWIS only** |

Treatment plants: CCR names 3Kings, Quinns Junction and Creekside. SDWIS has all three as active TP rows (TP015, TP013, TP004).

Open questions (not resolved, ask Park City Water or Utah DDW):
1. The 3Kings plant came online about two years before the report, after the tunnel and spring rows were made inactive. The federal record may not have new source rows for its inputs yet, or the state may record them under the plant. Either way SDWIS currently shows 5 active sources against the CCR's 8.
2. The Summit Water Distribution Co connection is active in SDWIS but not mentioned in the CCR. It may be an emergency interconnect.
