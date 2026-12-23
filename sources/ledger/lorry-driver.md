# Ledger --- Lorry driver (prefix `lorry`), Book 2, written 2026-12-22

Pay: legal minimum, then INSEE unit 641A (France); road haulage agreement 2026, scale D (Netherlands); road haulage agreement of the province of Guadalajara, tables 2026 (Spain); road haulage agreement 2026 with the pay for drivers away from the firm (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for skilled work, central sphere (India); sector minimum of the city of Cilegon for road haulage (Indonesia); Saudi class B; 53-3032 (United States); ASHE 8211 (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-3032, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-3032.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| RT-ID-BAN | Governor of Banten, sectoral minimum wages 2026 (as read for `roadt`) | sources/ledger/study-road-transport.md |
| MW-IN-SGC2 | Central sphere minimum wages from 1 October 2026 (as read for `minw`) | sources/ledger/study-minimum-wage.md |
| LD-UK-NCS | National Careers Service, Large goods vehicle driver | https://nationalcareers.service.gov.uk/job-profiles/large-goods-vehicle-driver |
| LD-FR-TP | France compétences, professional title RNCP39796 for drivers of goods vehicles, and the title for all vehicles RNCP39795 | https://www.francecompetences.fr/recherche/rncp/39795/ |
| LD-FR-BP | France compétences, bac pro RNCP40706 Conducteur routier de marchandises | https://www.francecompetences.fr/recherche/rncp/40706/ |
| LD-NL-STL | STL (sector institute), reference functions of drivers | https://stl.files.prepr.io/2lyrq9lj0541/chauffeursfuncties.pdf |
| LD-ES-GUA | Boletín Oficial de la Provincia de Guadalajara, 5 February 2026, road haulage agreement, tables 2026 | https://boletin.dguadalajara.es/boletin/pdf/pdf2026_298.pdf |
| LD-PT-ANT | Boletim do Trabalho e Emprego no. 9 of 8 March 2026, road haulage agreement (ANTRAM) | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte9_2026.pdf |
| LD-US-ONET | O*NET OnLine, Heavy and Tractor-Trailer Truck Drivers 53-3032.00 | https://www.onetonline.org/link/details/53-3032.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| lorry:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 641A lorry drivers on long hauls, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 30 000 à 34 999 euros; 27-30 30 000 à 34 999 euros; 31-34 30 000 à 34 999 euros; all ages 30 000 à 34 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| lorry:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (lorry:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| lorry:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (lorry:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| lorry:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (lorry:fr-bts), work taken to start at about 20, age group ages 23--26 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| lorry:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (lorry:fr-bts), work taken to start at about 20, age group ages 27--30 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| lorry:us-oes | United States, wages of heavy and tractor-trailer truck drivers (SOC 53-3032), May 2025: P10 40,140, P25 47,960, median 58,640, P75 69,120, P90 79,380 | 58640 | USD a year | ONET-W | 2026-12-23 |
| lorry:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (lorry:us-oes) | 40140 | USD a year | ONET-W | 2026-12-23 |
| lorry:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (lorry:us-oes) | 47960 | USD a year | ONET-W | 2026-12-23 |
| lorry:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (lorry:us-oes) | 53300 | USD a year | ONET-W | 2026-12-23 |
| lorry:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (lorry:us-oes) | 58640 | USD a year | ONET-W | 2026-12-23 |
| lorry:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8211 large goods vehicle drivers, full-time employee jobs (184.0 thousand): gross annual pay, P10 28,187, P25 33,661, median 39,851, P75 46,579 | 39851 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| lorry:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (lorry:uk-ashe) | 28190 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| lorry:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (lorry:uk-ashe) | 33660 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| lorry:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (lorry:uk-ashe) | 36760 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| lorry:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (lorry:uk-ashe) | 39850 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| lorry:in-est-5 | Estimate, India, 5 years: the legal minimum of skilled work in area A (minw:in-constr), 1024 x 26 days, with 2 yearly increments of 3 % (indpay:in-psu, public companies): 26,624 x 1.0609 | 28245 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| lorry:in-est-10 | Estimate, India, 10 years: the legal minimum of skilled work in area A (minw:in-constr), 1024 x 26 days, with 7 yearly increments of 3 % (indpay:in-psu, public companies): 26,624 x 1.2299 | 32745 | INR a month | MW-IN-SGC2 | 2026-12-22 |
| lorry:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (roadt:id-cil1, roadt:id-cil1) times the seniority factor 1.0315 (indpay:id-sen) | 5783000--5783000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| lorry:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (roadt:id-cil1, roadt:id-cil1) times the seniority factor 1.064 (indpay:id-sen) | 5965000--5965000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| lorry:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (roadt:id-cil1, roadt:id-cil1) times the seniority factor 1.1677 (indpay:id-sen) | 6547000--6547000 | IDR a month | RT-ID-BAN | 2026-12-22 |
| lorry:es-gua | Spain, province of Guadalajara, road haulage, table of 2026, a year: driver-mechanic 20,740.45; driver 20,499.33; packer of removals and forklift hand 20,291.06; ordinary hand 20,128.19; head of traffic 21,149.16 to 22,037.01 | 20128.19--22037.01 | EUR a year | LD-ES-GUA | 2026-12-22 |
| lorry:pt-61 | Portugal, road haulage agreement: drivers of vehicles above 7.5 tonnes who work away from the firm get 48 % of base pay, seniority and supplement on top, instead of ordinary overtime; supplement of 20.28 a month for 7.5 to 44 tonnes at home, 30.42 with nights in Spain, 50.70 beyond the peninsula | 48 / 20.28 / 30.42 / 50.70 | % / EUR a month | LD-PT-ANT | 2026-12-22 |
| lorry:pt-year | Portugal, derived from the agreement (roadt:pt-tab, roadt:pt-diu, lorry:pt-61), national driver, a year: 14 x 1,014.02 + 13 x (20.28 + 48 % of 1,034.30) = 20,914; each seniority payment of 24.63 adds 14 x 24.63 + 13 x 48 % of 24.63 = 498.5: 21,412 with one, 22,409 with three; 13 months for the supplements are assumed; meals, night work and rest days worked come on top | 20914--22409 | EUR a year | LD-PT-ANT | 2026-12-22 |
| lorry:pt-ex | Portugal, same agreement, printed example of a national driver with five seniority payments, a month with night work, loading and two rest days worked: 2,040.26; international driver 2,311.22 | 2040.26 / 2311.22 | EUR a month | LD-PT-ANT | 2026-12-22 |
| lorry:uk-ncs | United Kingdom, large goods vehicle driver: 38 to 52 hours a week, with evenings and weekends; 27,000 for starters, 47,000 for experienced drivers | 38--52 / 27000 / 47000 | hours a week / GBP a year | LD-UK-NCS | 2026-12-22 |
| lorry:uk-route | United Kingdom, same page: apprenticeship of around 1 year for licence C+E; or a course and the 4 parts of the CPC test; or a Skills Bootcamp of up to 16 weeks, with a car licence at entry and an interview with an employer at the end | 1 / 4 / 16 | year / parts / weeks | LD-UK-NCS | 2026-12-22 |
| lorry:uk-tasks | United Kingdom, same page: plan deliveries and routes; check the vehicle and report problems; help to load and unload; keep records of deliveries and driving hours; watch traffic reports and change the route | 5 | tasks | LD-UK-NCS | 2026-12-22 |
| lorry:uk-next | United Kingdom, same page: dangerous loads with the ADR certificate; special loads such as food; instructor or heavy vehicle technician; road transport manager; self-employed or a haulage firm of one's own | 5 | moves | LD-UK-NCS | 2026-12-22 |
| lorry:fr-tp | France, professional title for drivers of all goods vehicles, level 3: vehicles above 3.5 tonnes, at home and abroad, all kinds of routes, in all weathers, by day and by night; checks vehicle and papers, coupling, loading, lashing and unloading, and counts the goods; drives economically | 3.5 | tonnes | LD-FR-TP | 2026-12-22 |
| lorry:fr-bp | France, bac pro Conducteur routier de marchandises: long distances at home and abroad, weekends, holidays and nights, several days away; a foreign language, usually English; the licences B, C and CE are prepared and passed within the course | 3 | licences | LD-FR-BP | 2026-12-22 |
| lorry:nl-beer | Netherlands, reference function, drinks on pallets: fixed runs between factories, wholesalers and distribution centres, an articulated lorry with about 28 tonnes, a few runs a day, about 75,000 km a year; sometimes long waits; stacks returned bags by hand, some dozens of times a day, up to about 15 kg; scale C | 28 / 75000 / 15 | tonnes / km a year / kg | LD-NL-STL | 2026-12-22 |
| lorry:nl-meat | Netherlands, reference function, refrigerated meat at home and abroad: about 125,000 km a year; measures the temperature when in doubt, checks the cooling, drives bends with care because hanging meat has a high centre of gravity; pushes with up to 35 kg for short times; cleans the hold after every trip; scale E | 125000 / 35 | km a year / kg | LD-NL-STL | 2026-12-22 |
| lorry:nl-lang | Netherlands, same function: deals with inspectors, slaughterhouse staff and, outside the European Union, customs; has to manage with foreign languages; often some time pressure | 3 | contacts | LD-NL-STL | 2026-12-22 |
| lorry:us-tasks | United States, heavy truck drivers: check papers and load; inspect mechanical, safety and emergency equipment; couple and uncouple trailers, crank the landing gear; get signatures; keep logs; go to weigh stations; do small repairs on the road; secure the load with ropes, chains and covers | 8 | tasks | LD-US-ONET | 2026-12-22 |
| lorry:us-ctx | United States, heavy truck drivers: closed vehicle daily 96 %; more than 40 hours a week 80 %; outdoors in all weather daily 76 %; protective equipment daily 67 %; irregular schedules 61 %; time pressure daily 60 %; sitting almost all the time 56 %; an error would be extremely serious 56 %; noise daily 49 %; very hot or cold daily 46 %; whole-body vibration daily 36 % | 96 / 80 / 76 / 67 / 61 / 60 / 56 / 56 / 49 / 46 / 36 | % of answers | LD-US-ONET | 2026-12-22 |
