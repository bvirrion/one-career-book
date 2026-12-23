import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="taxi-driver"; prefix="taxid"; title="Taxi and ride-hail driver"
intro="""Pay of employed drivers: legal minimum, then INSEE unit 642A (France); agreement for care transport and taxis 2026, steps by years of experience (Netherlands); national taxi agreement, 2025 (Spain); national minimum wage (Portugal); drivers of the public company IMBEL (Brazil); staff car drivers of a port authority (India); minimum wage of the city of Semarang (Indonesia); Saudi class B; 53-3054 (United States); legal minimum, then the careers service (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('642A','employed taxi drivers','Chauffeur de taxi (salarié)')  # 2026-12-23: survey band (notes, Stint 11)
nl=[(2689.62,2689.62,"month",12,2026,"A","taxid:nl-tab","Agreement for care transport and taxis, January 2026; the steps count years of experience; a driver who works only on street taxis stops at step 8, because of the tips.","step 5, the first in use"),
(2689.62,2689.62,"month",12,2026,"A","taxid:nl-tab","","step 5"),
(2689.62,2746.52,"month",12,2026,"A","taxid:nl-tab","","steps 5 and 6"),
(2860.26,2974.04,"month",12,2026,"A","taxid:nl-tab","","step 8, street taxi, to step 10")]
es=[(17500,17500,"year","",2025,"A","taxid:es-tab","National taxi agreement, guaranteed pay of 2025 for 1,780 hours; a share of the takings may be agreed on top; the specialised driver after ten years is assumed.","driver"),
(17500,17500,"year","",2025,"A","taxid:es-tab","","driver"),(17500,17500,"year","",2025,"A","taxid:es-tab","","driver"),
(19500,19500,"year","",2025,"A","taxid:es-tab","","specialised driver")]
pt=[(920,920,"month",14,2026,"S","minw:pt-rmmg elec:pt-14","The national minimum wage; no pay table for taxi or platform drivers was found; 14 payments.","" )]+[(920,920,"month",14,2026,"S","minw:pt-rmmg elec:pt-14","","")]*3
br=[(2076.02,2076.02,"month",13,2026,"S","indpay:br-imb-aux elec:br-13","First step for drivers in the pay table of the public company IMBEL, April 2026, used because no floor for taxi drivers was found; most taxi drivers work for themselves; 13 payments.","first step"),
(2076.02,2076.02,"month",13,2026,"S","indpay:br-imb-aux elec:br-13","","first step"),
(2138.30,2138.30,"month",13,2026,"E","taxid:br-est-5 indpay:br-imb-aux indpay:br-imb-step","","one grade of 3\\,\\% more"),
(2202.45,2202.45,"month",13,2026,"E","taxid:br-est-10 indpay:br-imb-aux indpay:br-imb-step","","two grades of 3\\,\\% more")]
globals()["in"]=grow3(prefix,R,"in",27400,"roadt:in-nmp","staff car driver, grade II, of the New Mangalore port","INR a month","RT-IN-NMP",note="First step for staff car drivers, grade II, of a public port authority, before allowances; drivers with a cab of their own live from the fares.")
id=id_veh(prefix,R,3701709,"veh:id-sem","Minimum wage of 2026 of the city of Semarang, Central Java, at entry; drivers of the ride-hail platforms are not covered by it.")
sa=sa_w("b","a craftsman, the group of drivers")
us=("53-3054","taxi drivers",34650,37790,42100,60960,75800)
us_note="Survey of employed taxi drivers, 2025; 86\\,\\% of the trade, with chauffeurs and shuttle drivers, are self-employed and not counted."
uk=uk_ncs(prefix,R,38,35000,"TX-UK-NCS",("taxid:uk-pay","taxid:uk-hrs"),note="From the legal minimum of 2026 for a week of 37.5 hours, the full-time year of this book, to the figure of the careers service for experienced drivers; most are self-employed.")
S=SS("RT-IN-NMP","VH-ID-JT","INSEE-BTS2023")+[
("TX-UK-NCS","National Careers Service, Taxi driver","https://nationalcareers.service.gov.uk/job-profiles/taxi-driver"),
("TX-UK-GOV","GOV.UK, Driver licences for taxis and private hire vehicles","https://www.gov.uk/taxi-driver-licence"),
("TX-UK-TFL","Transport for London, Learn the Knowledge of London","https://tfl.gov.uk/info-for/taxis-and-private-hire/licensing/learn-the-knowledge-of-london"),
("TX-UK-DFT","Department for Transport, Taxi and private hire vehicle statistics, England: 2024 (revised)","https://www.gov.uk/government/statistics/taxi-and-private-hire-vehicle-statistics-england-2024"),
("TX-FR-TAXI","Service Public Entreprendre, France, Devenir chauffeur de taxi (13 July 2026)","https://entreprendre.service-public.gouv.fr/vosdroits/F21907"),
("TX-FR-VTC","Service Public Entreprendre, France, Devenir chauffeur de VTC (12 August 2026)","https://entreprendre.service-public.gouv.fr/vosdroits/F31027"),
("TX-NL-CAO","FNV, cao Zorgvervoer en Taxi 2026--2027","https://www.fnv.nl/getmedia/2c9aa04a-a0c5-4638-9a76-7c677772372b/501-zorgvervoer-en-taxi-cao-01-01-2026-tm-31-12-2027-v07102026.pdf?ext=.pdf"),
("TX-NL-CBR","CBR, Netherlands, information about taxi examinations","https://www.cbr.nl/nl/beroepsexamens/taxi.htm"),
("TX-ES-CC","BOE-A-2025-16990, national agreement of the taxi trade","https://www.boe.es/boe/dias/2025/08/18/pdfs/BOE-A-2025-16990.pdf"),
("TX-PT-CMT","Portugal, Portaria 251-A/2015 on the training and examination of taxi drivers, copy of the transport authority AMT","https://www.amt-autoridade.pt/media/1847/portaria_n_251-a_2015_de_18_de_agosto.pdf"),
("TX-PT-TV","gov.pt, Pedir o certificado de motorista de transporte em veículo de disponibilização eletrónica (CMTVDE)","https://www.gov.pt/servicos/pedir-o-certificado-para-motorista-de-transporte-em-veiculo-descaracterizado-cmtvde"),
("TX-PT-L59","Diário da República, 25 August 2026, Law 45/2018 on platform transport as amended by Law 59/2026","https://files.diariodarepublica.pt/1s/2026/08/16400/0000300044.pdf"),
("TX-US-TLC","New York City Taxi and Limousine Commission, Get a TLC driver's licence","https://www.nyc.gov/site/tlc/drivers/get-a-tlc-drivers-license.page"),
("TX-US-ONET","O*NET OnLine, Taxi Drivers 53-3054.00","https://www.onetonline.org/link/details/53-3054.00"),
]
R+=[
"fr-cond | France, taxi driver: licence B for at least 3 years, or 2 after accompanied driving; a medical check by an approved doctor; first-aid training less than 2 years old; a record free of certain convictions; an examination and a professional card | 3 / 2 | years | TX-FR-TAXI",
"fr-course | France, same page: a course is optional and recommended, about 50 to 300 hours, about 400 to 3,000 euros; the examination has theory on the rules and practice of driving and behaviour | 50--300 / 400--3000 | hours / EUR | TX-FR-TAXI",
"fr-dep | France, same page: the card holds for the department of the examination; a driver may work in 4 departments at most; mobility training of 14 hours, 35 for Paris | 4 / 14 / 35 | departments / hours / hours | TX-FR-TAXI",
"fr-hail | France, same page: only a driver with a taxi licence of the town (ADS) may take customers who hail in the street; free licences go by a waiting list renewed every year, with priority for those who drove as employee or tenant for at least 2 years; a licence may also be bought from a colleague | 2 | years | TX-FR-TAXI",
"fr-rent | France, same page: a driver may own the licence, rent it or be employed; in Paris the rent of a licence with the car is about 3,500 euros a month; a tenant has no unemployment insurance; an employee also gets a share of the monthly takings | 3500 | EUR a month | TX-FR-TAXI",
"fr-vtc | France, private hire driver (VTC): licence B for 3 years, medical check, clean record, an examination open to every level of schooling, since 12 August 2026 the only way in; the course takes about 50 to 300 hours | 50--300 | hours | TX-FR-VTC",
"fr-app | France, same page: the private hire driver may join booking platforms, which pass on requests; the card is valid in the whole country and costs about 60 euros; the firm must be on a register, renewed every 5 years | 60 / 5 | EUR / years | TX-FR-VTC",
"nl-tab | Netherlands, agreement for care transport and taxis, monthly pay from 1 January 2026: step 5, the first in use, 2,689.62; step 6 2,746.52; step 7 2,803.40; step 8 2,860.26, the last for drivers of street taxis; step 9 2,917.15; step 10 2,974.04; step 12 3,087.80 | 2689.62--3087.80 | EUR a month | TX-NL-CAO",
"nl-tip | Netherlands, same agreement: the driver who works only on street taxis stops at step 8 because of income from tips; street taxi means picking up from a rank, in the street or after a call, with a taximeter | 8 | step | TX-NL-CAO",
"nl-year | Netherlands, same agreement: a year of experience is a full year worked in the trade from the age of 21; the steps follow the years; experience is lost after 3 years or more out of the trade | 21 / 3 | years | TX-NL-CAO",
"nl-duty | Netherlands, same agreement: a break of at least 15 minutes; a rest of at least 10 hours in every 24; 10 % more for the hours when a split duty stretches over more than 12 hours | 15 / 10 / 12 | minutes / hours / hours | TX-NL-CAO",
"nl-card | Netherlands: a full or a limited taxi card; examinations at the CBR, in Dutch; with the limited card only regular passengers, routes and times, and no handling of money | 2 | cards | TX-NL-CBR",
"es-tab | Spain, national taxi agreement, guaranteed yearly pay of 2025: driver 17,500; specialised driver 19,500; raised from 2026 by the price index, at most 3 % | 17500--19500 | EUR a year | TX-ES-CC",
"es-spec | Spain, same agreement: the specialised driver also handles the paperwork and upkeep of the vehicles: transport cards, town inspections, the test of vehicle and taximeter, accident files | 4 | tasks | TX-ES-CC",
"es-hours | Spain, same agreement: 1,780 hours a year, at most 40 a week on average, at least 12 hours between two days; the weekly rest falls together with the rest day of the vehicle; a share of the takings may be agreed | 1780 / 40 / 12 | hours | TX-ES-CC",
"pt-cmt | Portugal, taxi driver's certificate (CMT): initial course of at least 125 hours with theory and practice, an examination by the transport institute, further training of 25 hours | 125 / 25 | hours | TX-PT-CMT",
"pt-tvde | Portugal, certificate for platform drivers (CMTVDE), compulsory, valid for 5 years and renewable; a course that has to be passed | 5 | years | TX-PT-TV",
"pt-tvdh | Portugal, law on platform transport as amended in August 2026: licence B for more than three years; initial course of at least 50 hours with theory and practice | 3 / 50 | years / hours | TX-PT-L59",
"br-est-5 | Estimate, Brazil, 5 years: first step of drivers at IMBEL (indpay:br-imb-aux) with one grade of 3 % (indpay:br-imb-step): 2,076.02 x 1.03 | 2138.30 | BRL a month | TX-ES-CC",
"br-est-10 | Estimate, Brazil, 10 years: the same step with two grades: 2,076.02 x 1.0609 | 2202.45 | BRL a month | TX-ES-CC",
"uk-pay | United Kingdom, taxi driver: 20,000 for starters, 35,000 for experienced drivers | 20000--35000 | GBP a year | TX-UK-NCS",
"uk-hrs | United Kingdom, same page: variable hours, with evenings and weekends; earnings depend on hours and shifts, place, length of the trips, number of taxis and the kind of contract | 5 | factors | TX-UK-NCS",
"uk-cond | United Kingdom, same page: licence held for 12 months, 3 years in London; over 18, over 21 in some areas; enhanced background check, medical, driving assessment; in London the Knowledge and an English requirement | 12 / 3 | months / years | TX-UK-NCS",
"uk-tasks | United Kingdom, same page: take jobs by phone or app; watch the traffic; help with luggage and with getting in and out; take payments; keep vehicle and accounts in order | 5 | tasks | TX-UK-NCS",
"uk-own | United Kingdom, same page: drivers usually need a vehicle of their own, some firms rent one out; a private hire driver needs insurance for hire and reward | 1 | vehicle | TX-UK-NCS",
"uk-next | United Kingdom, same page: supervisor or manager in the control room, taxi licensing at a council, operator with drivers of one's own, chauffeur | 4 | moves | TX-UK-NCS",
"uk-law | United Kingdom, England and Wales: a taxi may wait at a rank or be hailed in the street, a private hire vehicle must be booked; driver, vehicle and operator need licences from the same authority; the council checks whether the applicant is a fit and proper person | 3 | licences | TX-UK-GOV",
"uk-know | United Kingdom, London: taxis can be hailed and asked to go anywhere, so drivers must learn and pass the Knowledge of London | 1 | examination | TX-UK-TFL",
"uk-num | United Kingdom, England on 1 April 2024: 381,092 driver licences; 313,008 vehicles, 82 % of them private hire; 54 % of the taxis take a wheelchair | 381092 / 313008 / 82 / 54 | licences / vehicles / % / % | TX-UK-DFT",
"us-tasks | United States, taxi drivers: take requests from dispatchers by radio, telephone or computer; run the meter and announce the fare; help with luggage; advise on hotels and restaurants; test lights, brakes and wipers; check tyres, oil and water; clean inside and outside; write accident reports | 8 | tasks | TX-US-ONET",
"us-emp | United States, employed taxi drivers in 2025 | 204200 | employees | TX-US-ONET",
"us-tlc | United States, New York City licence: at least 19 years; a driving licence of a chauffeur class; no more than 5 points in 15 months; a medical examination; a drug test; 6 hours of defensive driving; a 24-hour course with an examination; training with wheelchair-accessible vehicles | 19 / 5 / 6 / 24 | years / points / hours / hours | TX-US-TLC",
]
R=[r.replace("| BRL a month | TX-ES-CC","| BRL a month | IP-BR-IMB") for r in R]
S+=SS("IP-BR-IMB")
