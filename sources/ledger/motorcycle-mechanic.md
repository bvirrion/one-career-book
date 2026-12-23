# Ledger --- Motorcycle mechanic (prefix `motom`), Book 2, written 2026-12-22

Pay: INSEE unit 634C (France); agreement of the car and two-wheeler trade, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); metalworking agreement, April 2026 (Portugal); town notice in Goiás, vehicle mechanic (Brazil); legal minimum of the automobile workshops of Puducherry (India); sectoral minimum of Demak for the motorcycle industry (Indonesia); Saudi class C; 49-3052 (United States); careers service (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`, `minw`, `gaseng`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3052, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3052.00 |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| VH-BR-SMA | São Miguel do Araguaia, notice of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| MO-UK-NCS | National Careers Service, Motorcycle mechanic | https://nationalcareers.service.gov.uk/job-profiles/motorcycle-mechanic |
| MO-US-ONET | O*NET OnLine, Motorcycle Mechanics 49-3052.00 | https://www.onetonline.org/link/details/49-3052.00 |
| MO-IN-DGT | DGT, India, Mechanic Two and Three Wheeler, curriculum | https://dgt.gov.in/sites/default/files/2025-01/Mech%20Two%20%26%20Three%20Wheeler_CTS2.0_NSQF-3.5.pdf |
| MO-ES-EM | BOE, Real Decreto 453/2010, Técnico en Electromecánica de Vehículos Automóviles | https://www.boe.es/eli/es/rd/2010/04/16/453 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| motom:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634C Mécaniciens qualifiés en maintenance, entretien, réparation : automobile, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| motom:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (motom:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| motom:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (motom:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| motom:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (motom:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| motom:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (motom:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| motom:us-oes | United States, wages of motorcycle mechanics (SOC 49-3052), May 2025: P10 34,770, P25 39,550, median 48,580, P75 61,510, P90 74,400 | 48580 | USD a year | ONET-W | 2026-12-22 |
| motom:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (motom:us-oes) | 34770 | USD a year | ONET-W | 2026-12-22 |
| motom:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (motom:us-oes) | 39550 | USD a year | ONET-W | 2026-12-22 |
| motom:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (motom:us-oes) | 44060 | USD a year | ONET-W | 2026-12-22 |
| motom:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (motom:us-oes) | 48580 | USD a year | ONET-W | 2026-12-22 |
| motom:br-est-5 | Estimate, Brazil, 5 years: the basic pay of the town (veh:br-sma) times one grade of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.03 | 4326.00 | BRL a month | VH-BR-SMA | 2026-12-22 |
| motom:br-est-10 | Estimate, Brazil, 10 years: the basic pay of the town (veh:br-sma) times two grades of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.0609 | 4455.78 | BRL a month | VH-BR-SMA | 2026-12-22 |
| motom:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 15,296 x 1.0609 | 16228 | INR a month | VH-IN-PY | 2026-12-22 |
| motom:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 15,296 x 1.2299 | 18813 | INR a month | VH-IN-PY | 2026-12-22 |
| motom:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-moto, veh:id-moto) times the seniority factor 1.0315 (indpay:id-sen) | 3237000--3237000 | IDR a month | VH-ID-JT | 2026-12-22 |
| motom:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-moto, veh:id-moto) times the seniority factor 1.064 (indpay:id-sen) | 3338000--3338000 | IDR a month | VH-ID-JT | 2026-12-22 |
| motom:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-moto, veh:id-moto) times the seniority factor 1.1677 (indpay:id-sen) | 3664000--3664000 | IDR a month | VH-ID-JT | 2026-12-22 |
| motom:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 40,000 is the figure of the careers service for experienced workers (motom:uk-hours) | 24780 | GBP a year | MO-UK-NCS | 2026-12-22 |
| motom:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (40,000 - 24,780), rounded; 40,000 is the figure of the careers service for experienced workers (motom:uk-hours) | 28580 | GBP a year | MO-UK-NCS | 2026-12-22 |
| motom:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (40,000 - 24,780), rounded; 40,000 is the figure of the careers service for experienced workers (motom:uk-hours) | 32390 | GBP a year | MO-UK-NCS | 2026-12-22 |
| motom:uk-hours | United Kingdom, motorcycle mechanic: 38 to 40 hours a week, between 8 in the morning and 6 in the evening; 25,000 for starters, 40,000 for experienced workers | 38--40 | hours a week | MO-UK-NCS | 2026-12-22 |
| motom:uk-route | United Kingdom, same page: a college course; an apprenticeship as motorcycle technician, level 3, around 3 years, usually with 5 GCSEs including English and mathematics; or a direct application with experience in repairing vehicles; volunteering at races is suggested; a valid motorcycle licence is usually needed | 3 | years | MO-UK-NCS | 2026-12-22 |
| motom:uk-tasks | United Kingdom, same page: mechanical, electrical and electronic checks; makers' guides; finding faults; stripping, rebuilding and tuning engines; road tests; advice on time and cost; service records; changing motorcycles to the owner's wishes | 8 | tasks | MO-UK-NCS | 2026-12-22 |
| motom:uk-next | United Kingdom, same page: diagnostic technician, workshop manager, examiner of motorcycles for the yearly test, own business for sales and repairs, custom building | 5 | moves | MO-UK-NCS | 2026-12-22 |
| motom:us-ctx | United States, motorcycle mechanics: hands busy almost all the time 100 %; contaminants daily 98 %; standing almost all the time 93 %; noise daily 87 %; exactness extremely important 79 %; consequence of an error extremely serious 84 %; protective equipment daily 75 %; minor cuts and burns daily 57 %; time pressure daily 57 %; more than 40 hours a week 53 %; bending almost all the time 47 % | 100 / 98 / 93 / 87 / 79 / 84 / 75 / 57 / 57 / 53 / 47 | % of answers | MO-US-ONET | 2026-12-22 |
| motom:us-ctx2 | United States, same group: on an open vehicle or machine every day 58 %; room with climate control daily 64 %; constant contact with others 78 %; very high responsibility for the safety of others 53 % | 58 / 64 / 78 / 53 | % of answers | MO-US-ONET | 2026-12-22 |
| motom:us-tasks | United States, same group: listens to engines, looks at frames, talks with customers; connects test panels and measures ignition timing and generator output; takes engines apart and replaces pistons, rings, valves; repairs forks, gearboxes, brakes, drive chains; changes and balances tyres; fits accessories; finds electrical faults; beats out dents and welds cracks in frames | 9 | tasks | MO-US-ONET | 2026-12-22 |
| motom:us-emp | United States: 14,200 employees in 2025, expected to grow by 1 to 2 % by 2035; 1,400 openings a year | 14200 / 1--2 / 1400 | employees / % / openings | MO-US-ONET | 2026-12-22 |
| motom:us-free | United States, same group: a lot of freedom to determine tasks, priorities and goals 62 %; work with a group extremely important 50 % | 62 / 50 | % of answers | MO-US-ONET | 2026-12-22 |
| motom:us-ratio | United States, employees in 2025: 825,800 car mechanics (carme:us-emp) against 14,200 motorcycle mechanics (motom:us-emp) | 58 | to one | MO-US-ONET | 2026-12-22 |
| motom:in-iti | India, trade Mechanic Two and Three Wheeler: 1 year (1,200 hours and 150 in a workplace), tenth class with science and mathematics, from 14 years, 20 to a class | 1 / 20 | year / trainees | MO-IN-DGT | 2026-12-22 |
| motom:in-skills | India, same curriculum: engine taken apart and put together in the order of the manual; cylinder head, valves, piston, crankshaft; smoke, knocking and other noises; fuel tank; steering and suspension of three-wheelers; brakes, gearbox; gas fuel systems; electric two- and three-wheelers | 9 | skills | MO-IN-DGT | 2026-12-22 |
| motom:es-jobs | Spain, posts open to holders of the electromechanical title: mechanic of engines and their systems for cars and motorcycles, among others | 1 | post | MO-ES-EM | 2026-12-22 |
