# Ledger --- Forklift operator (prefix `forkl`), Book 2, written 2026-12-22

Pay: INSEE unit 652A (France); road haulage agreement 2026, scale C (Netherlands); road haulage agreement of the province of Guadalajara, tables 2026 (Spain); road haulage agreement 2026 (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for semi-skilled work, central sphere (India); minimum wage of the city of Tangerang (Indonesia); Saudi class B; 53-7051 (United States); ASHE 8222 (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-7051, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-7051.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| AV-ID-UMK | Governor of Banten, minimum wages 2026 (as read for `avion`) | sources/ledger/avionics-technician.md |
| RT-ID-BAN | Governor of Banten, sectoral minimum wages 2026 (as read for `roadt`) | sources/ledger/study-road-transport.md |
| FL-UK-NCS | National Careers Service, Forklift driver | https://nationalcareers.service.gov.uk/job-profiles/forklift-driver |
| FL-UK-HSE | Health and Safety Executive, Workplace transport, training and competence | https://www.hse.gov.uk/workplacetransport/factsheets/training.htm |
| FL-FR-TP | France compétences, professional title RNCP40499 Cariste d'entrepôt | https://www.francecompetences.fr/recherche/rncp/40499/ |
| FL-NL-STL | STL (sector institute), reference functions of physical distribution | https://stl.files.prepr.io/3f3f6lkgo5d3/physical-distribution.pdf |
| FL-BR-NR11 | Ministry of Labour, NR-11, transport, movement, storage and handling of materials | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-11.pdf |
| FL-US-178 | 29 CFR 1910.178, powered industrial trucks, Cornell Legal Information Institute | https://www.law.cornell.edu/cfr/text/29/1910.178 |
| FL-UK-SEP | Health and Safety Executive, Workplace transport, separating pedestrians and vehicles | https://www.hse.gov.uk/workplacetransport/separating.htm |
| FL-UK-FAT | Health and Safety Executive, Work-related fatal injuries in Great Britain, 2026 | https://www.hse.gov.uk/statistics/assets/docs/fatalinjuries.pdf |
| FL-US-ONET | O*NET OnLine, Industrial Truck and Tractor Operators 53-7051.00 | https://www.onetonline.org/link/details/53-7051.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| forkl:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 652A skilled handling workers and forklift operators, full-time jobs held all year, median band of gross annual pay by age: 19-22 26 000 à 27 999 euros; 23-26 28 000 à 29 999 euros; 27-30 28 000 à 29 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forkl:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (forkl:fr-bts), work taken to start at about 20, age group ages 19--22 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forkl:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (forkl:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forkl:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (forkl:fr-bts), work taken to start at about 20, age group ages 23--26 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forkl:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (forkl:fr-bts), work taken to start at about 20, age group ages 27--30 | 28000--29999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| forkl:us-oes | United States, wages of industrial truck and tractor operators (SOC 53-7051), May 2025: P10 36,840, P25 40,030, median 46,420, P75 54,770, P90 62,520 | 46420 | USD a year | ONET-W | 2026-12-22 |
| forkl:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (forkl:us-oes) | 36840 | USD a year | ONET-W | 2026-12-22 |
| forkl:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (forkl:us-oes) | 40030 | USD a year | ONET-W | 2026-12-22 |
| forkl:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (forkl:us-oes) | 43220 | USD a year | ONET-W | 2026-12-22 |
| forkl:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (forkl:us-oes) | 46420 | USD a year | ONET-W | 2026-12-22 |
| forkl:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8222 fork-lift truck drivers, full-time employee jobs (18.0 thousand): gross annual pay, P10 23,923, P25 26,540, median 31,269, P75 38,907 | 31269 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forkl:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (forkl:uk-ashe) would fall below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forkl:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (forkl:uk-ashe) | 26540 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forkl:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (forkl:uk-ashe) | 28900 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forkl:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (forkl:uk-ashe) | 31270 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| forkl:in-est-5 | Estimate, India, 5 years: the legal minimum of semi-skilled work in area A (minw:in-constr), 933 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 24,258 x 1.0609 | 25735 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| forkl:in-est-10 | Estimate, India, 10 years: the legal minimum of semi-skilled work in area A (minw:in-constr), 933 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 24,258 x 1.2299 | 29835 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| forkl:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (roadt:id-cil2, roadt:id-cil2) times the seniority factor 1.0315 (indpay:id-sen) | 5742000--5742000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| forkl:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (roadt:id-cil2, roadt:id-cil2) times the seniority factor 1.064 (indpay:id-sen) | 5923000--5923000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| forkl:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (roadt:id-cil2, roadt:id-cil2) times the seniority factor 1.1677 (indpay:id-sen) | 6500000--6500000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| forkl:uk-ncs | United Kingdom, forklift driver: 40 to 48 hours a week; 23,000 for starters, 32,000 for experienced drivers; works in warehouses, factories, ports, airports and on building sites | 40--48 / 23000 / 32000 | hours a week / GBP a year | FL-UK-NCS | 2026-12-22 |
| forkl:uk-route | United Kingdom, same page: level 2 apprenticeship as warehouse operative, where the firm may include the forklift; or a direct application, with training by the employer; there is no forklift licence as such, but a certificate of training; a card for work on building sites | 2 | level | FL-UK-NCS | 2026-12-22 |
| forkl:uk-tasks | United Kingdom, same page: safety checks at the start of a shift; loads and unloads lorries, ships or aircraft; radio contact with colleagues; moves and stacks goods; delivery notes and stock records | 5 | tasks | FL-UK-NCS | 2026-12-22 |
| forkl:uk-next | United Kingdom, same page: other lifting equipment such as telescopic handlers; shift supervisor, team leader, warehouse manager; plant operator in construction; lorry driver | 6 | moves | FL-UK-NCS | 2026-12-22 |
| forkl:uk-hse | United Kingdom, safety authority: drivers have to be trained; the employer checks what they say about experience, may test them on the site even with a certificate, repeats the training and keeps records | 4 | duties | FL-UK-HSE | 2026-12-22 |
| forkl:fr-tp | France, professional title of warehouse forklift operator, level 3: drives rider trucks of the categories 3 and 5; checks the truck; loads and unloads lorries; checks goods and pallets; fills in the papers; stores in racks; protects people on foot | 3 | level | FL-FR-TP | 2026-12-22 |
| forkl:fr-test | France, same title, examination: a truck of category 3 with racks at least 3.30 metres high, loading a vehicle from the side and from the ground; a truck of category 5 with racks at least 6 metres high; entries on a terminal | 3.30 / 6 | metres | FL-FR-TP | 2026-12-22 |
| forkl:fr-cond | France, same title: noise, dust or temperatures below zero, by the kind of goods; heavy loads; outdoor work; early, late or rotating shifts; protective equipment | 6 | conditions | FL-FR-TP | 2026-12-22 |
| forkl:nl-reach | Netherlands, reference function, driver of a reach truck: checks goods in and out for number, temperature, breakage and damage; scans and labels; moves pallets by the orders of the warehouse system and confirms them on the truck's computer; similar codes ask for great care; scale C | 4 | tasks | FL-NL-STL | 2026-12-22 |
| forkl:nl-hard | Netherlands, same function: draughts and the noise of trucks; stands, walks and bends some hours a shift; now and then builds pallets by hand, with up to about 15 kg | 15 | kg | FL-NL-STL | 2026-12-22 |
| forkl:nl-side | Netherlands, reference function, warehouse worker who also drives a reach truck: looks sideways again and again while driving; charges the battery; scale C | 1 | strain | FL-NL-STL | 2026-12-22 |
| forkl:nl-err | Netherlands, reach truck function: mistakes with goods, places or the truck cost time and customers; a good choice of places saves trips | 2 | effects | FL-NL-STL | 2026-12-22 |
| forkl:br-nr11 | Brazil, NR-11: the operator is trained by the firm for the vehicle; carries a card with name and photograph at work; the card is valid for one year and renewed after a complete health examination paid by the employer; the vehicle has a horn | 1 | year | FL-BR-NR11 | 2026-12-22 |
| forkl:us-178 | United States, federal rule: formal instruction, practical exercises and an evaluation at the workplace before a worker drives alone; trainees only under direct supervision; a new evaluation at least every three years, and refresher training after an accident, a near miss or unsafe driving | 3 | years | FL-US-178 | 2026-12-22 |
| forkl:us-rules | United States, same rule, driving: nobody stands or passes under the raised forks; slow down and sound the horn where the view is blocked; if the load blocks the view, drive with the load behind; on slopes go slowly, with the load on the upper side above 10 % | 10 | % slope | FL-US-178 | 2026-12-22 |
| forkl:us-park | United States, same rule: a truck counts as unattended when the driver is 25 feet, about 7.6 metres, away or cannot see it; then forks down, controls neutral, power off, brakes on, wheels blocked on a slope | 7.6 | metres | FL-US-178 | 2026-12-22 |
| forkl:us-plate | United States, same rule: bridge plates between hall and lorry are secured before anybody drives over them, slowly and never beyond their rated load; high lift trucks have a guard over the driver, against small falling objects and not against a full load | 2 | protections | FL-US-178 | 2026-12-22 |
| forkl:uk-sep | United Kingdom, safety authority: people on foot and vehicles are kept apart, with separate routes, doors, crossings and barriers | 4 | measures | FL-UK-SEP | 2026-12-22 |
| forkl:uk-fat | United Kingdom, average of five years: 22 workers a year killed by a moving vehicle, 17 % of all deaths at work; 30 % of the deaths in transport and storage, 48 % in waste and recycling | 22 / 17 / 30 / 48 | deaths a year / % / % / % | FL-UK-FAT | 2026-12-22 |
| forkl:us-tasks | United States, truck operators: move levers and controls to lift and stack; place the forks under, over or around the load and secure it; check the load; weigh and label; clean and grease the vehicle, charge batteries, change gas cylinders | 5 | tasks | FL-US-ONET | 2026-12-22 |
| forkl:us-ctx | United States, truck operators: protective equipment daily 100 %; open vehicle daily 85 %; time pressure daily 75 %; more than 40 hours a week 74 %; very hot or cold daily 68 %; exactness extremely important 68 %; an error would be extremely serious 63 %; contaminants daily 62 %; noise daily 53 %; minor cuts daily 47 % | 100 / 85 / 75 / 74 / 68 / 68 / 63 / 62 / 53 / 47 | % of answers | FL-US-ONET | 2026-12-22 |
| forkl:us-emp | United States, employed industrial truck and tractor operators in 2025 | 765200 | employees | FL-US-ONET | 2026-12-22 |
