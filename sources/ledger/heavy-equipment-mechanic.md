# Ledger --- Heavy equipment mechanic (prefix `hvyeq`), Book 2, written 2026-12-22

Pay: agreement for farm, building and handling machinery, March 2026 (France); metal and engineering agreement, group F (Netherlands); metal agreement of the Madrid region, 2026 (Spain); construction agreement, metal trades, 2026 (Portugal); notice of a town in Goiás, 2026 (Brazil); public companies BEML and BHEL (India); sectoral minimum of Semarang for the hire of construction machines (Indonesia); Saudi class C; national wages of occupation 49-3042 (United States); legal minimum to the figure of the careers service (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS634D | INSEE, PCS 2003, unit 634d, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/634d |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3042, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3042.00 |
| VH-FR-SDLM | Agreement for farm, building and handling machinery (SDLM), amendment no. 16, March 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| VH-PT-CON | Portuguese construction agreement 2026, metal trades (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-BR-SMA | São Miguel do Araguaia, notice of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| IP-IN-BEML | BEML, operators on tenure basis, notice of 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-IN-BHEL | BHEL, pay scales (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ES-MQ | Real Decreto 255/2011, Técnico en Electromecánica de Maquinaria (as read for `veh`) | sources/ledger/study-vehicles.md |
| HE-UK-NCS | National Careers Service, Construction plant mechanic | https://nationalcareers.service.gov.uk/job-profiles/construction-plant-mechanic |
| HE-US-ONET | O*NET OnLine, Mobile Heavy Equipment Mechanics, Except Engines 49-3042.00 | https://www.onetonline.org/link/details/49-3042.00 |
| HE-US-OPM | Office of Personnel Management, Job Grading Standard for Heavy Mobile Equipment Mechanic, 5803 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5800/fws5803.pdf |
| HE-UK-HSET | Health and Safety Executive, safety alert FOD 2-2017, Track tensioning incident | https://www.hse.gov.uk/safetybulletins/track-tensioning.htm |
| HE-UK-HSEP | Health and Safety Executive, Construction, mobile plant and machinery, questions and answers | https://www.hse.gov.uk/construction/faq-plant.htm |
| HE-IN-DGT | DGT, India, Mechanic Mining Machinery, curriculum | https://dgt.gov.in/sites/default/files/2024-01/Mech.%20Mining%20Machinery_CTS2.0_NSQF-4.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| hvyeq:fr-pcs | France, INSEE's list of trades for unit 634D (skilled mechanics who maintain and repair equipment outside industry) names: Mécanicien dépanneur (hors industrie); Mécanicien d'entretien (hors industrie, transport) | 634D | unit | INSEE-PCS634D | 2026-12-23 |
| hvyeq:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634D skilled mechanics who maintain and repair equipment outside industry, full-time jobs held all year, median band of gross annual pay by age: 19-22 28 000 à 29 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| hvyeq:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (hvyeq:fr-bts), work taken to start at about 20, age group ages 19--22 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| hvyeq:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (hvyeq:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| hvyeq:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (hvyeq:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| hvyeq:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (hvyeq:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| hvyeq:us-oes | United States, wages of mobile heavy equipment mechanics, except engines (SOC 49-3042), May 2025: P10 46,820, P25 56,970, median 65,510, P75 79,270, P90 94,460 | 65510 | USD a year | ONET-W | 2026-12-23 |
| hvyeq:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (hvyeq:us-oes) | 46820 | USD a year | ONET-W | 2026-12-23 |
| hvyeq:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (hvyeq:us-oes) | 56970 | USD a year | ONET-W | 2026-12-23 |
| hvyeq:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (hvyeq:us-oes) | 61240 | USD a year | ONET-W | 2026-12-23 |
| hvyeq:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (hvyeq:us-oes) | 65510 | USD a year | ONET-W | 2026-12-23 |
| hvyeq:br-est-5 | Estimate, Brazil, 5 years: the basic pay of the town (veh:br-sma) times one grade of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.03 | 4326.00 | BRL a month | VH-BR-SMA | 2026-12-22 |
| hvyeq:br-est-10 | Estimate, Brazil, 10 years: the basic pay of the town (veh:br-sma) times two grades of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.0609 | 4455.78 | BRL a month | VH-BR-SMA | 2026-12-22 |
| hvyeq:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-semh, veh:id-semh) times the seniority factor 1.0315 (indpay:id-sen) | 3838000--3838000 | IDR a month | VH-ID-JT | 2026-12-22 |
| hvyeq:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-semh, veh:id-semh) times the seniority factor 1.064 (indpay:id-sen) | 3959000--3959000 | IDR a month | VH-ID-JT | 2026-12-22 |
| hvyeq:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-semh, veh:id-semh) times the seniority factor 1.1677 (indpay:id-sen) | 4345000--4345000 | IDR a month | VH-ID-JT | 2026-12-22 |
| hvyeq:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 44,000 is the figure of the careers service for experienced workers (hvyeq:uk-hours) | 24780 | GBP a year | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (44,000 - 24,780), rounded; 44,000 is the figure of the careers service for experienced workers (hvyeq:uk-hours) | 29580 | GBP a year | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (44,000 - 24,780), rounded; 44,000 is the figure of the careers service for experienced workers (hvyeq:uk-hours) | 34390 | GBP a year | HE-UK-NCS | 2026-12-22 |
| hvyeq:nl-place | Netherlands, metal and engineering agreement: a heavy equipment mechanic placed in group F, one above the farm machinery technician, assumed by this book | F | group | IP-NL-MT | 2026-12-22 |
| hvyeq:us-5803 | United States, federal standard, heavy mobile equipment mechanic: the repairer of grade 8 gets help with harder repairs; the mechanic of grade 10, the full level of the trade, finds faults in hydraulic and other main systems by eye, by ear and with test equipment, decides how much repair is needed, and works with little or no review; tanks, missile carriers, locomotives, dock and floating cranes belong to grade 11 | 8 / 10 / 11 | grades | HE-US-OPM | 2026-12-22 |
| hvyeq:us-5803t | United States, same standard, test equipment named: engine analysers, dynamometers, exhaust analysers, injector testers, voltmeters, micrometers, calipers, dial indicators; parts fitted to set clearances: pistons, valves, bearings, gears, cylinders | 8 | instruments | HE-US-OPM | 2026-12-22 |
| hvyeq:uk-hours | United Kingdom, construction plant mechanic: 40 to 44 hours a week, evenings or weekends, away from home; 26,000 for starters, 44,000 for experienced workers | 40--44 | hours a week | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-route | United Kingdom, same page: apprenticeship of 2 to 3 years: construction equipment maintenance mechanic (level 2, some GCSEs), construction equipment maintenance technician or lift truck and powered access technician (level 3, usually 5 GCSEs including English and mathematics); a college course; or a direct application with experience of forklifts, lorries, buses, military vehicles or farm machines | 2--3 | years | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-card | United Kingdom, same page: a construction skills card (CSCS) or an equal one is needed to train and work on a building site; a full driving licence is required | 2 | papers | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-tasks | United Kingdom, same page: visits clients for routine work and breakdowns; finds problems with tools and digital equipment; services building machines, forklifts and heavy machinery; inspects engines, gearboxes, electrics and hydraulics; takes parts apart and puts them together; tests and safety checks before signing off; records | 7 | tasks | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-place | United Kingdom, same page: building site or workshop; dirty, noisy, physically demanding; nights away from home are possible; protective clothing | 4 | conditions | HE-UK-NCS | 2026-12-22 |
| hvyeq:uk-next | United Kingdom, same page: construction plant technician, technical services representative, supervisor or manager of a repair workshop, own service and repair business, training apprentices | 5 | moves | HE-UK-NCS | 2026-12-22 |
| hvyeq:us-ctx | United States, mobile heavy equipment mechanics: protective equipment daily 100 %; hands busy almost all the time 88 %; indoors without climate control daily 80 %; contaminants daily 78 %; dangerous equipment daily 71 %; cramped positions daily 69 %; noise daily 62 %; telephone daily 62 %; very hot or cold daily 60 %; outdoors daily 55 % | 100 / 88 / 80 / 78 / 71 / 69 / 62 / 62 / 60 / 55 | % of answers | HE-US-ONET | 2026-12-22 |
| hvyeq:us-resp | United States, same group: decides something every day 79 %; work in a team extremely important 57 %; consequence of an error extremely serious 43 % | 79 / 57 / 43 | % of answers | HE-US-ONET | 2026-12-22 |
| hvyeq:us-tasks | United States, same group: replace worn parts; test after repair; operate machines to find defects; read manuals, blueprints and drawings; take machines apart with hoists; repair gearboxes and crawler heads; rewire; measure wear with micrometers; weld; fit bearings; keep the stock of parts; plan maintenance and keep service records | 12 | tasks | HE-US-ONET | 2026-12-22 |
| hvyeq:us-emp | United States: 180,300 employees in 2025, expected to grow by 7 % or more by 2035; 15,000 openings a year | 180300 / 7 / 15000 | employees / % / openings | HE-US-ONET | 2026-12-22 |
| hvyeq:uk-track | United Kingdom, safety alert of 2017: the tracks of a machine are tightened by pumping grease into a short cylinder with a hand gun; on a piling rig the grease nipple came off, the grease under high pressure was injected into the fitter, who died; parts that have come off under pressure must not be fitted or used again | 1 | case | HE-UK-HSET | 2026-12-22 |
| hvyeq:uk-hitch | United Kingdom, quick hitches that change the bucket of an excavator: several fatal accidents in five years; most with semi-automatic hitches, which need a pin to lock them; without the pin the machine still works, but after a loss of power the bucket falls off | 1 | pin | HE-UK-HSEP | 2026-12-22 |
| hvyeq:us-opmw | United States, same standard: tiring and awkward positions for long periods, on top of, under and inside machines; parts of up to 18 kilograms lifted without help, heavier ones with others or with hoists; draughts and loud noise inside, mud, snow and ice outside; cuts, burns, bruises, electric shock and falls | 18 | kg | HE-US-OPM | 2026-12-22 |
| hvyeq:uk-trackr | United Kingdom, same alert: tension stays within the limits of the maker; a track that keeps losing tension is examined for the cause and not tightened more; only trained people tighten tracks, and each time is entered in the log of the machine; tracks are cleaned every day | 4 | rules | HE-UK-HSET | 2026-12-22 |
| hvyeq:in-iti | India, trade Mechanic Mining Machinery: 2 years, 2,400 hours and 300 hours at work; tenth class with science and mathematics; from 14 years; 24 to a class | 2 / 2400 / 300 / 24 | years / hours / hours at work / trainees | HE-IN-DGT | 2026-12-22 |
| hvyeq:in-cont | India, same curriculum: first year fitting to 0.2 mm, lathe work, pumps, engines, electricity; second year hydraulics, tyres, then operation and maintenance of hydraulic shovels, walking draglines, blast hole drills, bulldozers, wheel loaders, dumpers, motor graders and surface miners, and conveyor belts | 0.2 | mm | HE-IN-DGT | 2026-12-22 |
