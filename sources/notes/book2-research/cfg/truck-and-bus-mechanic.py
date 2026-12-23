import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="truck-and-bus-mechanic"; prefix="trubu"; title="Truck and bus mechanic"
intro="""Pay: agreement of the car trade, October 2026, steps of the lorry mechanics (France); agreement of the car and two-wheeler trade, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); road haulage agreement, workshop posts, March 2026 (Portugal); regional minimum of Paraná, group IV (Brazil); pay scale of the state road transport corporation of Telangana (India); minimum wage of the city of Surakarta (Indonesia); Saudi class C; 49-3031 (United States); four public bodies that advertised the post (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('634C','skilled mechanics who maintain and repair motor vehicles',"Mécanicien d'entretien (transport routier, réparation automobile); Diéséliste")  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mvt(("C","E","F","F"),"veh:nl-ref")
es=es_nav("3321",True)  # 2026-12-23: one Spanish agreement for chapters 60 to 67
pt=pt_ant(((925,939,"mechanic's helper to mechanic, level 1"),(939,939,"mechanic, level 1"),(958.30,958.30,"mechanic, level 2"),(972.95,972.95,"principal craftsman")))
br=br_prs(prefix,R,2407.90,"indpay:br-pr-4","Regional minimum wage of Paraná, 2026, group IV, for technicians, taken for mechanics of heavy vehicles; 13 payments.")
globals()["in"]=in_tgs(prefix,R,16550,"workshop post of the bus company","First step of the scale for workshop posts of the state bus company of Telangana, notice of 2025, before allowances.")
id=id_veh(prefix,R,2570000,"veh:id-sol","Minimum wage of 2026 of the city of Surakarta, Central Java, at entry.")
sa=sa_w("c","a skilled worker, assumed")
us=("49-3031","bus and truck mechanics and diesel engine specialists",44530,50540,61770,75470,88740)
uk=[(26187,26637,"year","",2026,"S","trubu:uk-dg","Pay in notices of public bodies: Dumfries and Galloway Council for a trainee, the Scottish fire service, then the South Yorkshire fire service; the years are assumed for the second and the last.","trainee, band 3"),
(32041,34472,"year","",2026,"S","trubu:uk-sfrs","","Scottish fire service"),
(36363,36363,"year","",2026,"S","trubu:uk-syf","","South Yorkshire, grade 7, start"),
(39152,39152,"year","",2026,"S","trubu:uk-syf","","South Yorkshire, grade 7, top")]
S=SS("IP-ES-MET","VH-ID-JT","VH-IN-TGS","IP-BR-PR2","VH-FR-SAL","VH-FR-RNQ")+[
("TB-UK-NCS","National Careers Service, Heavy vehicle technician","https://nationalcareers.service.gov.uk/job-profiles/heavy-vehicle-technician"),
("TB-UK-GMR","Driver and Vehicle Standards Agency, Guide to maintaining roadworthiness, commercial goods and passenger carrying vehicles (edition of 28 April 2025)","https://www.gov.uk/government/publications/guide-to-maintaining-roadworthiness/guide-to-maintaining-roadworthiness-commercial-goods-and-passenger-carrying-vehicles"),
("TB-UK-SFRS","Scottish Fire and Rescue Service, fact sheet HGV mechanic / technician (undated)","https://www.firescotland.gov.uk/media/tsjbuc05/factsheet-hgv-mechanic.pdf"),
("TB-UK-SYF","South Yorkshire Fire and Rescue Service, vacancy Vehicle Technician, January 2026","https://www.syfire.gov.uk/careers/vacancies/vehicle-technician-0"),
("TB-UK-BFRS","Buckinghamshire Fire and Rescue Service, vacancy HGV Vehicle Technician, September 2026","https://bucksfire.gov.uk/join-us/heavy-goods-vehicle-technician-v2/"),
("TB-UK-DGC","Dumfries and Galloway Council, vacancy Trainee HGV Technician, September 2026","https://myjobscotland.gov.uk/councils/dumfries-and-galloway-council/jobs/trainee-hgv-technician-487913"),
("TB-US-ONET","O*NET OnLine, Bus and Truck Mechanics and Diesel Engine Specialists 49-3031.00","https://www.onetonline.org/link/details/49-3031.00"),
("TB-US-RTD","Regional Transportation District, Denver, agreement with the transit union, version of January 2026","https://cdn.rtd-denver.com/image/upload/v1769634316/ATU_CBA_vastjt.pdf"),
("TB-IN-DGT","DGT, India, Mechanic Diesel, curriculum","https://dgt.gov.in/sites/default/files/2026-09/Mechanic_Diesel_CTS3.0_NSQF-3.5.pdf"),
]
R+=[
"uk-dg | United Kingdom, Dumfries and Galloway Council, trainee for heavy vehicles, 36 hours a week, September 2026, band 3; rises with experience and qualification | 26187--26637 | GBP a year | TB-UK-DGC",
"uk-dgl | United Kingdom, same notice: the trainee learns servicing and fault finding, vehicle electrics, hydraulics and pneumatics, welding, upkeep of road machines and special equipment, electric and other low-emission vehicles; goes to college | 7 | subjects | TB-UK-DGC",
"uk-sfrs | United Kingdom, Scottish Fire and Rescue Service, mechanic for heavy vehicles, fact sheet without a date: pay | 32041--34472 | GBP a year | TB-UK-SFRS",
"uk-sfrw | United Kingdom, same fact sheet: about 850 heavy and 800 light vehicles, four workshops; 35 hours a week in shifts between 7 and 19 o'clock; on call one week in six or in eight for 176.05 pounds a week | 850 / 800 / 4 / 35 | heavy vehicles / light vehicles / workshops / hours a week | TB-UK-SFRS",
"uk-syf | United Kingdom, South Yorkshire Fire and Rescue, vehicle technician, January 2026, 37 hours a week, grade 7; newcomers start at the bottom and rise step by step to the top; standby allowance on top | 36363--39152 | GBP a year | TB-UK-SYF",
"uk-syfr | United Kingdom, same notice: asks for a level 3 qualification in heavy vehicles, a lorry licence of class C and a place in the 24-hour call-out rota | 3 | conditions | TB-UK-SYF",
"uk-bf | United Kingdom, Buckinghamshire Fire and Rescue, heavy vehicle technician, September 2026, 39 hours a week, pay with guaranteed overtime and a tool allowance; on call one week in seven for 352 pounds a week; a colleague as mentor, usually for the first six months | 46173--46880 | GBP a year | TB-UK-BFRS",
"uk-hours | United Kingdom, heavy vehicle technician: 40 to 50 hours a week, days, nights or weekends on a rota; 26,000 for starters, 55,000 for experienced workers | 40--50 | hours a week | TB-UK-NCS",
"uk-route | United Kingdom, same page: advanced apprenticeship of around 3 years, as heavy vehicle or as bus and coach technician, usually with 5 GCSEs including English and mathematics; or a college course; or a direct application; some employers retrain car mechanics; the army and the air force train too | 3 | years | TB-UK-NCS",
"uk-tasks | United Kingdom, same page: scheduled service; repairs at breakdowns; faults in mechanical, electrical and hydraulic systems; parts taken apart, repaired and put together; ordering spare parts; preparing vehicles for the yearly test; quality checks; records of every job | 8 | tasks | TB-UK-NCS",
"uk-kind | United Kingdom, same page: lorries, trailers, transporters, forklifts, buses and coaches; employers are hauliers, airports, rental firms and bus companies; some jobs ask for a lorry licence; workshops may be noisy and dirty | 6 | kinds of vehicle | TB-UK-NCS",
"uk-next | United Kingdom, same page: senior service engineer, workshop manager, head of a dealership | 3 | moves | TB-UK-NCS",
"uk-insp | United Kingdom, guide of the vehicle agency: besides the yearly test, lorries and buses have safety inspections at intervals which the operator declares; example 6 weeks for hard work with tipping trailers; at least every 6 weeks for vehicles of 12 years and older, longer for light use | 6 | weeks | TB-UK-GMR",
"uk-rec | United Kingdom, same guide: inspection records are kept for at least 15 months, with the name of the inspector, the defects, who repaired them, and a signed declaration that the vehicle is in a safe and roadworthy condition | 15 | months | TB-UK-GMR",
"uk-nuts | United Kingdom, same guide: after a wheel has been off, the tightness of its nuts is checked again after 30 minutes at rest or after 40 to 80 km, and the check is recorded | 30 / 40--80 | minutes / km | TB-UK-GMR",
"uk-brake | United Kingdom, same guide: every safety inspection is expected to include an assessment of the brakes, on a roller tester, with an electronic monitoring system or with a decelerometer and temperature readings | 3 | methods | TB-UK-GMR",
"uk-walk | United Kingdom, same guide: a driver or another responsible person walks around the vehicle and checks it at least once in every 24 hours of service; defects are reported at once, and systems should also record that nothing was found | 1 | check in 24 hours | TB-UK-GMR",
"uk-irtec | United Kingdom, same guide: inspectors are strongly advised to gain a technical qualification and an accreditation such as IRTEC; those who work on vehicles with alternative fuels must have specific training about the risks | 1 | accreditation | TB-UK-GMR",
"uk-vor | United Kingdom, same guide: a vehicle declared off the road is entered in its file with date and reason, and nobody may use it | 2 | entries | TB-UK-GMR",
"us-ctx | United States, bus and truck mechanics: contaminants daily 85 %; noise daily 81 %; hands busy almost all the time 80 %; protective equipment daily 78 %; indoors without climate control daily 74 %; inside a vehicle or machine daily 68 %; cramped or awkward positions daily 67 %; dangerous equipment daily 60 %; bending almost all the time 59 %; very hot or cold daily 52 %; outdoors daily 49 %; cuts or burns daily 49 %; time pressure daily 40 % | 85 / 81 / 80 / 78 / 74 / 68 / 67 / 60 / 59 / 52 / 49 / 49 / 40 | % of answers | TB-US-ONET",
"us-resp | United States, same group: very high responsibility for the health and safety of others 72 %; talks with colleagues daily 90 %; exactness extremely important 53 % | 72 / 90 / 53 | % of answers | TB-US-ONET",
"us-tasks | United States, same group: inspect brakes, steering and wheel bearings; raise vehicles with jacks or hoists; adjust and reline brakes; read test instruments and handheld computers; listen to faulty equipment; rewire ignition, lights and panels; test drive; repair heating and cooling; overhaul engines, pumps, gearboxes, clutches and differentials | 9 | tasks | TB-US-ONET",
"us-emp | United States: 316,000 employees in 2025, expected to grow by 3 to 4 % by 2035; 24,400 openings a year | 316000 / 3--4 / 24400 | employees / % / openings | TB-US-ONET",
"us-rtd | United States, bus company of the Denver region, agreement: a general repair mechanic climbs the pay steps by passing 6 of 9 certifications, a project technician 7, a master mechanic all 9; each asks for a written test and a hands-on assessment | 6 / 7 / 9 | certifications of 9 | TB-US-RTD",
"us-rtdt | United States, same agreement: mechanics who bring their own tools get a yearly allowance after three months in the group, 540 dollars in the first year for the first group, 10 dollars more every year | 540 / 10 | USD a year | TB-US-RTD",
"in-iti | India, trade Mechanic Diesel: 1 year, 1,200 hours and 150 hours at work; tenth class with science and mathematics; from 14 years; 24 to a class | 1 / 1200 / 150 / 24 | years / hours / hours at work / trainees | TB-IN-DGT",
"in-cont | India, same curriculum: measuring, fitting, electricity and batteries, hydraulic and air brake systems, engine taken apart and overhauled, cooling, lubrication, electronic diesel injection, stationary engines, emission | 9 | subjects | TB-IN-DGT",
"fr-post | France, posts of the car trade: the maintenance mechanic for commercial vehicles prepares them for the periodic checks with a checklist and maintains tail lifts, concrete mixers and loading cranes; the specialist adds a first level of diagnosis and the overhaul of units; mechanics also fit conversion kits that turn a combustion vehicle into an electric one | 3 | kinds of equipment | VH-FR-RNQ",
]
