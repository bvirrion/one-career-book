# Ledger --- Bus and coach driver (prefix `buscd`), Book 2, written 2026-12-22

Pay: agreement of passenger road transport, amendment 120, coefficient 140V (France); agreement for private coaches 2026 (Netherlands); company agreement of Transportes Bacoma, 2025 (Spain); company agreement of STCP Porto with the allowance for driving alone (Portugal); municipal notice of Erechim, 2026 (Brazil); scale of the state bus company of Telangana (India); minimum wage of Jakarta (Indonesia); Saudi class B; 53-3052 (United States); ASHE 8212 (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS641B | INSEE, PCS 2003, unit 641b, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/641b |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-3052, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-3052.00 |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |
| VH-IN-TGS | Telangana recruitment board, notice for the state road transport corporation, 2025 (as read for `veh`) | sources/ledger/study-vehicles.md |
| BC-FR-TAB | FNTV, passenger road transport agreement, amendment no. 120 of 27 November 2025, guaranteed pay from 1 January 2026 | https://fntv.fr/uploads/media/695cd23682634_avenant-n-120-ccna-1-du-27-11-2025-nao-trv-annexe-signe.pdf |
| BC-FR-TP | France compétences, professional title RNCP37878 Conducteur de transport en commun sur route | https://www.francecompetences.fr/recherche/rncp/37878/ |
| BC-NL-CAO | FNV, cao Besloten Busvervoer 2025--2026 | https://www.fnv.nl/getmedia/3b41e1ff-3b9c-4847-baaf-14edb76b2954/504-besloten-busvervoer-cao-1-1-2025-tm-31-12-2026-v18072025.pdf?ext=.pdf |
| BC-ES-BAC | BOE-A-2025-22222, company agreement of Transportes Bacoma, SA | https://boe.es/boe/dias/2025/11/03/pdfs/BOE-A-2025-22222.pdf |
| BC-PT-STCP | Boletim do Trabalho e Emprego no. 6 of 15 February 2026, agreements of STCP, Porto | https://bte.dgcp.mtsss.gov.pt/completos/2026/bte6_2026.pdf |
| BC-PT-CAM | gov.pt, Motorista de veículo pesado de passageiros, certification | https://www.gov.pt/servicos/motorista-de-veiculo-pesado-de-passageiros-certificacao |
| BC-BR-ERE | Town of Erechim (Brazil), selection notice 2026, bus driver | https://www.pmerechim.rs.gov.br/uploads/concursos/7ba7ac76ca595347f9155b7ebafe21d4abe2cd63.pdf |
| BC-UK-NCS | National Careers Service, Bus or coach driver | https://nationalcareers.service.gov.uk/job-profiles/bus-or-coach-driver |
| BC-UK-DFT | Department for Transport, Annual bus statistics, year ending March 2025 (revised) | https://www.gov.uk/government/statistics/annual-bus-statistics-year-ending-march-2025/annual-bus-statistics-year-ending-march-2025 |
| BC-US-ONET | O*NET OnLine, Bus Drivers, Transit and Intercity 53-3052.00 | https://www.onetonline.org/link/details/53-3052.00 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| buscd:fr-pcs | France, INSEE's list of trades for unit 641B (drivers of road vehicles in public transport) names: Conducteur de bus; Conducteur de car | 641B | unit | INSEE-PCS641B | 2026-12-23 |
| buscd:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 641B drivers of road vehicles in public transport, full-time jobs held all year, median band of gross annual pay by age: 19-22 30 000 à 34 999 euros; 23-26 35 000 à 39 999 euros; 27-30 30 000 à 34 999 euros; 31-34 35 000 à 39 999 euros; all ages 35 000 à 39 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| buscd:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (buscd:fr-bts), work taken to start at about 20, age group ages 19--22 | 30000--34999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| buscd:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (buscd:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| buscd:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (buscd:fr-bts), work taken to start at about 20, age group ages 23--26 | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| buscd:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (buscd:fr-bts), work taken to start at about 20, age group ages 31--34; the band of ages 27--30 dips below the younger one, so the next older one is taken | 35000--39999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| buscd:us-oes | United States, wages of transit and intercity bus drivers (SOC 53-3052), May 2025: P10 40,030, P25 47,530, median 59,050, P75 70,700, P90 84,700 | 59050 | USD a year | ONET-W | 2026-12-22 |
| buscd:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (buscd:us-oes) | 40030 | USD a year | ONET-W | 2026-12-22 |
| buscd:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (buscd:us-oes) | 47530 | USD a year | ONET-W | 2026-12-22 |
| buscd:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (buscd:us-oes) | 53290 | USD a year | ONET-W | 2026-12-22 |
| buscd:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (buscd:us-oes) | 59050 | USD a year | ONET-W | 2026-12-22 |
| buscd:uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 8212 bus and coach drivers, full-time employee jobs (65.0 thousand): gross annual pay, P10 26,334, P25 30,839, median 36,347, P75 43,968 | 36347 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| buscd:uk-est-0 | Estimate, United Kingdom, 0 years: the 10th percentile of the full-time pay of the occupation (buscd:uk-ashe) | 26330 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| buscd:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the 25th percentile of the full-time pay of the occupation (buscd:uk-ashe) | 30840 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| buscd:uk-est-5 | Estimate, United Kingdom, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (buscd:uk-ashe) | 33590 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| buscd:uk-est-10 | Estimate, United Kingdom, 10 years: the median of the full-time pay of the occupation (buscd:uk-ashe) | 36350 | GBP a year | ONS-ASHE-T14 | 2026-12-22 |
| buscd:in-est-2-3 | Estimate, bus driver of the state road transport corporation, 2--3 years: the first step (veh:in-tgs) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 20,960 x 1.03^2.5 | 22570 | INR a month | VH-IN-TGS | 2026-12-22 |
| buscd:in-est-5 | Estimate, bus driver of the state road transport corporation, 5 years: the first step (veh:in-tgs) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 20,960 x 1.03^5 | 24300 | INR a month | VH-IN-TGS | 2026-12-22 |
| buscd:in-est-10 | Estimate, bus driver of the state road transport corporation, 10 years: the first step (veh:in-tgs) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 20,960 x 1.03^10 | 28170 | INR a month | VH-IN-TGS | 2026-12-22 |
| buscd:fr-tab | France, passenger road transport, guaranteed monthly pay from 1 January 2026 for coefficient 140V: on hiring 2,004.41; after 1 year 2,044.50; after 5 years 2,124.67; after 10 years 2,164.76; 48.85 euros more for a Sunday or a public holiday | 2004.41--2164.76 | EUR a month | BC-FR-TAB | 2026-12-22 |
| buscd:fr-tp | France, professional title driver of public transport on the road, level 3: city and country lines, school runs, shuttles for firms, stations and airports, services for people with reduced mobility, international lines, short excursions | 3 | level | BC-FR-TP | 2026-12-22 |
| buscd:fr-work | France, same title: checks the vehicle and its papers; welcomes passengers and informs about times, lines, fares and connections; sells tickets, keeps the cash and checks tickets; on excursions helps with the luggage | 5 | tasks | BC-FR-TP | 2026-12-22 |
| buscd:fr-calm | France, same title: behaves in a way that prevents vandalism and attacks; calms a conflict and alerts the services; in an accident protects, alerts and helps people | 3 | duties | BC-FR-TP | 2026-12-22 |
| buscd:fr-saeiv | France, same title: reports by voice, in writing or through the on-board system for operation and passenger information; the transport authority may check the quality of the service | 1 | system | BC-FR-TP | 2026-12-22 |
| buscd:fr-lang | France, same title: a foreign language where the place or the firm asks for it | 1 | language | BC-FR-TP | 2026-12-22 |
| buscd:nl-tab | Netherlands, private coach transport, monthly pay from 1 January 2026, steps 0, 1, 2, 3, 5, 10, 12: 3,014.72; 3,119.66; 3,222.85; 3,247.15; 3,295.32; 3,523.93; 3,630.42 | 3014.72--3630.42 | EUR a month | BC-NL-CAO | 2026-12-22 |
| buscd:nl-split | Netherlands, same agreement: no more than 2 split duties a week may be imposed on the groups it names; an allowance of 15.92 euros from January 2026 for a break in a long duty | 2 / 15.92 | duties a week / EUR | BC-NL-CAO | 2026-12-22 |
| buscd:es-tab | Spain, Transportes Bacoma, yearly pay of 2025: driver of the first class, newly hired, 19,086.85; driver and ticket seller 22,230.05; driver on short routes 20,590.60 | 19086.85--22230.05 | EUR a year | BC-ES-BAC | 2026-12-22 |
| buscd:es-nine | Spain, same agreement: learning the lines from Seville and Málaga to Catalonia, with their branches and stops, takes a new driver about nine months of training and practice beside experienced drivers | 9 | months | BC-ES-BAC | 2026-12-22 |
| buscd:pt-tab | Portugal, STCP Porto, monthly base pay, first step of the groups for drivers: G 861.19; I 934.52; J 979.45; K 1,052.78 to 1,095.93; seniority over 2 years 17.25, over 4 years 34.50, over 9 years 77.63 | 861.19--1095.93 | EUR a month | BC-PT-STCP | 2026-12-22 |
| buscd:pt-solo | Portugal, same agreement: 26 % more on base pay and seniority for drivers who work without a conductor; (861.19) x 1.26 = 1,085.10; (934.52 + 17.25) x 1.26 = 1,199.23; (979.45 + 34.50) x 1.26 = 1,277.58; (1,052.78 + 77.63) x 1.26 = 1,424.32 | 26 | % | BC-PT-STCP | 2026-12-22 |
| buscd:pt-work | Portugal, same agreement: the driver follows the route and, where possible, the times, sells single tickets, informs the public and checks tickets, but does not answer for a passenger found without one | 4 | tasks | BC-PT-STCP | 2026-12-22 |
| buscd:pt-cam | Portugal: drivers of heavy passenger vehicles need the certificate of aptitude (CAM) and, if they live there, code 95 on the licence | 95 | code | BC-PT-CAM | 2026-12-22 |
| buscd:br-ere | Brazil, Erechim, bus driver, 40 hours a week | 3330.37 | BRL a month | BC-BR-ERE | 2026-12-22 |
| buscd:br-erew | Brazil, same notice: takes pupils, staff, visitors and tourists; checks oil, water, fuel, brakes and tyres every day; changes tyres and does small emergency repairs; writes down distances, times and fuel; keeps the inside clean | 5 | tasks | BC-BR-ERE | 2026-12-22 |
| buscd:br-erea | Brazil, same notice: from 18 years, some primary school; licence of category D and a course for passenger transport; experience gives points | 18 | years | BC-BR-ERE | 2026-12-22 |
| buscd:uk-ncs | United Kingdom, bus or coach driver: 40 to 48 hours a week, with evenings and weekends; 25,000 for starters, 37,000 for experienced drivers; some coach jobs pay by the day, from 120 pounds | 40--48 / 120 | hours a week / GBP a day | BC-UK-NCS | 2026-12-22 |
| buscd:uk-route | United Kingdom, same page: apprenticeship of around 12 months, or hired and trained on the job; firms expect at least 6 months of driving a car; training for the passenger licence takes 1 to 6 weeks | 12 / 6 / 1--6 | months / months / weeks | BC-UK-NCS | 2026-12-22 |
| buscd:uk-renew | United Kingdom, same page: 35 hours of further training every 5 years; drivers of 45 and over renew the bus licence every 5 years | 35 / 45 | hours / years | BC-UK-NCS | 2026-12-22 |
| buscd:uk-coach | United Kingdom, same page: coach drivers greet passengers, check travel documents, make announcements, keep the coach clean, record driving hours, report incidents and deal with border control | 7 | tasks | BC-UK-NCS | 2026-12-22 |
| buscd:uk-next | United Kingdom, same page: scheduler, inspector, depot manager, instructor or examiner; a firm of one's own needs the certificate of a transport manager | 5 | moves | BC-UK-NCS | 2026-12-22 |
| buscd:uk-staff | United Kingdom, England, March 2025: local bus operators had 92,457 full-time equivalent staff, with maintenance and offices; 97 % asked their drivers for disability awareness training | 92457 / 97 | staff / % | BC-UK-DFT | 2026-12-22 |
| buscd:uk-med | United Kingdom, same statistics, year to March 2025: bus and coach drivers worked a median of 40 hours a week and earned 639 pounds a week; 3.7 billion journeys on local buses in England | 40 / 639 / 3.7 | hours / GBP a week / billion | BC-UK-DFT | 2026-12-22 |
| buscd:us-tasks | United States, bus drivers: inspect the vehicle and check gas, oil and water before leaving; help older or disabled passengers on and off; collect fares; handle emergencies; ask passengers to be seated; regulate heating, light and ventilation; keep the log; load baggage | 8 | tasks | BC-US-ONET | 2026-12-22 |
| buscd:us-ctx | United States, bus drivers: sitting almost all the time 87 %; constant contact with others 74 %; time pressure daily 64 %; an error would be extremely serious 61 %; same movements almost all the time 53 %; noise daily 52 %; contaminants daily 44 %; outdoors daily 41 %; angry or rude people daily 29 % | 87 / 74 / 64 / 61 / 53 / 52 / 44 / 41 / 29 | % of answers | BC-US-ONET | 2026-12-22 |
| buscd:us-emp | United States, employed transit and intercity bus drivers in 2025 | 166400 | employees | BC-US-ONET | 2026-12-22 |
