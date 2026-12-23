import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="car-mechanic"; prefix="carme"; title="Car mechanic"
intro="""Pay: INSEE unit 634C (France); agreement of the car and two-wheeler trade, February 2026 (Netherlands); vehicle workshops of Navarra, 2025 (Spain); Porto traders' agreement 2026 (Portugal); notice of a town in Goiás, 2026 (Brazil); legal minimum of the automobile workshops of Puducherry, 2024 (India); minimum wage of the city of Semarang (Indonesia); Saudi class C; 49-3023 (United States); ASHE 5231 (United Kingdom). Shared rows used: `veh`, `minw`, `indpay`, `indrt`, `elec`, `stappr`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("634C","Mécaniciens qualifiés en maintenance, entretien, réparation : automobile")
nl=nl_mvt(("C","D","E","F"),"veh:nl-ref")
es=es_nav("s321",True)
_p="veh:pt-por veh:pt-porc elec:pt-14"
pt=[(950,960,"month",14,2026,"A",_p,"Agreement of the traders of Porto, July 2026, metal trades; three years in a class are needed for the next; 14 payments.","first-year trainee, levels VIII and VII"),(990,990,"month",14,2026,"A",_p,"","third class"),(1010,1010,"month",14,2026,"A",_p,"","second class"),(1060,1060,"month",14,2026,"A",_p,"","first class")]
br=br_sma(prefix,R,4200,"a vehicle mechanic")
globals()["in"]=in_py(prefix,R,14970,15296,"assistant mechanic","mechanic")
id=id_veh(prefix,R,3701709,"veh:id-sem","Minimum wage of 2026 of the city of Semarang, Central Java, at entry.")
sa=sa_w("c","a skilled worker, assumed")
us=("49-3023","automotive service technicians and mechanics",34660,38900,50620,70430,81790)
uk=("5231","Vehicle technicians, mechanics and electricians")
S=SS("VH-IN-PY","VH-BR-SMA","VH-ID-JT")+[
("CM-UK-NCS","National Careers Service, Motor mechanic","https://nationalcareers.service.gov.uk/job-profiles/motor-mechanic"),
("CM-UK-MOT","GOV.UK, Become an MOT tester","https://www.gov.uk/become-an-mot-tester"),
("CM-UK-STD","Skills England, ST0033, Motor vehicle service and maintenance technician (light vehicle)","https://skillsengland.education.gov.uk/apprenticeships/st0033-v1-5"),
("CM-US-ONET","O*NET OnLine, Automotive Service Technicians and Mechanics 49-3023.00","https://www.onetonline.org/link/details/49-3023.00"),
("CM-NL-MBO","KiesMBO, Allround technicus voertuigen en mobiele werktuigen (figures and film)","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/mobiliteit-en-techniek/allround-technicus-voertuigen-en-mobiele-werktuigen"),
("CM-IN-DGT","DGT, India, Mechanic Motor Vehicle, curriculum","https://dgt.gov.in/sites/default/files/2026-09/Mechanic-Motor-Vehicle_CTS2.0_NSQF-4_0.pdf"),
("CM-FR-CAP","France compétences, RNCP40997, CAP Maintenance des véhicules","https://www.francecompetences.fr/recherche/rncp/40997/"),
("CM-ES-EM","BOE, Real Decreto 453/2010, Técnico en Electromecánica de Vehículos Automóviles","https://www.boe.es/eli/es/rd/2010/04/16/453"),
]
R+=[
"uk-hours | United Kingdom, motor mechanic: 38 to 45 hours a week; evenings and weekends possible; 22,000 for starters, 42,000 for experienced workers | 38--45 | hours a week | CM-UK-NCS",
"uk-tasks | United Kingdom, same page: find faults with hand tools or a computer; tell customers what is needed and what it costs; maintain, repair, replace; test on the road; keep the stock and the service records; work with high-voltage batteries of hybrid and electric cars | 6 | tasks | CM-UK-NCS",
"uk-route | United Kingdom, same page: advanced apprenticeship of 2 to 3 years, usually with 5 GCSEs including English and mathematics; or a college course; or the academy of a breakdown company | 2--3 | years | CM-UK-NCS",
"uk-place | United Kingdom, same page: the workplace may be noisy and dirty and the work physically active; a driving licence may be needed | 3 | conditions | CM-UK-NCS",
"uk-next | United Kingdom, same page: master technician or diagnostic technician, roadside assistance, motorsport, electric vehicles, own business, training apprentices or teaching | 7 | moves | CM-UK-NCS",
"uk-green | United Kingdom, same page: used batteries, oil and tyres can be recycled | 3 | materials | CM-UK-NCS",
"uk-vid | United Kingdom, same page, two apprentices who look after ambulances: changing brakes was new in the first year, later engines are taken out alone; brakes one day, an engine the next; without the workshop the ambulances do not go out | 2 | apprentices | CM-UK-NCS",
"uk-std | United Kingdom, apprenticeship ST0033, level 3: 36 months; service and inspect, keep the workshop safe, find faults and repair, serve customers; works for a dealership of one maker or an independent garage with many makes | 36 | months | CM-UK-STD",
"uk-mott | United Kingdom, tester of the yearly roadworthiness test: training and an assessment every year | 1 | a year | CM-UK-MOT",
"uk-trade | United Kingdom, same standard: the car trade employs more than half a million people at about 70,000 employers | 500000 / 70000 | employees / employers | CM-UK-STD",
"uk-size | United Kingdom, same standard: in a large dealership the technician answers to a workshop controller, in a small garage to the owner or manager; in a small garage apprentices may also handle the delivery of parts | 2 | kinds of workshop | CM-UK-STD",
"us-ctx | United States, car mechanics: contaminants daily 69 %; protective equipment daily 86 %; noise daily 51 %; time pressure daily 52 %; more than 40 hours a week 52 %; standing always or almost always 43 %; small burns and cuts daily 39 %; very hot or cold daily 35 %; hands always busy 83 %; indoors without climate control daily 59 % | 69 / 86 / 51 / 52 / 52 / 43 / 39 / 35 / 83 / 59 | % of answers | CM-US-ONET",
"us-tasks | United States, same group: work through checklists of belts, hoses, steering, plugs, brakes, fuel system and wheel bearings; align wheels; repair and adjust brakes; service air conditioning, cooling and electrical systems; talk to customers about the problem; test drive | 6 | tasks | CM-US-ONET",
"us-emp | United States: 825,800 employees in 2025, expected to grow by 5 to 6 % by 2035; 66,200 openings a year | 825800 / 5--6 / 66200 | employees / % / openings | CM-US-ONET",
"nl-pass | Netherlands, all-round technician of vehicles: 59 % of the students passed in the last school year; 28 % went on to another course; chances of a work placement rated more than sufficient | 59 / 28 | % | CM-NL-MBO",
"nl-film | Netherlands, same page, film of a student: reads the faults with a laptop, then measures the alternator; bolts on an exhaust manifold at 42 newton metres; wants to finish a job without asking | 42 | newton metres | CM-NL-MBO",
"in-iti | India, trade Mechanic Motor Vehicle: 2 years, 2,400 hours and 150 hours at work a year; tenth class with science and mathematics; from 14 years; 24 to a class | 2 / 2400 / 150 / 24 | years / hours / hours a year / trainees | CM-IN-DGT",
"in-cont | India, same curriculum: first year measuring, electricity, batteries, welding, brakes, engine taken apart and put together, starter and alternator; second year gearbox, clutch, axles, steering, suspension, air conditioning, driving, electric, hybrid and hydrogen vehicles | 2 | years | CM-IN-DGT",
"fr-jobs | France, holders of the CAP work as mechanics for car maintenance or in fast-fit service; places: makers' networks, independent mechanics, car centres, quick repairers and tyre firms | 5 | kinds of workplace | CM-FR-CAP",
"es-jobs | Spain, the title is built on three vocational qualifications: engine and its auxiliary systems, transmission and running gear, electrical and electronic systems | 3 | qualifications | CM-ES-EM",
]
