import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="vehicle-electrician"; prefix="vehel"; title="Vehicle electrician"
intro="""Pay: agreement of the car trade signed in October 2026, steps of the electricians (France); agreement of the car and two-wheeler trade, February 2026, one group higher than car mechanics after the first years (Netherlands); Madrid metal agreement 2026 (Spain); road haulage agreement 2026 (Portugal); notice of a town in Goiás, 2026 (Brazil); legal minimum of the automobile workshops of Puducherry (India); minimum wage of Jakarta (Indonesia); Saudi class C; 49-2096 (United States); legal minimum to the figure of the careers service (United Kingdom). Shared rows used: `veh`, `minw`, `indpay`, `indrt`, `elec`, `stappr`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('634C','skilled mechanics who maintain and repair motor vehicles',"Mécanicien réparateur automobile. The car electricians have their own unit (633C, Electricien automobile), with one usable band, 30 000 to 34 999 euros for all ages, the same as that of the mechanics; the mechanics' bands by age therefore stand for them")  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mvt(("D","E","F","G"),"")
es=es_nav("3321",True)  # 2026-12-23: one Spanish agreement for chapters 60 to 67
pt=pt_ant(((925,925,"trainee, second year"),(939,939,"electrician, level 1"),(958.30,958.30,"electrician, level 2"),(972.95,972.95,"principal craftsman")))
br=br_sma(prefix,R,4200,"a vehicle electrician")
globals()["in"]=in_py(prefix,R,14796,14970,"assistant electrician","electrician")
id=id_veh(prefix,R,3701709,"veh:id-sem","Minimum wage of 2026 of the city of Semarang, Central Java, at entry, as for the car mechanic.")
sa=sa_w("c","a skilled worker, assumed")
us=("49-2096","electronic equipment installers and repairers, motor vehicles",35590,43310,48420,58500,70170)
uk=uk_ncs(prefix,R,42,38000,"VE-UK-NCS",("vehel:uk-hours","vehel:uk-hours"))
S=SS("VH-FR-RNQ","VH-IN-PY","VH-BR-SMA","VH-ID-JT")+[
("VE-UK-NCS","National Careers Service, Auto electrician","https://nationalcareers.service.gov.uk/job-profiles/auto-electrician"),
("VE-US-ONET","O*NET OnLine, Electronic Equipment Installers and Repairers, Motor Vehicles 49-2096.00","https://www.onetonline.org/link/details/49-2096.00"),
("VE-IN-AEE","DGT, India, Mechanic Auto Electrical and Electronics, curriculum","https://dgt.gov.in/sites/default/files/2023-12/Mech.%20Auto%20Electrical%20Electronics_CTS2.0_NSQF-3.pdf"),
("VE-IN-EV","DGT, India, Mechanic Electric Vehicle, curriculum","https://dgt.gov.in/sites/default/files/2024-01/Mechanic%20Electric%20Vehicle_CTS2.0_NSQF-4.pdf"),
("VE-FR-BAT","France compétences, RNCP42075, Technicien des batteries de véhicules électriques et hybrides","https://www.francecompetences.fr/recherche/rncp/42075/"),
("VE-FR-RS","France compétences, RS7641, plan de diagnostic d'une chaîne de traction d'un véhicule électrique","https://www.francecompetences.fr/recherche/rs/7641/"),
("VE-ES-EM","BOE, Real Decreto 453/2010, Técnico en Electromecánica de Vehículos Automóviles","https://www.boe.es/eli/es/rd/2010/04/16/453"),
]
R+=[
"uk-hours | United Kingdom, auto electrician: 23,000 for starters, 38,000 for experienced workers; 40 to 44 hours a week between 8am and 6pm | 40--44 | hours a week | VE-UK-NCS",
"uk-tasks | United Kingdom, same page: readings from the engine's control unit with a laptop; test wiring; find and mend faults; use the makers' circuit diagrams; fit new parts; work on hybrid and electric systems; fill in repair sheets | 7 | tasks | VE-UK-NCS",
"uk-route | United Kingdom, same page: an advanced apprenticeship of around 3 years, usually with 5 GCSEs including English and mathematics; a vehicle course with auto electrics; or a direct application by an experienced mechanic | 3 | years | VE-UK-NCS",
"fr-rnq9 | France, list of posts of the car trade 2026: specialist electrician step 6, technician for vehicle electrics and electronics step 9, with 10 and 11 for added tasks | 6--9 | step | VH-FR-RNQ",
"uk-trim | United Kingdom, same page, two apprenticeships named: service and maintenance technician; vehicle damage, mechanical, electrical and trim technician | 2 | apprenticeships | VE-UK-NCS",
"uk-next | United Kingdom, same page: workshop controller or manager, automotive or motorsport engineer, trainer, own business | 5 | moves | VE-UK-NCS",
"us-ctx | United States, installers and repairers of vehicle electronics: exactness extremely important 75 %; time pressure daily 63 %; more than 40 hours a week 75 %; noise daily 73 %; cramped positions daily 45 %; contaminants daily 58 %; indoors without climate control daily 69 %; small cuts and burns daily 41 % | 75 / 63 / 75 / 73 / 45 / 58 / 69 / 41 | % of answers | VE-US-ONET",
"us-tasks | United States, same group: install stereos, navigation, communication and security systems; test with oscilloscope and voltmeter; ask customers about the fault; splice and solder wires; run cables; take out seats, carpets and door linings and put them back; drill and cut openings; record results | 8 | tasks | VE-US-ONET",
"us-emp | United States, same group: 8,600 employees in 2025, expected to decline by 2035; about 400 openings a year | 8600 / 400 | employees / openings | VE-US-ONET",
"in-aee | India, trade Mechanic Auto Electrical and Electronics: 1 year, 1,200 hours and 150 at work; tenth class; from 14 years; 20 to a class; wiring, joints, ignition, battery, power steering module, anti-lock brakes, comfort systems, engine sensors, air conditioning, lights | 1 / 1200 / 150 / 20 | year / hours / hours / trainees | VE-IN-AEE",
"in-ev | India, trade Mechanic Electric Vehicle: 2 years, tenth class, 24 to a class; second year motor and its controller, battery pack and its management system, chargers, regenerative braking, control units and their protocols, fault finding | 2 / 24 | years / trainees | VE-IN-EV",
"in-evb | India, same curriculum: trainees map how full a battery is while it charges and discharges, learn to handle, store and dispose of high-voltage batteries, and work through what to do when a charger does not answer | 3 | exercises | VE-IN-EV",
"fr-bat | France, technician for the batteries of electric and hybrid vehicles, two options: maintenance, or taking apart and recycling | 2 | options | VE-FR-BAT",
"fr-rs | France, separate certificate in planning the diagnosis of the drive of an electric vehicle | 1 | certificate | VE-FR-RS",
"es-uc | Spain, units on electrics in the vehicle title: charging and starting systems, auxiliary circuits, safety and comfort systems | 3 | units | VE-ES-EM",
]
