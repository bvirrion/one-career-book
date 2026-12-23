# Ledger --- Vehicle body repairer (prefix `vbody`), Book 2, written 2026-12-22

Pay: INSEE unit 634A (France); agreement of the car and two-wheeler trade, job family of accident repair, February 2026 (Netherlands); vehicle workshops of Navarra, 2025 (Spain); construction agreement 2026, metal trades (Portugal); regional minimum of Paraná (Brazil); legal minimum of the automobile workshops of Puducherry (India); sectoral minimum of the city of Tangerang (Indonesia); Saudi class B; 49-3021 (United States); ASHE 5232 (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3021, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3021.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| VH-UK-ISO | Health and Safety Executive, 2-pack isocyanate paints (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-BAN | Banten, sectoral minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| IP-BR-PR2 | Paraná, regional minimum 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| VB-UK-NCS | National Careers Service, Vehicle body repairer | https://nationalcareers.service.gov.uk/job-profiles/vehicle-body-repairer |
| VB-US-ONET | O*NET OnLine, Automotive Body and Related Repairers 49-3021.00 | https://www.onetonline.org/link/details/49-3021.00 |
| VB-NL-2 | KiesMBO, Autoschadehersteller | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/autoschadehersteller |
| VB-NL-3 | KiesMBO, Eerste autoschadehersteller | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/eerste-autoschadehersteller |
| VB-IN-DGT | DGT, India, Mechanic Auto Body Repair, curriculum | https://dgt.gov.in/sites/default/files/2025-01/Mech.%20Auto%20Body%20Repair_CTS2.0_NSQF-3.5.pdf |
| VB-ES-CA | BOE, Real Decreto 176/2008, Técnico en Carrocería | https://www.boe.es/eli/es/rd/2008/02/08/176 |
| UK-SE-0403 | Skills England, apprenticeship standard Vehicle damage panel technician (version for delivery in December 2026) | https://skillsengland.education.gov.uk/apprenticeships/st0403-v1-3 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| vbody:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634A Carrossiers d'automobiles qualifiés, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vbody:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (vbody:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vbody:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (vbody:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vbody:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (vbody:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vbody:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (vbody:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| vbody:us-oes | United States, wages of automotive body and related repairers (SOC 49-3021), May 2025: P10 36,910, P25 45,750, median 54,890, P75 69,200, P90 87,940 | 54890 | USD a year | ONET-W | 2026-12-22 |
| vbody:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (vbody:us-oes) | 36910 | USD a year | ONET-W | 2026-12-22 |
| vbody:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (vbody:us-oes) | 45750 | USD a year | ONET-W | 2026-12-22 |
| vbody:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (vbody:us-oes) | 50320 | USD a year | ONET-W | 2026-12-22 |
| vbody:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (vbody:us-oes) | 54890 | USD a year | ONET-W | 2026-12-22 |
| vbody:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5232 Vehicle body builders and repairers, full-time employee jobs (15.0 thousand): gross annual pay, P10 26,066, P25 30,831, median 35,030, P75 43,427 | 35030 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| vbody:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (vbody:uk-ashe) | 26070 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| vbody:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (vbody:uk-ashe) | 30830 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| vbody:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (vbody:uk-ashe) | 32930 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| vbody:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (vbody:uk-ashe) | 35030 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| vbody:br-est-5 | Estimate, Brazil, 5 years: the regional minimum (indpay:br-pr-3) times one grade of 3 % (indpay:br-imb-step, a public body): 2,250.04 x 1.03 | 2317.54 | BRL a month | IP-BR-PR2 | 2026-12-22 |
| vbody:br-est-10 | Estimate, Brazil, 10 years: the regional minimum (indpay:br-pr-3) times two grades of 3 % (indpay:br-imb-step, a public body): 2,250.04 x 1.0609 | 2387.07 | BRL a month | IP-BR-PR2 | 2026-12-22 |
| vbody:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 14,970 x 1.0609 | 15882 | INR a month | VH-IN-PY | 2026-12-22 |
| vbody:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 14,970 x 1.2299 | 18412 | INR a month | VH-IN-PY | 2026-12-22 |
| vbody:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-tang, veh:id-tang) times the seniority factor 1.0315 (indpay:id-sen) | 5959000--5959000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| vbody:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-tang, veh:id-tang) times the seniority factor 1.064 (indpay:id-sen) | 6147000--6147000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| vbody:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-tang, veh:id-tang) times the seniority factor 1.1677 (indpay:id-sen) | 6746000--6746000 | IDR a month | VH-ID-BAN | 2026-12-22 |
| vbody:uk-hours | United Kingdom, vehicle body repairer: 42 to 44 hours a week, evenings and weekends possible; 22,000 for starters, 40,000 for experienced workers | 42--44 | hours a week | VB-UK-NCS | 2026-12-22 |
| vbody:uk-tasks | United Kingdom, same page: assess the damage and decide on the repair; take off damaged panels; smooth dents; fill small holes and rust; make panels and weld them in; match the colour; keep a record for the customer | 7 | tasks | VB-UK-NCS | 2026-12-22 |
| vbody:uk-route | United Kingdom, same page: advanced apprenticeships for panel, paint and accident repair technicians, usually with 5 GCSEs including English and mathematics; college courses in body repair; or a direct application by a trained mechanic or sprayer | 3 | apprenticeships | VB-UK-NCS | 2026-12-22 |
| vbody:uk-next | United Kingdom, same page: lead technician, supervisor or bodyshop manager, damage assessor for a workshop or an insurance company, own business, mobile repairs | 5 | moves | VB-UK-NCS | 2026-12-22 |
| vbody:uk-near | United Kingdom, isocyanate paints: other people in bodyshops, such as maintenance staff, managers and those who work close to the spray booth, are sometimes affected as well | 1 | warning | VH-UK-ISO | 2026-12-22 |
| vbody:us-ctx | United States, body repairers: contaminants daily 100 %; noise daily 84 %; hazardous conditions daily 81 %; protective equipment daily 88 %; more than 40 hours a week 66 %; bending or twisting almost always 52 %; time pressure daily 53 %; indoors without climate control daily 74 %; kneeling or crouching at least half of the time 81 %; hands always busy 95 % | 100 / 84 / 81 / 88 / 66 / 52 / 53 / 74 / 81 / 95 | % of answers | VB-US-ONET | 2026-12-22 |
| vbody:us-tasks | United States, same group: read the damage report and the cost estimate; cut out damaged sections; pull frames straight on a hydraulic bench with chains or clamps; hold a block behind a dent and beat it out with a hammer; fill what cannot be beaten out; weld in new parts and grind the seams; prime and paint; test drive | 8 | tasks | VB-US-ONET | 2026-12-22 |
| vbody:us-emp | United States: 163,200 employees in 2025, expected to grow by 3 to 4 % by 2035; 12,600 openings a year | 163200 / 3--4 / 12600 | employees / % / openings | VB-US-ONET | 2026-12-22 |
| vbody:nl-2 | Netherlands, accident repairer, level 2: 1 to 2 years, at school or at work; taking parts off and on, beating out dents, welding, electronic systems; entry with the vmbo diploma of any track; 45 % of students passed in the last school year | 1--2 / 45 | years / % | VB-NL-2 | 2026-12-22 |
| vbody:nl-3 | Netherlands, first accident repairer, level 3: 2 to 3 years; also decides on the method of repair; entry with the vmbo diploma of the middle or upper track, or level 2 | 2--3 | years | VB-NL-3 | 2026-12-22 |
| vbody:nl-film | Netherlands, film of an apprentice in Honselersdijk: the damage comes in, parts are replaced or repaired, sprayed, and the car is handed over clean; the film of another shop names intake, taking apart, plate work, paint, and dents removed without spraying | 5 | steps | VB-NL-2 | 2026-12-22 |
| vbody:in-iti | India, trade Mechanic Auto Body Repair: 1 year, tenth class, from 14 years, 20 to a class; welding, plasma cutter, minor and structural damage, measuring systems, straightening the frame, plastic parts, doors and glass, windscreens glued in | 1 / 20 | year / trainees | VB-IN-DGT | 2026-12-22 |
| vbody:in-alu | India, same curriculum: kinds of bodies, from the ladder frame to the body without a frame, and aluminium vehicles | 3 | kinds of construction | VB-IN-DGT | 2026-12-22 |
| vbody:es-jobs | Spain, posts open to holders of the bodywork title: sheet-metal repairer and painter for cars, heavy vehicles, tractors, machines for farms, mines and building sites, and trains; fitter of windscreens and accessories | 3 | posts | VB-ES-CA | 2026-12-22 |
| vbody:es-new | Spain, same decree, what will change in the trade: new alloys and composites that make vehicles lighter, new ways of joining parts, new treatments against rust, new effects in paint, equipment of higher precision, stricter quality checks for safety | 6 | changes | VB-ES-CA | 2026-12-22 |
| vbody:uk-std | England, apprenticeship standard Vehicle damage panel technician, level 3: typical duration, without the assessment | 36 | months | UK-SE-0403 | 2026-12-22 |
