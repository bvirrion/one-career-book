# Ledger --- Removals operative (prefix `remov`), Book 2, written 2026-12-22

Pay: legal minimum, then INSEE unit 676B (France); road haulage agreement, scales B to D, with the sector's reference functions for removals (Netherlands); road haulage agreement of Guadalajara, 2026, hand and packer of removals (Spain); road haulage agreement, driver's helper (Portugal); road haulage agreement for Guarulhos, helper and stower (Brazil); legal minimum for loading, central sphere (India); minimum wage of the district of Cilacap (Indonesia); Saudi class A; BLS 53-7062 (United States); ASHE 9253 as the nearest group (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS676B | INSEE, PCS 2003, unit 676b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/676b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-7062, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-7062.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| RE-FR-CAP | France compétences, RNCP37895 CAP Déménageur sur véhicule utilitaire léger | https://www.francecompetences.fr/recherche/rncp/37895/ |
| RE-NL-STL | STL (sector institute), reference functions of removals | https://stl.files.prepr.io/6uro2jwl8kyk/verhuisfuncties.pdf |
| RE-ES-COR | Boletín Oficial de la Provincia de Córdoba, 6 February 2026, road haulage agreement | https://bop.dipucordoba.es/visor-pdf/06-02-2026/BOP-A-2026-260.pdf |
| RE-UK-NCS | National Careers Service, Removals worker | https://nationalcareers.service.gov.uk/job-profiles/removals-worker |
| RE-US-ONET | O*NET OnLine, Laborers and Freight, Stock, and Material Movers, Hand 53-7062.00 | https://www.onetonline.org/link/details/53-7062.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| remov:fr-pcs | France, INSEE's list of trades for unit 676B (removals workers who do not drive, unskilled) names: Déménageur; Aide déménageur | 676B | unit | INSEE-PCS676B | 2026-12-23 |
| remov:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 676B removals workers who do not drive, unskilled, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 not published; 27-30 not published; 31-34 None; all ages 28 000 à 29 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| remov:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (remov:fr-bts), work taken to start at about 20, age group all ages; no band is published by age | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| remov:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (remov:fr-bts), work taken to start at about 20, age group all ages; no band is published by age | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| remov:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (remov:fr-bts), work taken to start at about 20, age group all ages; no band is published by age | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| remov:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (remov:fr-bts), work taken to start at about 20, age group all ages; no band is published by age | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| remov:us-oes | United States, wages of hand labourers and material movers (SOC 53-7062), May 2025: P10 31,270, P25 36,090, median 40,240, P75 46,920, P90 55,140 | 40240 | USD a year | ONET-W | 2026-12-22 |
| remov:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (remov:us-oes) | 31270 | USD a year | ONET-W | 2026-12-22 |
| remov:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (remov:us-oes) | 36090 | USD a year | ONET-W | 2026-12-22 |
| remov:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (remov:us-oes) | 38160 | USD a year | ONET-W | 2026-12-22 |
| remov:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (remov:us-oes) | 40240 | USD a year | ONET-W | 2026-12-22 |
| remov:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 9253 delivery operatives, the nearest group, full-time employee jobs (14.0 thousand): gross annual pay, P10 23,266, P25 24,572, median 28,467, P75 33,205 | 28467 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| remov:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (remov:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| remov:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (remov:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| remov:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (remov:uk-ashe) | 26520 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| remov:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (remov:uk-ashe) | 28470 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| remov:in-est-5 | Estimate, India, 5 years: the legal minimum of loading and unloading in area A (minw:in-clean), 840 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 21,840 x 1.0609 | 23170 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| remov:in-est-10 | Estimate, India, 10 years: the legal minimum of loading and unloading in area A (minw:in-clean), 840 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 21,840 x 1.2299 | 26861 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| remov:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-cil, veh:id-cil) times the seniority factor 1.0315 (indpay:id-sen) | 2861000--2861000 | IDR a month | VH-ID-JT | 2026-12-22 |
| remov:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-cil, veh:id-cil) times the seniority factor 1.064 (indpay:id-sen) | 2951000--2951000 | IDR a month | VH-ID-JT | 2026-12-22 |
| remov:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-cil, veh:id-cil) times the seniority factor 1.1677 (indpay:id-sen) | 3238000--3238000 | IDR a month | VH-ID-JT | 2026-12-22 |
| remov:fr-cap | France, CAP for removals with a light van, level 3: works for private people and firms with a padded van, sometimes with a trailer or a furniture lift; prepares packing, taking apart and putting together, handling and carrying; takes charge of the goods; hands vehicle and material back | 3 | level | RE-FR-CAP | 2026-12-22 |
| remov:fr-serv | France, same diploma: service is part of the job; punctuality, dress, road safety, rules on working and rest times | 4 | rules | RE-FR-CAP | 2026-12-22 |
| remov:fr-gen | France, same diploma: also general subjects such as French, history and geography, and mathematics; a special activity is driving a forklift of category 3 | 3 | parts | RE-FR-CAP | 2026-12-22 |
| remov:nl-scale | Netherlands, reference functions of removals: helper scale B, assistant C, removals worker D, export packer D, foreperson E, site manager F | 6 | posts | RE-NL-STL | 2026-12-22 |
| remov:nl-help | Netherlands, helper: carries goods from house to van and back under supervision; knows the hoist, the furniture lift and the low trolley, and how to lift; careful at the open window; trustworthy, since the work is in other people's homes | 3 | aids | RE-NL-STL | 2026-12-22 |
| remov:nl-asst | Netherlands, assistant: packs kitchenware, books, linen and clothes; takes furniture apart and puts it together; codes the goods after a fixed system; fills in inventory and damage report; has the trade's diploma for assistants and a safety certificate | 4 | tasks | RE-NL-STL | 2026-12-22 |
| remov:nl-mover | Netherlands, removals worker: also glass, clocks, works of art, lamps and musical instruments; loads, stows and secures; decides the order of loading; repairs small damage such as dents and loose parts; drives the van; now and then leads one or two others | 2 | people | RE-NL-STL | 2026-12-22 |
| remov:nl-export | Netherlands, export packer: packs for sea containers, air freight boxes and export crates; papers in Dutch or English | 3 | kinds | RE-NL-STL | 2026-12-22 |
| remov:nl-fore | Netherlands, foreperson: leads a team of about 5, looks at the place, decides the approach and the equipment; needs a diploma as foreperson and one in first aid | 5 | people | RE-NL-STL | 2026-12-22 |
| remov:nl-site | Netherlands, site manager of removals: large or special moves with several teams, up to about 15 people, also to neighbouring countries | 15 | people | RE-NL-STL | 2026-12-22 |
| remov:nl-heavy | Netherlands, same functions: lifts with a force of up to about 20 kg many dozens of times a day, now and then up to about 40 kg; awkward shapes; stands, walks, bends and reaches all day; in all weathers; dusty or greasy goods; some risk at the open window; about 35,000 km a year in the van | 20 / 40 / 35000 | kg / kg / km a year | RE-NL-STL | 2026-12-22 |
| remov:nl-client | Netherlands, same functions: adapts to ever new customers and puts oneself in their place; speaks Dutch well enough to agree on the work | 2 | skills | RE-NL-STL | 2026-12-22 |
| remov:es-pack | Spain, Córdoba agreement, packer of removals: carries out a move, packs and prepares, takes apart and puts together, carries furniture, pictures, clothes, pianos, safes and machines up and down, loads vans and containers at homes, stations, ports and warehouses, sets up the lifting gear, may stand in for the foreperson | 5 | tasks | RE-ES-COR | 2026-12-22 |
| remov:nl-own | Netherlands, removals worker: carries out standard moves independently, usually as one of a team; answers for the damage that could have been avoided; sees to the rules on safe work | 3 | duties | RE-NL-STL | 2026-12-22 |
| remov:nl-stores | Netherlands, same functions: inventory, storage report and damage report are the papers of a move | 3 | papers | RE-NL-STL | 2026-12-22 |
| remov:nl-warn | Netherlands, foreperson and site manager: guide and instruct the team, correct where needed, stay tactful with customers and offices; the site manager hires extra people or equipment | 4 | duties | RE-NL-STL | 2026-12-22 |
| remov:fr-fork | France, same diploma: checks papers, vehicle, coupling and load before the start | 4 | checks | RE-FR-CAP | 2026-12-22 |
| remov:es-hand | Spain, same agreement: in removals firms the helpers work under the packers and assist them | 1 | rule | RE-ES-COR | 2026-12-22 |
| remov:uk-min | United Kingdom, derived: legal minimum 12.71 an hour (minw:uk-nlw) x 40 hours x 52 weeks = 26,437 a year, above the 26,000 of the careers service | 26437 | GBP a year | RE-UK-NCS | 2026-12-22 |
| remov:es-insp | Spain, same agreement, inspector of removals firms: studies the move beforehand, values it, may agree the contract, checks how it was carried out | 4 | tasks | RE-ES-COR | 2026-12-22 |
| remov:es-over | Spain, same agreement: staff finish a move that was begun before the end of the ordinary day, as overtime within the legal limit | 1 | rule | RE-ES-COR | 2026-12-22 |
| remov:es-carp | Spain, same agreement: removals firms may have a carpenter for crates and for the wooden parts of a move | 1 | post | RE-ES-COR | 2026-12-22 |
| remov:uk-ncs | United Kingdom, removals worker: 40 to 45 hours a week, evenings and weekends; 22,000 for starters, 26,000 for experienced workers | 40--45 / 22000 / 26000 | hours a week / GBP a year | RE-UK-NCS | 2026-12-22 |
| remov:uk-tasks | United Kingdom, same page: checks instructions with customers and lists the items; removes sofas, tables, beds, carpets and kitchen appliances; takes large pieces apart; packs, loads, secures; drives, unloads; fills in inventories for goods sent overseas | 7 | tasks | RE-UK-NCS | 2026-12-22 |
| remov:uk-route | United Kingdom, same page: level 2 apprenticeship as removals operative, or a direct application with training on the job and no particular qualifications; licence of category C1 for vans of 3.5 to 7.5 tonnes an advantage, a lorry licence above that | 2 / 3.5 / 7.5 | level / tonnes | RE-UK-NCS | 2026-12-22 |
| remov:uk-next | United Kingdom, same page: supervisor, co-ordinator or manager; office or exhibition removals; a removals or house clearance firm of one's own | 5 | moves | RE-UK-NCS | 2026-12-22 |
| remov:us-ctx | United States, hand movers of goods: contaminants daily 84 %; protective equipment daily 80 %; outdoors in all weather daily 76 %; hands in use almost all the time 74 %; more than 40 hours a week 62 %; exactness extremely important 58 %; same movements almost all the time 45 % | 84 / 80 / 76 / 74 / 62 / 58 / 45 | % of answers | RE-US-ONET | 2026-12-22 |
| remov:us-secure | United States, same page: fits braces, padding and straps so that nothing shifts; ties labels to containers | 3 | aids | RE-US-ONET | 2026-12-22 |
| remov:us-emp | United States, employed hand labourers and material movers in 2025 | 2940300 | employees | RE-US-ONET | 2026-12-22 |
