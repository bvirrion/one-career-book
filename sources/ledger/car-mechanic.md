# Ledger --- Car mechanic (prefix `carme`), Book 2, written 2026-12-22

Pay: INSEE unit 634C (France); agreement of the car and two-wheeler trade, February 2026 (Netherlands); vehicle workshops of Navarra, 2025 (Spain); Porto traders' agreement 2026 (Portugal); notice of a town in Goiás, 2026 (Brazil); legal minimum of the automobile workshops of Puducherry, 2024 (India); minimum wage of the city of Semarang (Indonesia); Saudi class C; 49-3023 (United States); ASHE 5231 (United Kingdom). Shared rows used: `veh`, `minw`, `indpay`, `indrt`, `elec`, `stappr`.

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3023, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3023.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-BR-SMA | São Miguel do Araguaia, notice of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| CM-UK-NCS | National Careers Service, Motor mechanic | https://nationalcareers.service.gov.uk/job-profiles/motor-mechanic |
| CM-UK-MOT | GOV.UK, Become an MOT tester | https://www.gov.uk/become-an-mot-tester |
| CM-UK-STD | Skills England, ST0033, Motor vehicle service and maintenance technician (light vehicle) | https://skillsengland.education.gov.uk/apprenticeships/st0033-v1-5 |
| CM-US-ONET | O*NET OnLine, Automotive Service Technicians and Mechanics 49-3023.00 | https://www.onetonline.org/link/details/49-3023.00 |
| CM-NL-MBO | KiesMBO, Allround technicus voertuigen en mobiele werktuigen (figures and film) | https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/mobiliteit-en-techniek/allround-technicus-voertuigen-en-mobiele-werktuigen |
| CM-IN-DGT | DGT, India, Mechanic Motor Vehicle, curriculum | https://dgt.gov.in/sites/default/files/2026-09/Mechanic-Motor-Vehicle_CTS2.0_NSQF-4_0.pdf |
| CM-FR-CAP | France compétences, RNCP40997, CAP Maintenance des véhicules | https://www.francecompetences.fr/recherche/rncp/40997/ |
| CM-ES-EM | BOE, Real Decreto 453/2010, Técnico en Electromecánica de Vehículos Automóviles | https://www.boe.es/eli/es/rd/2010/04/16/453 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| carme:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634C Mécaniciens qualifiés en maintenance, entretien, réparation : automobile, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| carme:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (carme:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| carme:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (carme:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| carme:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (carme:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| carme:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (carme:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| carme:us-oes | United States, wages of automotive service technicians and mechanics (SOC 49-3023), May 2025: P10 34,660, P25 38,900, median 50,620, P75 70,430, P90 81,790 | 50620 | USD a year | ONET-W | 2026-12-22 |
| carme:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (carme:us-oes) | 34660 | USD a year | ONET-W | 2026-12-22 |
| carme:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (carme:us-oes) | 38900 | USD a year | ONET-W | 2026-12-22 |
| carme:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (carme:us-oes) | 44760 | USD a year | ONET-W | 2026-12-22 |
| carme:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (carme:us-oes) | 50620 | USD a year | ONET-W | 2026-12-22 |
| carme:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5231 Vehicle technicians, mechanics and electricians, full-time employee jobs (91.0 thousand): gross annual pay, P10 24,448, P25 29,963, median 37,305, P75 44,571 | 37305 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| carme:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (carme:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| carme:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (carme:uk-ashe) | 29960 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| carme:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (carme:uk-ashe) | 33630 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| carme:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (carme:uk-ashe) | 37310 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| carme:br-est-5 | Estimate, Brazil, 5 years: the basic pay of the town (veh:br-sma) times one grade of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.03 | 4326.00 | BRL a month | VH-BR-SMA | 2026-12-22 |
| carme:br-est-10 | Estimate, Brazil, 10 years: the basic pay of the town (veh:br-sma) times two grades of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.0609 | 4455.78 | BRL a month | VH-BR-SMA | 2026-12-22 |
| carme:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 15,296 x 1.0609 | 16228 | INR a month | VH-IN-PY | 2026-12-22 |
| carme:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 15,296 x 1.2299 | 18813 | INR a month | VH-IN-PY | 2026-12-22 |
| carme:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.0315 (indpay:id-sen) | 3818000--3818000 | IDR a month | VH-ID-JT | 2026-12-22 |
| carme:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.064 (indpay:id-sen) | 3939000--3939000 | IDR a month | VH-ID-JT | 2026-12-22 |
| carme:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.1677 (indpay:id-sen) | 4322000--4322000 | IDR a month | VH-ID-JT | 2026-12-22 |
| carme:uk-hours | United Kingdom, motor mechanic: 38 to 45 hours a week; evenings and weekends possible; 22,000 for starters, 42,000 for experienced workers | 38--45 | hours a week | CM-UK-NCS | 2026-12-22 |
| carme:uk-tasks | United Kingdom, same page: find faults with hand tools or a computer; tell customers what is needed and what it costs; maintain, repair, replace; test on the road; keep the stock and the service records; work with high-voltage batteries of hybrid and electric cars | 6 | tasks | CM-UK-NCS | 2026-12-22 |
| carme:uk-route | United Kingdom, same page: advanced apprenticeship of 2 to 3 years, usually with 5 GCSEs including English and mathematics; or a college course; or the academy of a breakdown company | 2--3 | years | CM-UK-NCS | 2026-12-22 |
| carme:uk-place | United Kingdom, same page: the workplace may be noisy and dirty and the work physically active; a driving licence may be needed | 3 | conditions | CM-UK-NCS | 2026-12-22 |
| carme:uk-next | United Kingdom, same page: master technician or diagnostic technician, roadside assistance, motorsport, electric vehicles, own business, training apprentices or teaching | 7 | moves | CM-UK-NCS | 2026-12-22 |
| carme:uk-green | United Kingdom, same page: used batteries, oil and tyres can be recycled | 3 | materials | CM-UK-NCS | 2026-12-22 |
| carme:uk-vid | United Kingdom, same page, two apprentices who look after ambulances: changing brakes was new in the first year, later engines are taken out alone; brakes one day, an engine the next; without the workshop the ambulances do not go out | 2 | apprentices | CM-UK-NCS | 2026-12-22 |
| carme:uk-std | United Kingdom, apprenticeship ST0033, level 3: 36 months; service and inspect, keep the workshop safe, find faults and repair, serve customers; works for a dealership of one maker or an independent garage with many makes | 36 | months | CM-UK-STD | 2026-12-22 |
| carme:uk-mott | United Kingdom, tester of the yearly roadworthiness test: training and an assessment every year | 1 | a year | CM-UK-MOT | 2026-12-22 |
| carme:uk-trade | United Kingdom, same standard: the car trade employs more than half a million people at about 70,000 employers | 500000 / 70000 | employees / employers | CM-UK-STD | 2026-12-22 |
| carme:uk-size | United Kingdom, same standard: in a large dealership the technician answers to a workshop controller, in a small garage to the owner or manager; in a small garage apprentices may also handle the delivery of parts | 2 | kinds of workshop | CM-UK-STD | 2026-12-22 |
| carme:us-ctx | United States, car mechanics: contaminants daily 69 %; protective equipment daily 86 %; noise daily 51 %; time pressure daily 52 %; more than 40 hours a week 52 %; standing always or almost always 43 %; small burns and cuts daily 39 %; very hot or cold daily 35 %; hands always busy 83 %; indoors without climate control daily 59 % | 69 / 86 / 51 / 52 / 52 / 43 / 39 / 35 / 83 / 59 | % of answers | CM-US-ONET | 2026-12-22 |
| carme:us-tasks | United States, same group: work through checklists of belts, hoses, steering, plugs, brakes, fuel system and wheel bearings; align wheels; repair and adjust brakes; service air conditioning, cooling and electrical systems; talk to customers about the problem; test drive | 6 | tasks | CM-US-ONET | 2026-12-22 |
| carme:us-emp | United States: 825,800 employees in 2025, expected to grow by 5 to 6 % by 2035; 66,200 openings a year | 825800 / 5--6 / 66200 | employees / % / openings | CM-US-ONET | 2026-12-22 |
| carme:nl-pass | Netherlands, all-round technician of vehicles: 59 % of the students passed in the last school year; 28 % went on to another course; chances of a work placement rated more than sufficient | 59 / 28 | % | CM-NL-MBO | 2026-12-22 |
| carme:nl-film | Netherlands, same page, film of a student: reads the faults with a laptop, then measures the alternator; bolts on an exhaust manifold at 42 newton metres; wants to finish a job without asking | 42 | newton metres | CM-NL-MBO | 2026-12-22 |
| carme:in-iti | India, trade Mechanic Motor Vehicle: 2 years, 2,400 hours and 150 hours at work a year; tenth class with science and mathematics; from 14 years; 24 to a class | 2 / 2400 / 150 / 24 | years / hours / hours a year / trainees | CM-IN-DGT | 2026-12-22 |
| carme:in-cont | India, same curriculum: first year measuring, electricity, batteries, welding, brakes, engine taken apart and put together, starter and alternator; second year gearbox, clutch, axles, steering, suspension, air conditioning, driving, electric, hybrid and hydrogen vehicles | 2 | years | CM-IN-DGT | 2026-12-22 |
| carme:fr-jobs | France, holders of the CAP work as mechanics for car maintenance or in fast-fit service; places: makers' networks, independent mechanics, car centres, quick repairers and tyre firms | 5 | kinds of workplace | CM-FR-CAP | 2026-12-22 |
| carme:es-jobs | Spain, the title is built on three vocational qualifications: engine and its auxiliary systems, transmission and running gear, electrical and electronic systems | 3 | qualifications | CM-ES-EM | 2026-12-22 |
