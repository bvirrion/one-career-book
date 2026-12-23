# Ledger --- Agricultural machinery technician (prefix `agmac`), Book 2, written 2026-12-22

Pay: agreement for farm, building and handling machinery, March 2026 (France); metal and engineering agreement, group E (Netherlands); metal agreement of the Madrid region, 2026 (Spain); agreement of a group of milk co-operatives that also repairs farm equipment (Portugal); notice of a town in Goiás, 2026 (Brazil); legal minimum of the automobile workshops of Puducherry (India); minimum wage of the district of Cilacap (Indonesia); Saudi class C; 49-3041 (United States); legal minimum to the figure of the careers service (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS634C | INSEE, PCS 2003, unit 634c, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/634c |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 49-3041, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/49-3041.00 |
| VH-FR-SDLM | Agreement for farm, building and handling machinery (SDLM), amendment no. 16, March 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ES-MQ | Real Decreto 255/2011, Técnico en Electromecánica de Maquinaria (as read for `veh`) | sources/ledger/study-vehicles.md |
| IP-NL-MT | FNV, cao Metaal en Techniek, Metaalbewerkingsbedrijf, 2026--2028 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| IP-ES-MET | Madrid metal agreement, tables 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |
| VH-PT-LAC | Portuguese agreement of the LACTICOOP group of milk co-operatives (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-BR-SMA | São Miguel do Araguaia, notice of 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-IN-PY | Puducherry minimum wages, automobile workshops (as read for `veh`) | sources/ledger/study-vehicles.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| AG-UK-NCS | National Careers Service, Agricultural engineering technician | https://nationalcareers.service.gov.uk/job-profiles/agricultural-engineering-technician |
| AG-US-ONET | O*NET OnLine, Farm Equipment Mechanics and Service Technicians 49-3041.00 | https://www.onetonline.org/link/details/49-3041.00 |
| AG-UK-HSE | Health and Safety Executive, agriculture, contact with machinery | https://www.hse.gov.uk/agriculture/experience/machinery.htm |
| AG-UK-HSEB | Health and Safety Executive, agriculture, maintenance of brakes | https://www.hse.gov.uk/agriculture/experience/maintenance-brakes.htm |
| AG-IN-DGT | DGT, India, Mechanic Agricultural Machinery, curriculum | https://dgt.gov.in/sites/default/files/2026-09/Mech_Agricultural_Machinery_CTS3.0_NSQF-4.pdf |
| AG-IN-DGTT | DGT, India, Mechanic Tractor, curriculum | https://dgt.gov.in/sites/default/files/2026-09/Mechanic_Tractor_CTS3.0_NSQF-3.5.pdf |
| AG-BR-FIC | Ministério da Educação, Guia Pronatec de Cursos FIC, 3rd edition, copy of the Instituto Federal Fluminense | https://portal2015.iff.edu.br/reitoria/arquivo/arquivos-2016/guia-pronatec-de-cursos-fic-3a-edicao-portaria-mec-899-2013.pdf |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| agmac:fr-pcs | France, INSEE's list of trades for unit 634C (skilled mechanics who maintain and repair motor vehicles) names: Mécanicien réparateur machines agricoles | 634C | unit | INSEE-PCS634C | 2026-12-23 |
| agmac:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 634C skilled mechanics who maintain and repair motor vehicles, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| agmac:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (agmac:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| agmac:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (agmac:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| agmac:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (agmac:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| agmac:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (agmac:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| agmac:us-oes | United States, wages of farm equipment mechanics and service technicians (SOC 49-3041), May 2025: P10 37,470, P25 46,450, median 56,550, P75 65,580, P90 78,740 | 56550 | USD a year | ONET-W | 2026-12-22 |
| agmac:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (agmac:us-oes) | 37470 | USD a year | ONET-W | 2026-12-22 |
| agmac:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (agmac:us-oes) | 46450 | USD a year | ONET-W | 2026-12-22 |
| agmac:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (agmac:us-oes) | 51500 | USD a year | ONET-W | 2026-12-22 |
| agmac:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (agmac:us-oes) | 56550 | USD a year | ONET-W | 2026-12-22 |
| agmac:br-est-5 | Estimate, Brazil, 5 years: the basic pay of the town (veh:br-sma) times one grade of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.03 | 4326.00 | BRL a month | VH-BR-SMA | 2026-12-22 |
| agmac:br-est-10 | Estimate, Brazil, 10 years: the basic pay of the town (veh:br-sma) times two grades of 3 % (indpay:br-imb-step, a public body): 4,200 x 1.0609 | 4455.78 | BRL a month | VH-BR-SMA | 2026-12-22 |
| agmac:in-est-5 | Estimate, India, 5 years: the legal minimum of the post in Puducherry (veh:in-py) with 2 yearly increments of 3 % (indpay:in-psu, public companies): 15,144 x 1.0609 | 16066 | INR a month | VH-IN-PY | 2026-12-22 |
| agmac:in-est-10 | Estimate, India, 10 years: the legal minimum of the post in Puducherry (veh:in-py) with 7 yearly increments of 3 % (indpay:in-psu, public companies): 15,144 x 1.2299 | 18626 | INR a month | VH-IN-PY | 2026-12-22 |
| agmac:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-cil, veh:id-cil) times the seniority factor 1.0315 (indpay:id-sen) | 2861000--2861000 | IDR a month | VH-ID-JT | 2026-12-22 |
| agmac:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-cil, veh:id-cil) times the seniority factor 1.064 (indpay:id-sen) | 2951000--2951000 | IDR a month | VH-ID-JT | 2026-12-22 |
| agmac:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-cil, veh:id-cil) times the seniority factor 1.1677 (indpay:id-sen) | 3238000--3238000 | IDR a month | VH-ID-JT | 2026-12-22 |
| agmac:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 38,000 is the figure of the careers service for experienced workers (agmac:uk-hours) | 24780 | GBP a year | AG-UK-NCS | 2026-12-22 |
| agmac:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (38,000 - 24,780), rounded; 38,000 is the figure of the careers service for experienced workers (agmac:uk-hours) | 28080 | GBP a year | AG-UK-NCS | 2026-12-22 |
| agmac:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (38,000 - 24,780), rounded; 38,000 is the figure of the careers service for experienced workers (agmac:uk-hours) | 31390 | GBP a year | AG-UK-NCS | 2026-12-22 |
| agmac:nl-place | Netherlands, metal and engineering agreement: a farm machinery technician placed in group E, assumed by this book | E | group | IP-NL-MT | 2026-12-22 |
| agmac:uk-hours | United Kingdom, agricultural engineering technician: 40 to 42 hours a week, variable; evenings, weekends and bank holidays on shifts; longer hours in peak farming times; 24,000 for starters, 38,000 for experienced workers | 40--42 | hours a week | AG-UK-NCS | 2026-12-22 |
| agmac:uk-route | United Kingdom, same page: apprenticeship as land-based engineer (level 2, some GCSEs) or land-based service engineering technician (level 3, 5 GCSEs including English and mathematics), around 2 years, with a maker, a repair firm or a farming college; college courses; foundation degree with 1 or 2 A levels; a full driving licence is required | 2 | years | AG-UK-NCS | 2026-12-22 |
| agmac:uk-tasks | United Kingdom, same page: scheduled maintenance and repairs on site or in a workshop; call-outs to breakdowns; diagnostic tools; installs and shows new and used machines to customers; records; guides trainees; helps engineers to develop new products | 7 | tasks | AG-UK-NCS | 2026-12-22 |
| agmac:uk-field | United Kingdom, same page: also machines for forestry, landscaping, leisure grounds and horticulture; work in an office, a workshop or on a farm, physically demanding, outdoors in all weathers | 4 | fields | AG-UK-NCS | 2026-12-22 |
| agmac:uk-next | United Kingdom, same page: senior technician, workshop manager, agricultural engineer after more study, sales, business management, inspection, self-employed contractor, trainer | 8 | moves | AG-UK-NCS | 2026-12-22 |
| agmac:us-ctx | United States, farm equipment mechanics: protective equipment daily 92 %; hands busy almost all the time 79 %; contaminants daily 70 %; noise daily 57 %; indoors without climate control daily 49 %; dangerous equipment daily 47 %; bending almost all the time 43 %; cramped positions daily 41 %; open vehicle or machine daily 39 %; time pressure daily 28 %; outdoors daily 23 % | 92 / 79 / 70 / 57 / 49 / 47 / 43 / 41 / 39 / 28 / 23 | % of answers | AG-US-ONET | 2026-12-22 |
| agmac:us-cont | United States, same group: constant contact with other people 63 %; exactness extremely important 59 %; decides something every day 67 % | 63 / 59 / 67 | % of answers | AG-US-ONET | 2026-12-22 |
| agmac:us-tasks | United States, same group: overhaul tractors, harvesters and irrigation systems; listen to machines, read reports and talk with customers; replace parts with machine tools and welding equipment; test wiring; drive a truck with tools to large machines; make new metal parts; straighten sheet metal; write bills from the time and parts used | 8 | tasks | AG-US-ONET | 2026-12-22 |
| agmac:us-emp | United States: 41,900 employees in 2025, expected to grow by 7 % or more by 2035; 3,700 openings a year | 41900 / 7 / 3700 | employees / % / openings | AG-US-ONET | 2026-12-22 |
| agmac:uk-hse | United Kingdom, farming, over one year: six people were killed after contact with unguarded machinery, or when they tried to clear a blockage or work on a machine that was still running; the cases listed include arms lost or broken in drive shafts, conveyors and harvesters | 6 | deaths | AG-UK-HSE | 2026-12-22 |
| agmac:uk-hsec | United Kingdom, same page, cases: a worker of 19 injured while clearing a blockage in a harvester that stood still; a contractor who lost an arm when his clothes were caught on an unguarded drive shaft; two farm workers killed by a rope winding machine on a tractor, with a lack of training and of risk assessment | 3 | cases | AG-UK-HSE | 2026-12-22 |
| agmac:uk-hseb | United Kingdom, a fatal accident with a telescopic handler: the brakes had just been serviced, but one brake pipe had been left unconnected; the owners were fined | 1 | case | AG-UK-HSEB | 2026-12-22 |
| agmac:in-iti | India, trade Mechanic Agricultural Machinery: 2 years; tenth class with science and mathematics; from 14 years; 24 to a class | 2 / 24 | years / trainees | AG-IN-DGT | 2026-12-22 |
| agmac:in-cont | India, same curriculum: first year sheet metal, electricity, welding, hydraulics, tractor engine, clutch, gearbox, steering, power take-off, wheels, brakes, power tillers; second year ploughs, harrows, laser levellers, seed drills, planters, pumps, irrigation valves, sprayers, reapers, threshers, combine harvesters, mowers | 2 | years | AG-IN-DGT | 2026-12-22 |
| agmac:in-trac | India, trade Mechanic Tractor: 1 year, 1,200 hours and 150 hours at work; 20 to a class | 1 / 1200 / 150 / 20 | years / hours / hours at work / trainees | AG-IN-DGTT | 2026-12-22 |
| agmac:br-fic | Brazil, federal short-course guide: Mecânico de Máquinas Agrícolas, length of the course; upkeep and repair of mechanical, hydraulic, pneumatic and cooling systems of farm machines; second stage of primary school, not necessarily completed | 160 | hours | AG-BR-FIC | 2026-12-22 |
| agmac:es-elec | Spain, title for machinery, outlook written into the decree: electronic and computer parts will govern the systems of the machines and in many cases replace mechanical ones | 1 | statement | VH-ES-MQ | 2026-12-22 |
