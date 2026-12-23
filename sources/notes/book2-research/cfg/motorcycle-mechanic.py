import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="motorcycle-mechanic"; prefix="motom"; title="Motorcycle mechanic"
intro="""Pay: INSEE unit 634C (France); agreement of the car and two-wheeler trade, February 2026 (Netherlands); metal agreement of the Madrid region, 2026 (Spain); metalworking agreement, April 2026 (Portugal); town notice in Goiás, vehicle mechanic (Brazil); legal minimum of the automobile workshops of Puducherry (India); sectoral minimum of Demak for the motorcycle industry (Indonesia); Saudi class C; 49-3052 (United States); careers service (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`, `minw`, `gaseng`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("634C","Mécaniciens qualifiés en maintenance, entretien, réparation : automobile")
nl=nl_mvt(("B","C","D","F"),"")
es=es_nav("s321")  # 2026-12-23: one Spanish agreement for chapters 60 to 67
pt=pt_aim([(10,10),(9,9),(8,8),(7,7)],"",note="Agreement of the metalworking industry, April 2026; the grades are those of a maintenance mechanic of like skill, an assumption; no agreement for motorcycle workshops was found; 14 payments.")
br=br_sma(prefix,R,4200,"a vehicle mechanic")
globals()["in"]=in_py(prefix,R,14796,15296,"assistant fitter","mechanic")
id=id_veh(prefix,R,3137685,"veh:id-moto","Sectoral minimum wage of 2026 for the motorcycle industry in the district of Demak, Central Java, taken for repair shops too.")
sa=sa_w("c","a technician, assumed")
us=("49-3052","motorcycle mechanics",34770,39550,48580,61510,74400)
uk=uk_ncs(prefix,R,40,40000,"MO-UK-NCS",("motom:uk-hours","motom:uk-hours"))
S=SS("IP-ES-MET","VH-BR-SMA","VH-IN-PY","VH-ID-JT")+[
("MO-UK-NCS","National Careers Service, Motorcycle mechanic","https://nationalcareers.service.gov.uk/job-profiles/motorcycle-mechanic"),
("MO-US-ONET","O*NET OnLine, Motorcycle Mechanics 49-3052.00","https://www.onetonline.org/link/details/49-3052.00"),
("MO-IN-DGT","DGT, India, Mechanic Two and Three Wheeler, curriculum","https://dgt.gov.in/sites/default/files/2025-01/Mech%20Two%20%26%20Three%20Wheeler_CTS2.0_NSQF-3.5.pdf"),
("MO-ES-EM","BOE, Real Decreto 453/2010, Técnico en Electromecánica de Vehículos Automóviles","https://www.boe.es/eli/es/rd/2010/04/16/453"),
]
R+=[
"uk-hours | United Kingdom, motorcycle mechanic: 38 to 40 hours a week, between 8 in the morning and 6 in the evening; 25,000 for starters, 40,000 for experienced workers | 38--40 | hours a week | MO-UK-NCS",
"uk-route | United Kingdom, same page: a college course; an apprenticeship as motorcycle technician, level 3, around 3 years, usually with 5 GCSEs including English and mathematics; or a direct application with experience in repairing vehicles; volunteering at races is suggested; a valid motorcycle licence is usually needed | 3 | years | MO-UK-NCS",
"uk-tasks | United Kingdom, same page: mechanical, electrical and electronic checks; makers' guides; finding faults; stripping, rebuilding and tuning engines; road tests; advice on time and cost; service records; changing motorcycles to the owner's wishes | 8 | tasks | MO-UK-NCS",
"uk-next | United Kingdom, same page: diagnostic technician, workshop manager, examiner of motorcycles for the yearly test, own business for sales and repairs, custom building | 5 | moves | MO-UK-NCS",
"us-ctx | United States, motorcycle mechanics: hands busy almost all the time 100 %; contaminants daily 98 %; standing almost all the time 93 %; noise daily 87 %; exactness extremely important 79 %; consequence of an error extremely serious 84 %; protective equipment daily 75 %; minor cuts and burns daily 57 %; time pressure daily 57 %; more than 40 hours a week 53 %; bending almost all the time 47 % | 100 / 98 / 93 / 87 / 79 / 84 / 75 / 57 / 57 / 53 / 47 | % of answers | MO-US-ONET",
"us-ctx2 | United States, same group: on an open vehicle or machine every day 58 %; room with climate control daily 64 %; constant contact with others 78 %; very high responsibility for the safety of others 53 % | 58 / 64 / 78 / 53 | % of answers | MO-US-ONET",
"us-tasks | United States, same group: listens to engines, looks at frames, talks with customers; connects test panels and measures ignition timing and generator output; takes engines apart and replaces pistons, rings, valves; repairs forks, gearboxes, brakes, drive chains; changes and balances tyres; fits accessories; finds electrical faults; beats out dents and welds cracks in frames | 9 | tasks | MO-US-ONET",
"us-emp | United States: 14,200 employees in 2025, expected to grow by 1 to 2 % by 2035; 1,400 openings a year | 14200 / 1--2 / 1400 | employees / % / openings | MO-US-ONET",
"us-free | United States, same group: a lot of freedom to determine tasks, priorities and goals 62 %; work with a group extremely important 50 % | 62 / 50 | % of answers | MO-US-ONET",
"us-ratio | United States, employees in 2025: 825,800 car mechanics (carme:us-emp) against 14,200 motorcycle mechanics (motom:us-emp) | 58 | to one | MO-US-ONET",
"in-iti | India, trade Mechanic Two and Three Wheeler: 1 year (1,200 hours and 150 in a workplace), tenth class with science and mathematics, from 14 years, 20 to a class | 1 / 20 | year / trainees | MO-IN-DGT",
"in-skills | India, same curriculum: engine taken apart and put together in the order of the manual; cylinder head, valves, piston, crankshaft; smoke, knocking and other noises; fuel tank; steering and suspension of three-wheelers; brakes, gearbox; gas fuel systems; electric two- and three-wheelers | 9 | skills | MO-IN-DGT",
"es-jobs | Spain, posts open to holders of the electromechanical title: mechanic of engines and their systems for cars and motorcycles, among others | 1 | post | MO-ES-EM",
]
