# Ledger --- Warehouse operative (prefix `wareh`), Book 2, written 2026-12-22

Pay: INSEE unit 653A (France); road haulage agreement 2026, scale B (Netherlands); logistics and parcels agreement of the Madrid region, 2026 (Spain); road haulage agreement 2026, goods checker (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for loading and unloading, central sphere (India); sector minimum of the city of Cilegon for warehouses (Indonesia); Saudi class A; 53-7065 (United States); ASHE 9252 (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-7065, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-7065.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| RT-ID-BAN | Governor of Banten, sectoral minimum wages 2026 (as read for `roadt`) | sources/ledger/study-road-transport.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| WO-UK-NCS | National Careers Service, Warehouse worker | https://nationalcareers.service.gov.uk/job-profiles/warehouse-worker |
| WO-UK-LIFT | Health and Safety Executive, Manual handling at work, good handling technique | https://www.hse.gov.uk/msd/manual-handling/good-handling-technique.htm |
| WO-UK-MH | Health and Safety Executive, Manual handling at work | https://www.hse.gov.uk/msd/manual-handling/index.htm |
| WO-FR-TP | France compétences, professional title RNCP40498 Préparateur de commandes en entrepôt | https://www.francecompetences.fr/recherche/rncp/40498/ |
| WO-NL-STL | STL (sector institute), reference functions of physical distribution | https://stl.files.prepr.io/3f3f6lkgo5d3/physical-distribution.pdf |
| WO-NL-SBB | S-BB, qualification file Logistics, profile Logistiek medewerker | https://kwalificatie-mijn.s-bb.nl/Details/DownloadDocument/1249133 |
| WO-UK-MSD | Health and Safety Executive, Work-related musculoskeletal disorders statistics, 2026 | https://www.hse.gov.uk/statistics/assets/docs/msd.pdf |
| WO-US-ONET | O*NET OnLine, Stockers and Order Fillers 53-7065.00 | https://www.onetonline.org/link/details/53-7065.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| wareh:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 653A skilled warehouse workers, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 28 000 à 29 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wareh:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (wareh:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wareh:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (wareh:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wareh:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (wareh:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wareh:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (wareh:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| wareh:us-oes | United States, wages of stockers and order fillers (SOC 53-7065), May 2025: P10 30,110, P25 34,450, median 37,330, P75 44,650, P90 49,260 | 37330 | USD a year | ONET-W | 2026-12-22 |
| wareh:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (wareh:us-oes) | 30110 | USD a year | ONET-W | 2026-12-22 |
| wareh:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (wareh:us-oes) | 34450 | USD a year | ONET-W | 2026-12-22 |
| wareh:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (wareh:us-oes) | 35890 | USD a year | ONET-W | 2026-12-22 |
| wareh:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (wareh:us-oes) | 37330 | USD a year | ONET-W | 2026-12-22 |
| wareh:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 9252 warehouse operatives, full-time employee jobs (350.0 thousand): gross annual pay, P10 20,963, P25 24,413, median 27,822, P75 33,143 | 27822 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wareh:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (wareh:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wareh:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (wareh:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wareh:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (wareh:uk-ashe) | 26120 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wareh:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (wareh:uk-ashe) | 27820 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| wareh:in-est-5 | Estimate, India, 5 years: the legal minimum of loading and unloading in area B (minw:in-clean), 704 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 18,304 x 1.0609 | 19419 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| wareh:in-est-10 | Estimate, India, 10 years: the legal minimum of loading and unloading in area B (minw:in-clean), 704 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 18,304 x 1.2299 | 22512 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| wareh:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (roadt:id-cil2, roadt:id-cil2) times the seniority factor 1.0315 (indpay:id-sen) | 5742000--5742000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| wareh:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (roadt:id-cil2, roadt:id-cil2) times the seniority factor 1.064 (indpay:id-sen) | 5923000--5923000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| wareh:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (roadt:id-cil2, roadt:id-cil2) times the seniority factor 1.1677 (indpay:id-sen) | 6500000--6500000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| wareh:uk-ncs | United Kingdom, warehouse worker: 40 to 48 hours a week; 21,000 for starters, 30,000 for experienced workers; some jobs are temporary or seasonal | 40--48 / 21000 / 30000 | hours a week / GBP a year | WO-UK-NCS | 2026-12-22 |
| wareh:uk-route | United Kingdom, same page: apprenticeships of about one year as supply chain warehouse operative or express delivery sortation hub operative, level 2; or a direct application, where qualifications may not be needed; employers often train on the forklift after the probation period | 1 / 2 | year / level | WO-UK-NCS | 2026-12-22 |
| wareh:uk-tasks | United Kingdom, same page: receives deliveries; inspects papers and looks for damaged or missing items; moves goods with lifting equipment; checks stock; packs, wraps and loads | 5 | tasks | WO-UK-NCS | 2026-12-22 |
| wareh:uk-next | United Kingdom, same page: team leader, shift supervisor, warehouse manager; distribution and delivery | 4 | moves | WO-UK-NCS | 2026-12-22 |
| wareh:uk-lift | United Kingdom, safety authority, lifting: plan the lift; feet apart; load close to the waist with its heavy side to the body; no twisting; turn with the feet; look ahead; put down first and adjust afterwards | 7 | points | WO-UK-LIFT | 2026-12-22 |
| wareh:uk-mh | United Kingdom, safety authority: the law sets no fixed weight limit; employers avoid dangerous lifting where they can, assess what is left and reduce the risk, for instance with lifting aids | 3 | duties | WO-UK-MH | 2026-12-22 |
| wareh:fr-tp | France, professional title for order pickers in a warehouse, level 3: takes goods from stock, builds stable packages and pallets, labels them; drives low trucks of the categories 1A and 1B; gets orders on a terminal and confirms them; puts mistakes right or reports them | 3 | level | WO-FR-TP | 2026-12-22 |
| wareh:fr-test | France, same title, examination: an order of whole boxes on one or more mixed pallets with a truck whose forks rise to 1.20 metres at most; wrapping and labelling | 1.20 | metres | WO-FR-TP | 2026-12-22 |
| wareh:fr-cond | France, same title: mostly standing; loads of all sizes and weights; noise, dust or temperatures below zero by the kind of goods; early, late or rotating shifts | 4 | conditions | WO-FR-TP | 2026-12-22 |
| wareh:nl-voice | Netherlands, reference function, order picker by voice: a headset gives the place; the worker reads back the code and the number; items of up to about 10 kg go into a box and along a roller track; walks, stands and reaches a large part of the day; scale A | 10 | kg | WO-NL-STL | 2026-12-22 |
| wareh:nl-log | Netherlands, reference function, logistics worker: unloads, loads, sorts, packs, clicks or screws parts together, adds labels and instructions; loads of up to about 15 kg; draughts and weather at the door; some risk from trucks and hand tools; rush orders; monotony in long series; scale B | 15 | kg | WO-NL-STL | 2026-12-22 |
| wareh:nl-err | Netherlands, same function: an error may only show later, and costs customers and repairs | 1 | risk | WO-NL-STL | 2026-12-22 |
| wareh:nl-rack | Netherlands, reference function, warehouse worker with a reach truck: lifts boxes of up to about 20 kg in and out of racks; answers questions about stock differences; scale C | 20 | kg | WO-NL-STL | 2026-12-22 |
| wareh:nl-lead | Netherlands, reference function, working foreman of a warehouse: divides the work of about 10 people, guides them, checks the lists and lends a hand; scale D | 10 | people | WO-NL-STL | 2026-12-22 |
| wareh:nl-mbo | Netherlands, vocational qualification Logistiek medewerker, level 2: receiving and storing, collecting and working on orders, sending | 2 | level | WO-NL-SBB | 2026-12-22 |
| wareh:uk-msd | United Kingdom, painful muscles and joints caused by work, average of three years to March 2026: 1,890 per 100,000 workers in transport and storage, 1,180 in all industries | 1890 / 1180 | cases per 100,000 | WO-UK-MSD | 2026-12-22 |
| wareh:nl-scan | Netherlands, reference function, order picker with scanner: one order for each pallet or roll cage; an electric pallet truck; compares goods with the label; reports breakage and low stock; lifts goods of up to about 10 kg many dozens of times a day; scale A | 10 | kg | WO-NL-STL | 2026-12-22 |
| wareh:nl-lead2 | Netherlands, same foreman: divides the work so that people do not get in each other's way; solves routine problems without asking; corrects and instructs | 3 | tasks | WO-NL-STL | 2026-12-22 |
| wareh:nl-mbod | Netherlands, same qualification file: the work is physically heavy in spite of all aids and means of transport; one warehouse may serve several customers, each with storage rules of its own; health, environment and hygiene rules apply | 3 | points | WO-NL-SBB | 2026-12-22 |
| wareh:us-tasks | United States, stockers and order fillers: receive and count; compare invoices with the goods; mark items with tags and labels; fill shelves and racks; take inventory; read orders for numbers, sizes, colours and quantities; put away damaged items; answer customers | 8 | tasks | WO-US-ONET | 2026-12-22 |
| wareh:us-ctx | United States, stockers and order fillers: heated or cooled rooms daily 82 %; standing almost all the time 68 %; constant contact with others 68 %; walking for more than half the time or almost all of it 77 %; bending or twisting for more than half the time or almost all of it 72 %; same movements almost all the time 43 %; more than 40 hours a week 36 %; time pressure daily 27 % | 82 / 68 / 68 / 77 / 72 / 43 / 36 / 27 | % of answers | WO-US-ONET | 2026-12-22 |
| wareh:us-emp | United States, employed stockers and order fillers in 2025 | 2804300 | employees | WO-US-ONET | 2026-12-22 |
