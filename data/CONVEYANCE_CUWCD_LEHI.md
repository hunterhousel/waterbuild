# How Central Utah Water Conservancy District water reaches Lehi

Documented 2026-12-08. Nothing drawn yet. Each leg carries a confidence level and its source; numbers in brackets point to the source list at the bottom.

Lehi buys water through one EPA "purchased" connection: seller system **UTAH25112, Central Utah WCD - Utah Valley** [1]. That system has three kinds of source [1]:
- PROVO RIVER INTAKE (surface)
- STRAWBERRY RESERVOIR DIVERSION (surface)
- CWP wells #7, 11, 12, 13, 16 and 17 (deep groundwater)

It has one treatment plant, the **Don A. Christiansen Regional WTP** (DACRWTP) in Orem.

## Path A: Provo River (main route)

| # | Leg | What happens | Confidence | Source |
|---|---|---|---|---|
| A1 | Upper Provo River watershed (Uinta snowmelt) | Runoff collects in the Provo River | High | [2] |
| A2 | **Jordanelle Reservoir** (Provo River, upstream of Heber City) | Stores Bonneville Unit M&I System water; "the M&I System conveys water through the Jordanelle Reservoir" | High | [3], [4] |
| A3 | Provo River through Heber Valley to **Deer Creek Reservoir** | Natural river channel | High | [4], [5] |
| A4 | Provo River down Provo Canyon to the **Olmsted Diversion**, about 7 miles below Deer Creek Dam | River channel to the diversion | High | [5] |
| A5 | **Olmsted Flowline** to the **10 MG Olmsted Reservoir** at the mouth of Provo Canyon | Federal pipeline | High | [3] |
| A6 | **Alpine Aqueduct Reach 1 (AA-1)**, about 1.4 miles, to the DACRWTP | Raw water pipeline. Being realigned around a landslide, 2025 to 2027 | High | [3], [6] |
| A7 | **Don A. Christiansen Regional WTP**, Orem (100 MGD) | Ozone, coagulation, flocculation, sedimentation, filtration, chlorine. Lehi City is a listed customer | High | [5] |
| A8 | Treated water north to Lehi | Most likely the **800 North Aqueduct**, part of CUWCD's Central Water Project (CWP), "that delivers treated water from the DACRWTP" to northwest Utah County | **Medium** | [3] |
| A9 | CWP pipeline system to Lehi's connection | CWP has "23 miles of pipeline, 10 million gallons of storage, a pump station" serving Saratoga Springs, Eagle Mountain, Lehi, Vineyard and JVWCD | **Medium**; where Lehi connects is not published | [5] |

Alternate inflow to A7: the Salt Lake Aqueduct, from the base of Deer Creek Dam, can feed the DACRWTP "on a space-available basis" [3]. Not the normal route.

## Path B: Strawberry Reservoir (imported Colorado River basin water)

| # | Leg | Confidence | Source |
|---|---|---|---|
| B1 | **Strawberry Reservoir** (Colorado River basin; filled by the Strawberry Aqueduct and Collection System) | High | [7] |
| B2 | **Syar Tunnel**, starting in the reservoir | High | [7] |
| B3 | **Sixth Water Aqueduct** (pipeline, shaft, tunnel) | High | [7] |
| B4 | **Diamond Fork Pipeline** (tunnels, siphons, pipelines) to the Spanish Fork River in Spanish Fork Canyon | High | [7] |
| B5 | **Spanish Fork Provo Reservoir Canal Pipeline** (SFPRCP), 60 in., 19 miles, part of the Utah Lake System | High | [3], [7] |
| B6 | SFPRCP connects through the Olmsted powerplant to the **10 MG Olmsted Reservoir**, then **AA-1**, then the DACRWTP | High that this connection exists; **unknown** how much Strawberry water reaches Lehi | [3], [1] |
| B7 | Same as A7 to A9 | **Medium** | as above |

## Path C: CWP deep wells (groundwater, not on the "snow" story)

CUWCD bought 42,400 acre-feet of water rights from Geneva Steel in 2005 and drilled CWP wells about 1,500 ft deep. The CCR names Lehi among the cities CWP serves [5]. EPA lists CWP wells as active sources of UTAH25112 [1]. Their water joins the same CWP pipelines.

## What is not known

1. **Mix.** No public source gives the share of Provo River, Strawberry and CWP well water in what Lehi receives. Lehi's CCR and EPA both call the purchase "surface water", but CUWCD's own CCR says CWP wells serve Lehi.
2. **Last mile.** Where the CWP system meets Lehi's system is not published. A8 and A9 are medium confidence: the 800 North Aqueduct is the only documented treated-water line from the DACRWTP toward northwest Utah County.
3. **Not the Alpine Aqueduct's north reach.** USBR's older project page says the Alpine Aqueduct "extends ... north to Lehi" and will carry treated water to "communities at the northern end of Utah Valley" [4]. The 2022 Final EA says Reach 3, the north reach, now carries **untreated** water, to Salt Lake County treatment plants and city pressurized irrigation systems [3]. So Reach 3 probably feeds Lehi's irrigation system, not its drinking water. This should be confirmed with CUWCD.
4. **Newest CCR.** CUWCD lists a 2024 DACRWTP report, but it is linked through a third-party embed this pipeline could not open. The 2021 and 2022 reports agree with each other.

## Sources
1. EPA SDWIS, WATER_SYSTEM_FACILITY for UTAH25112: https://data.epa.gov/efservice/WATER_SYSTEM_FACILITY/PWSID/UTAH25112/JSON (pulled 2026-12-08; saved as `data/sdwis/wsf_UTAH25112.json`).
2. USBR, Central Utah Project, Bonneville Unit: https://www.usbr.gov/projects/index.php?id=489 (read 2026-12-08).
3. CUWCD and Interior CUPCAO, Alpine Aqueduct Reach 1 Resiliency and Replacement, Final Environmental Assessment, November 2022, Tables 1-1 and 1-2 and section 1.4.2: https://www.doi.gov/sites/default/files/final-ea-aa-1-508.pdf (read 2026-12-08).
4. USBR Bonneville Unit page (as 2): Jordanelle Dam on the Provo River upstream from Heber City; Alpine Aqueduct description.
5. DACRWTP Consumer Confidence Report 2021, https://cuwcd-websitecontent.s3.amazonaws.com/resources/2022/DACRWTP_CCR_2021.pdf, and 2022, https://cuwcd-websitecontent.s3.amazonaws.com/resources/2023/UT25112+CCR+2022.pdf (both read 2026-12-08).
6. CUWCD Alpine Aqueduct Resiliency Assessment, Phase 1 report (2020): https://cuwcd-websitecontent.s3.amazonaws.com/projects/aa1/AA1_Phase1_Report_V2_02-26-2020_reduced.pdf (downloaded 2026-12-08; used for context only).
7. Interior CUPCAO, Diamond Fork System: https://www.doi.gov/cupcao/diamond-fork-system (read 2026-12-08).
