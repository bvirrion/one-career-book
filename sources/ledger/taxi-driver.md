# Ledger --- Taxi and ride-hail driver (prefix `taxid`), Book 2, written 2026-12-22

Pay of employed drivers: legal minimum, then INSEE unit 642A (France); agreement for care transport and taxis 2026, steps by years of experience (Netherlands); national taxi agreement, 2025 (Spain); national minimum wage (Portugal); drivers of the public company IMBEL (Brazil); staff car drivers of a port authority (India); minimum wage of the city of Semarang (Indonesia); Saudi class B; 53-3054 (United States); legal minimum, then the careers service (United Kingdom).

## Sources

| key | source | URL |
|---|---|---|
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |
| INSEE-PCS642A | INSEE, PCS 2003, unit 642a, list of the trades it holds | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/642a |
| ONET-W | O*NET OnLine (US Department of Labor), local wages, 53-3054, Bureau of Labor Statistics wage data 2025 | https://www.onetonline.org/link/localwages/53-3054.00 |
| RT-IN-NMP | New Mangalore Port Authority, pay structure (as read for `roadt`) | sources/ledger/study-road-transport.md |
| VH-ID-JT | Central Java, minimum wages 2026 (as read for `veh`) | sources/ledger/study-vehicles.md |
| TX-UK-NCS | National Careers Service, Taxi driver | https://nationalcareers.service.gov.uk/job-profiles/taxi-driver |
| TX-UK-GOV | GOV.UK, Driver licences for taxis and private hire vehicles | https://www.gov.uk/taxi-driver-licence |
| TX-UK-TFL | Transport for London, Learn the Knowledge of London | https://tfl.gov.uk/info-for/taxis-and-private-hire/licensing/learn-the-knowledge-of-london |
| TX-UK-DFT | Department for Transport, Taxi and private hire vehicle statistics, England: 2024 (revised) | https://www.gov.uk/government/statistics/taxi-and-private-hire-vehicle-statistics-england-2024 |
| TX-FR-TAXI | Service Public Entreprendre, France, Devenir chauffeur de taxi (13 July 2026) | https://entreprendre.service-public.gouv.fr/vosdroits/F21907 |
| TX-FR-VTC | Service Public Entreprendre, France, Devenir chauffeur de VTC (12 August 2026) | https://entreprendre.service-public.gouv.fr/vosdroits/F31027 |
| TX-NL-CAO | FNV, cao Zorgvervoer en Taxi 2026--2027 | https://www.fnv.nl/getmedia/2c9aa04a-a0c5-4638-9a76-7c677772372b/501-zorgvervoer-en-taxi-cao-01-01-2026-tm-31-12-2027-v07102026.pdf?ext=.pdf |
| TX-NL-CBR | CBR, Netherlands, information about taxi examinations | https://www.cbr.nl/nl/beroepsexamens/taxi.htm |
| TX-ES-CC | BOE-A-2025-16990, national agreement of the taxi trade | https://www.boe.es/boe/dias/2025/08/18/pdfs/BOE-A-2025-16990.pdf |
| TX-PT-CMT | Portugal, Portaria 251-A/2015 on the training and examination of taxi drivers, copy of the transport authority AMT | https://www.amt-autoridade.pt/media/1847/portaria_n_251-a_2015_de_18_de_agosto.pdf |
| TX-PT-TV | gov.pt, Pedir o certificado de motorista de transporte em veículo de disponibilização eletrónica (CMTVDE) | https://www.gov.pt/servicos/pedir-o-certificado-para-motorista-de-transporte-em-veiculo-descaracterizado-cmtvde |
| TX-PT-L59 | Diário da República, 25 August 2026, Law 45/2018 on platform transport as amended by Law 59/2026 | https://files.diariodarepublica.pt/1s/2026/08/16400/0000300044.pdf |
| TX-US-TLC | New York City Taxi and Limousine Commission, Get a TLC driver's licence | https://www.nyc.gov/site/tlc/drivers/get-a-tlc-drivers-license.page |
| TX-US-ONET | O*NET OnLine, Taxi Drivers 53-3054.00 | https://www.onetonline.org/link/details/53-3054.00 |
| IP-BR-IMB | IMBEL, pay table of April 2026 (as read for `indpay`) | sources/ledger/study-industrial-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| taxid:fr-pcs | France, INSEE's list of trades for unit 642A (employed taxi drivers) names: Chauffeur de taxi (salarié) | 642A | unit | INSEE-PCS642A | 2026-12-23 |
| taxid:fr-bts | France, INSEE Base Tous salariés 2023, PCS-ESE 642A employed taxi drivers, full-time jobs held all year, median band of gross annual pay by age: 19-22 not published; 23-26 not published; 27-30 26 000 à 27 999 euros; 31-34 26 000 à 27 999 euros; all ages 26 000 à 27 999 euros | bands | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| taxid:fr-est-0 | Estimate, France, 0 years: the median band of the age group reached (taxid:fr-bts), work taken to start at about 20, age group ages 27--30; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| taxid:fr-est-2-3 | Estimate, France, 2--3 years: the median band of the age group reached (taxid:fr-bts), work taken to start at about 20, age group ages 27--30; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| taxid:fr-est-5 | Estimate, France, 5 years: the median band of the age group reached (taxid:fr-bts), work taken to start at about 20, age group ages 27--30; no band is published for the younger | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| taxid:fr-est-10 | Estimate, France, 10 years: the median band of the age group reached (taxid:fr-bts), work taken to start at about 20, age group ages 27--30 | 26000--27999 | EUR a year | INSEE-BTS2023 | 2026-12-22 |
| taxid:us-oes | United States, wages of taxi drivers (SOC 53-3054), May 2025: P10 34,650, P25 37,790, median 42,100, P75 60,960, P90 75,800 | 42100 | USD a year | ONET-W | 2026-12-22 |
| taxid:us-est-0 | Estimate, United States, 0 years: the 10th percentile of the full-time pay of the occupation (taxid:us-oes) | 34650 | USD a year | ONET-W | 2026-12-22 |
| taxid:us-est-2-3 | Estimate, United States, 2--3 years: the 25th percentile of the full-time pay of the occupation (taxid:us-oes) | 37790 | USD a year | ONET-W | 2026-12-22 |
| taxid:us-est-5 | Estimate, United States, 5 years: half-way from the 25th percentile to the median of the full-time pay of the occupation (taxid:us-oes) | 39940 | USD a year | ONET-W | 2026-12-22 |
| taxid:us-est-10 | Estimate, United States, 10 years: the median of the full-time pay of the occupation (taxid:us-oes) | 42100 | USD a year | ONET-W | 2026-12-22 |
| taxid:in-est-2-3 | Estimate, staff car driver, grade II, of the New Mangalore port, 2--3 years: the first step (roadt:in-nmp) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 27,400 x 1.03^2.5 | 29500 | INR a month | RT-IN-NMP | 2026-12-22 |
| taxid:in-est-5 | Estimate, staff car driver, grade II, of the New Mangalore port, 5 years: the first step (roadt:in-nmp) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 27,400 x 1.03^5 | 31760 | INR a month | RT-IN-NMP | 2026-12-22 |
| taxid:in-est-10 | Estimate, staff car driver, grade II, of the New Mangalore port, 10 years: the first step (roadt:in-nmp) raised by the 3 % yearly increment of central public companies (indpay:in-beml, indpay:in-bhel): 27,400 x 1.03^10 | 36820 | INR a month | RT-IN-NMP | 2026-12-22 |
| taxid:id-est-2-3 | Estimate, Indonesia, 2--3 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.0315 (indpay:id-sen) | 3818000--3818000 | IDR a month | VH-ID-JT | 2026-12-22 |
| taxid:id-est-5 | Estimate, Indonesia, 5 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.064 (indpay:id-sen) | 3939000--3939000 | IDR a month | VH-ID-JT | 2026-12-22 |
| taxid:id-est-10 | Estimate, Indonesia, 10 years: the legal minimum at entry (veh:id-sem, veh:id-sem) times the seniority factor 1.1677 (indpay:id-sen) | 4322000--4322000 | IDR a month | VH-ID-JT | 2026-12-22 |
| taxid:uk-est-0 | Estimate, United Kingdom, 0 years: 12.71 (minw:uk-nlw) x 37.5 hours (the full-time year of this book, indpay:uk-floor) x 52 weeks, rounded; 35,000 is the figure of the careers service for experienced workers (taxid:uk-pay) | 24780 | GBP a year | TX-UK-NCS | 2026-12-22 |
| taxid:uk-est-2-3 | Estimate, United Kingdom, 2--3 years: 24,780 + 0.25 x (35,000 - 24,780), rounded; 35,000 is the figure of the careers service for experienced workers (taxid:uk-pay) | 27340 | GBP a year | TX-UK-NCS | 2026-12-22 |
| taxid:uk-est-5 | Estimate, United Kingdom, 5 years: 24,780 + 0.5 x (35,000 - 24,780), rounded; 35,000 is the figure of the careers service for experienced workers (taxid:uk-pay) | 29890 | GBP a year | TX-UK-NCS | 2026-12-22 |
| taxid:fr-cond | France, taxi driver: licence B for at least 3 years, or 2 after accompanied driving; a medical check by an approved doctor; first-aid training less than 2 years old; a record free of certain convictions; an examination and a professional card | 3 / 2 | years | TX-FR-TAXI | 2026-12-22 |
| taxid:fr-course | France, same page: a course is optional and recommended, about 50 to 300 hours, about 400 to 3,000 euros; the examination has theory on the rules and practice of driving and behaviour | 50--300 / 400--3000 | hours / EUR | TX-FR-TAXI | 2026-12-22 |
| taxid:fr-dep | France, same page: the card holds for the department of the examination; a driver may work in 4 departments at most; mobility training of 14 hours, 35 for Paris | 4 / 14 / 35 | departments / hours / hours | TX-FR-TAXI | 2026-12-22 |
| taxid:fr-hail | France, same page: only a driver with a taxi licence of the town (ADS) may take customers who hail in the street; free licences go by a waiting list renewed every year, with priority for those who drove as employee or tenant for at least 2 years; a licence may also be bought from a colleague | 2 | years | TX-FR-TAXI | 2026-12-22 |
| taxid:fr-rent | France, same page: a driver may own the licence, rent it or be employed; in Paris the rent of a licence with the car is about 3,500 euros a month; a tenant has no unemployment insurance; an employee also gets a share of the monthly takings | 3500 | EUR a month | TX-FR-TAXI | 2026-12-22 |
| taxid:fr-vtc | France, private hire driver (VTC): licence B for 3 years, medical check, clean record, an examination open to every level of schooling, since 12 August 2026 the only way in; the course takes about 50 to 300 hours | 50--300 | hours | TX-FR-VTC | 2026-12-22 |
| taxid:fr-app | France, same page: the private hire driver may join booking platforms, which pass on requests; the card is valid in the whole country and costs about 60 euros; the firm must be on a register, renewed every 5 years | 60 / 5 | EUR / years | TX-FR-VTC | 2026-12-22 |
| taxid:nl-tab | Netherlands, agreement for care transport and taxis, monthly pay from 1 January 2026: step 5, the first in use, 2,689.62; step 6 2,746.52; step 7 2,803.40; step 8 2,860.26, the last for drivers of street taxis; step 9 2,917.15; step 10 2,974.04; step 12 3,087.80 | 2689.62--3087.80 | EUR a month | TX-NL-CAO | 2026-12-22 |
| taxid:nl-tip | Netherlands, same agreement: the driver who works only on street taxis stops at step 8 because of income from tips; street taxi means picking up from a rank, in the street or after a call, with a taximeter | 8 | step | TX-NL-CAO | 2026-12-22 |
| taxid:nl-year | Netherlands, same agreement: a year of experience is a full year worked in the trade from the age of 21; the steps follow the years; experience is lost after 3 years or more out of the trade | 21 / 3 | years | TX-NL-CAO | 2026-12-22 |
| taxid:nl-duty | Netherlands, same agreement: a break of at least 15 minutes; a rest of at least 10 hours in every 24; 10 % more for the hours when a split duty stretches over more than 12 hours | 15 / 10 / 12 | minutes / hours / hours | TX-NL-CAO | 2026-12-22 |
| taxid:nl-card | Netherlands: a full or a limited taxi card; examinations at the CBR, in Dutch; with the limited card only regular passengers, routes and times, and no handling of money | 2 | cards | TX-NL-CBR | 2026-12-22 |
| taxid:es-tab | Spain, national taxi agreement, guaranteed yearly pay of 2025: driver 17,500; specialised driver 19,500; raised from 2026 by the price index, at most 3 % | 17500--19500 | EUR a year | TX-ES-CC | 2026-12-22 |
| taxid:es-spec | Spain, same agreement: the specialised driver also handles the paperwork and upkeep of the vehicles: transport cards, town inspections, the test of vehicle and taximeter, accident files | 4 | tasks | TX-ES-CC | 2026-12-22 |
| taxid:es-hours | Spain, same agreement: 1,780 hours a year, at most 40 a week on average, at least 12 hours between two days; the weekly rest falls together with the rest day of the vehicle; a share of the takings may be agreed | 1780 / 40 / 12 | hours | TX-ES-CC | 2026-12-22 |
| taxid:pt-cmt | Portugal, taxi driver's certificate (CMT): initial course of at least 125 hours with theory and practice, an examination by the transport institute, further training of 25 hours | 125 / 25 | hours | TX-PT-CMT | 2026-12-22 |
| taxid:pt-tvde | Portugal, certificate for platform drivers (CMTVDE), compulsory, valid for 5 years and renewable; a course that has to be passed | 5 | years | TX-PT-TV | 2026-12-22 |
| taxid:pt-tvdh | Portugal, law on platform transport as amended in August 2026: licence B for more than three years; initial course of at least 50 hours with theory and practice | 3 / 50 | years / hours | TX-PT-L59 | 2026-12-22 |
| taxid:br-est-5 | Estimate, Brazil, 5 years: first step of drivers at IMBEL (indpay:br-imb-aux) with one grade of 3 % (indpay:br-imb-step): 2,076.02 x 1.03 | 2138.30 | BRL a month | IP-BR-IMB | 2026-12-22 |
| taxid:br-est-10 | Estimate, Brazil, 10 years: the same step with two grades: 2,076.02 x 1.0609 | 2202.45 | BRL a month | IP-BR-IMB | 2026-12-22 |
| taxid:uk-pay | United Kingdom, taxi driver: 20,000 for starters, 35,000 for experienced drivers | 20000--35000 | GBP a year | TX-UK-NCS | 2026-12-22 |
| taxid:uk-hrs | United Kingdom, same page: variable hours, with evenings and weekends; earnings depend on hours and shifts, place, length of the trips, number of taxis and the kind of contract | 5 | factors | TX-UK-NCS | 2026-12-22 |
| taxid:uk-cond | United Kingdom, same page: licence held for 12 months, 3 years in London; over 18, over 21 in some areas; enhanced background check, medical, driving assessment; in London the Knowledge and an English requirement | 12 / 3 | months / years | TX-UK-NCS | 2026-12-22 |
| taxid:uk-tasks | United Kingdom, same page: take jobs by phone or app; watch the traffic; help with luggage and with getting in and out; take payments; keep vehicle and accounts in order | 5 | tasks | TX-UK-NCS | 2026-12-22 |
| taxid:uk-own | United Kingdom, same page: drivers usually need a vehicle of their own, some firms rent one out; a private hire driver needs insurance for hire and reward | 1 | vehicle | TX-UK-NCS | 2026-12-22 |
| taxid:uk-next | United Kingdom, same page: supervisor or manager in the control room, taxi licensing at a council, operator with drivers of one's own, chauffeur | 4 | moves | TX-UK-NCS | 2026-12-22 |
| taxid:uk-law | United Kingdom, England and Wales: a taxi may wait at a rank or be hailed in the street, a private hire vehicle must be booked; driver, vehicle and operator need licences from the same authority; the council checks whether the applicant is a fit and proper person | 3 | licences | TX-UK-GOV | 2026-12-22 |
| taxid:uk-know | United Kingdom, London: taxis can be hailed and asked to go anywhere, so drivers must learn and pass the Knowledge of London | 1 | examination | TX-UK-TFL | 2026-12-22 |
| taxid:uk-num | United Kingdom, England on 1 April 2024: 381,092 driver licences; 313,008 vehicles, 82 % of them private hire; 54 % of the taxis take a wheelchair | 381092 / 313008 / 82 / 54 | licences / vehicles / % / % | TX-UK-DFT | 2026-12-22 |
| taxid:us-tasks | United States, taxi drivers: take requests from dispatchers by radio, telephone or computer; run the meter and announce the fare; help with luggage; advise on hotels and restaurants; test lights, brakes and wipers; check tyres, oil and water; clean inside and outside; write accident reports | 8 | tasks | TX-US-ONET | 2026-12-22 |
| taxid:us-emp | United States, employed taxi drivers in 2025 | 204200 | employees | TX-US-ONET | 2026-12-22 |
| taxid:us-tlc | United States, New York City licence: at least 19 years; a driving licence of a chauffeur class; no more than 5 points in 15 months; a medical examination; a drug test; 6 hours of defensive driving; a 24-hour course with an examination; training with wheelchair-accessible vehicles | 19 / 5 / 6 / 24 | years / points / hours / hours | TX-US-TLC | 2026-12-22 |
