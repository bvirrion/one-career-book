# Ledger --- Vehicle electrician (prefix `vehel`), Book 2, written 2026-12-22

Pay: agreement of the car trade signed in October 2026, steps of the electricians (France); agreement of the car and two-wheeler trade, February 2026, one group higher than car mechanics after the first years (Netherlands); Madrid metal agreement 2026 (Spain); road haulage agreement 2026 (Portugal); notice of a town in Goiás, 2026 (Brazil); legal minimum of the automobile workshops of Puducherry (India); minimum wage of Jakarta (Indonesia); Saudi class C; 49-2096 (United States); legal minimum to the figure of the careers service (United Kingdom). Shared rows used: `veh`, `minw`, `indpay`, `indrt`, `elec`, `stappr`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS634C | INSEE, PCS 2003, unit 634c, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/634c |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-2096, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-2096.00 |
| VH-FR-RNQ | ANFA, RNQSA, first half of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-BR-SMA | São Miguel do Araguaia, notice of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VE-UK-NCS | National Careers Service, Auto electrician | https://nationalcareers.service.gov.uk/job-profiles/auto-electrician |
| VE-US-ONET | O*NET OnLine, Electronic Equipment Installers and Repairers, Motor Vehicles 49-2096.00 | https://www.onetonline.org/link/details/49-2096.00 |
| VE-IN-AEE | DGT, India, Mechanic Auto Electrical and Electronics, curriculum | https://dgt.gov.in/sites/default/files/2023-12/Mech.%20Auto%20Electrical%20Electronics_CTS2.0_NSQF-3.pdf |
| VE-IN-EV | DGT, India, Mechanic Electric Vehicle, curriculum | https://dgt.gov.in/sites/default/files/2024-01/Mechanic%20Electric%20Vehicle_CTS2.0_NSQF-4.pdf |
| VE-FR-BAT | France compétences, RNCP42075, Technicien des batteries de véhicules électriques et hybrides | https://www.francecompetences.fr/recherche/rncp/42075/ |
| VE-FR-RS | France compétences, RS7641, plan de diagnostic d'une chaîne de traction d'un véhicule électrique | https://www.francecompetences.fr/recherche/rs/7641/ |
| VE-ES-EM | BOE, Real Decreto 453/2010, Técnico en Electromecánica de Vehículos Automóviles | https://www.boe.es/eli/es/rd/2010/04/16/453 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| vehel:fr-pcs | France, INSEE's list of trades for unit 634C (skilled mechanics who maintain and repair motor vehicles) names: Mécanicien réparateur automobile. The car electricians have their own unit (633C, Electricien automobile), with one usable band, 30 000 to 34 999 euros for all ages, the same as that of the mechanics; the mechanics' bands by age therefore stand for them | 634C | unit | INSEE-PCS634C | 2026-12-23 |
| vehel:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634C skilled mechanics who maintain and repair motor vehicles, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vehel:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (vehel:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vehel:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (vehel:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vehel:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (vehel:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vehel:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (vehel:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vehel:us-oes | United States, wages of electronic equipment installers and repairers, motor vehicles (SOC 49-2096), May 2025: P10 35,590, P25 43,310, median 48,420, P75 58,500, P90 70,170 | 48420 | USD a year | ONET-W | 2026-12-22 |
| vehel:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (vehel:us-oes) | 35590 | USD a year | ONET-W | 2026-12-22 |
| vehel:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (vehel:us-oes) | 43310 | USD a year | ONET-W | 2026-12-22 |
| vehel:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (vehel:us-oes) | 45860 | USD a year | ONET-W | 2026-12-22 |
| vehel:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (vehel:us-oes) | 48420 | USD a year | ONET-W | 2026-12-22 |
| vehel:br-est-5 | Estimate, Brazil, 5 years: the basic pay of the town (veh:br-sma) times one grade of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.03 | 4326.00 | BRL a month | VH-BR-SMA | 2026-12-22 |
| vehel:br-est-10 | Estimate, Brazil, 10 years: the basic pay of the town (veh:br-sma) times two grades of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.0609 | 4455.78 | BRL a month | VH-BR-SMA | 2026-12-22 |
| vehel:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 14,970 x 1.0609 | 15882 | INR a month | VH-IN-PY | 2026-12-22 |
| vehel:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 14,970 x 1.2299 | 18412 | INR a month | VH-IN-PY | 2026-12-22 |
| vehel:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.0315 (indpay:id-sen) | 3818000--3818000 | IDR a month | VH-ID-JT | 2026-12-22 |
| vehel:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.064 (indpay:id-sen) | 3939000--3939000 | IDR a month | VH-ID-JT | 2026-12-22 |
| vehel:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.1677 (indpay:id-sen) | 4322000--4322000 | IDR a month | VH-ID-JT | 2026-12-22 |
| vehel:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 38,000 is the figure of the careers service for experienced workers (vehel:uk-hours) | 24780 | GBP a year | VE-UK-NCS | 2026-12-22 |
| vehel:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (38,000 - 24,780), rounded; 38,000 is the figure of the careers service for experienced workers (vehel:uk-hours) | 28080 | GBP a year | VE-UK-NCS | 2026-12-22 |
| vehel:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (38,000 - 24,780), rounded; 38,000 is the figure of the careers service for experienced workers (vehel:uk-hours) | 31390 | GBP a year | VE-UK-NCS | 2026-12-22 |
| vehel:uk-hours | United Kingdom, auto electrician: 23,000 for starters, 38,000 for experienced workers; 40 to 44 hours a week between 8am and 6pm | 40--44 | hours a week | VE-UK-NCS | 2026-12-22 |
| vehel:uk-tasks | United Kingdom, same page: readings from the engine's control unit with a laptop; test wiring; find and mend faults; use the makers' circuit diagrams; fit new parts; work on hybrid and electric systems; fill in repair sheets | 7 | tasks | VE-UK-NCS | 2026-12-22 |
| vehel:uk-route | United Kingdom, same page: an advanced apprenticeship of around 3 years, usually with 5 GCSEs including English and mathematics; a vehicle course with auto electrics; or a direct application by an experienced mechanic | 3 | years | VE-UK-NCS | 2026-12-22 |
| vehel:fr-rnq9 | France, list of posts of the car trade 2026: specialist electrician step 6, technician for vehicle electrics and electronics step 9, with 10 and 11 for added tasks | 6--9 | step | VH-FR-RNQ | 2026-12-22 |
| vehel:uk-trim | United Kingdom, same page, two apprenticeships named: service and maintenance technician; vehicle damage, mechanical, electrical and trim technician | 2 | apprenticeships | VE-UK-NCS | 2026-12-22 |
| vehel:uk-next | United Kingdom, same page: workshop controller or manager, automotive or motorsport engineer, trainer, own business | 5 | moves | VE-UK-NCS | 2026-12-22 |
| vehel:us-ctx | United States, installers and repairers of vehicle electronics: exactness extremely important 75 %; time pressure daily 63 %; more than 40 hours a week 75 %; noise daily 73 %; cramped positions daily 45 %; contaminants daily 58 %; indoors without climate control daily 69 %; small cuts and burns daily 41 % | 75 / 63 / 75 / 73 / 45 / 58 / 69 / 41 | % of answers | VE-US-ONET | 2026-12-22 |
| vehel:us-tasks | United States, same group: install stereos, navigation, communication and security systems; test with oscilloscope and voltmeter; ask customers about the fault; splice and solder wires; run cables; take out seats, carpets and door linings and put them back; drill and cut openings; record results | 8 | tasks | VE-US-ONET | 2026-12-22 |
| vehel:us-emp | United States, same group: 8,600 employees in 2025, expected to decline by 2035; about 400 openings a year | 8600 / 400 | employees / openings | VE-US-ONET | 2026-12-22 |
| vehel:in-aee | India, trade Mechanic Auto Electrical and Electronics: 1 year, 1,200 hours and 150 at work; tenth class; from 14 years; 20 to a class; wiring, joints, ignition, battery, power steering module, anti-lock brakes, comfort systems, engine sensors, air conditioning, lights | 1 / 1200 / 150 / 20 | year / hours / hours / trainees | VE-IN-AEE | 2026-12-22 |
| vehel:in-ev | India, trade Mechanic Electric Vehicle: 2 years, tenth class, 24 to a class; second year motor and its controller, battery pack and its management system, chargers, regenerative braking, control units and their protocols, fault finding | 2 / 24 | years / trainees | VE-IN-EV | 2026-12-22 |
| vehel:in-evb | India, same curriculum: trainees map how full a battery is while it charges and discharges, learn to handle, store and dispose of high-voltage batteries, and work through what to do when a charger does not answer | 3 | exercises | VE-IN-EV | 2026-12-22 |
| vehel:fr-bat | France, technician for the batteries of electric and hybrid vehicles, two options: maintenance, or taking apart and recycling | 2 | options | VE-FR-BAT | 2026-12-22 |
| vehel:fr-rs | France, separate certificate in planning the diagnosis of the drive of an electric vehicle | 1 | certificate | VE-FR-RS | 2026-12-22 |
| vehel:es-uc | Spain, units on electrics in the vehicle title: charging and starting systems, auxiliary circuits, safety and comfort systems | 3 | units | VE-ES-EM | 2026-12-22 |
