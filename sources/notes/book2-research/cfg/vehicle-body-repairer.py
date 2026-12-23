import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="vehicle-body-repairer"; prefix="vbody"; title="Vehicle body repairer"
intro="""Pay: INSEE unit 634A (France); agreement of the car and two-wheeler trade, job family of accident repair, February 2026 (Netherlands); vehicle workshops of Navarra, 2025 (Spain); construction agreement 2026, metal trades (Portugal); regional minimum of Paraná (Brazil); legal minimum of the automobile workshops of Puducherry (India); sectoral minimum of the city of Tangerang (Indonesia); Saudi class B; 49-3021 (United States); ASHE 5232 (United Kingdom). Shared rows used: `veh`, `indpay`, `indrt`, `elec`, `stappr`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("634A","Carrossiers d'automobiles qualifiés")
nl=nl_mvt(("C","D","E","E"),"")
es=es_nav("3321")
_p="veh:pt-con elec:pt-14"
pt=[(920,920,"month",14,2026,"S","minw:pt-rmmg elec:pt-14","The minimum wage at entry, then the metal trades in the agreement of the construction industry, 2026; no agreement for car workshops on the mainland was found; 14 payments.","the national minimum wage"),(940,940,"month",14,2026,"A",_p,"","third class"),(949,949,"month",14,2026,"A",_p,"","second class"),(983,983,"month",14,2026,"A",_p,"","first class")]
br=br_prs(prefix,R,2250.04,"indpay:br-pr-3","Regional minimum of the state of Paraná for industrial production workers, 2026; 13 payments.")
globals()["in"]=in_py(prefix,R,14796,14970,"assistant tinker","tinker")
id=id_veh(prefix,R,5777364.09,"veh:id-tang","Sectoral minimum wage of 2026 for bodywork and vehicle factories in the city of Tangerang, near Jakarta, taken for repair shops too.","VH-ID-BAN")
sa=sa_w("b","a craftsman, assumed")
us=("49-3021","automotive body and related repairers",36910,45750,54890,69200,87940)
uk=("5232","Vehicle body builders and repairers")
S=SS("VH-UK-ISO","VH-IN-PY","VH-ID-BAN","IP-BR-PR2")+[
("VB-UK-NCS","National Careers Service, Vehicle body repairer","https://nationalcareers.service.gov.uk/job-profiles/vehicle-body-repairer"),
("VB-US-ONET","O*NET OnLine, Automotive Body and Related Repairers 49-3021.00","https://www.onetonline.org/link/details/49-3021.00"),
("VB-NL-2","KiesMBO, Autoschadehersteller","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/autoschadehersteller"),
("VB-NL-3","KiesMBO, Eerste autoschadehersteller","https://kiesmbo.nl/opleidingen/mobiliteit-en-transport/carrosserie/eerste-autoschadehersteller"),
("VB-IN-DGT","DGT, India, Mechanic Auto Body Repair, curriculum","https://dgt.gov.in/sites/default/files/2025-01/Mech.%20Auto%20Body%20Repair_CTS2.0_NSQF-3.5.pdf"),
("VB-ES-CA","BOE, Real Decreto 176/2008, Técnico en Carrocería","https://www.boe.es/eli/es/rd/2008/02/08/176"),
]
R+=[
"uk-hours | United Kingdom, vehicle body repairer: 42 to 44 hours a week, evenings and weekends possible; 22,000 for starters, 40,000 for experienced workers | 42--44 | hours a week | VB-UK-NCS",
"uk-tasks | United Kingdom, same page: assess the damage and decide on the repair; take off damaged panels; smooth dents; fill small holes and rust; make panels and weld them in; match the colour; keep a record for the customer | 7 | tasks | VB-UK-NCS",
"uk-route | United Kingdom, same page: advanced apprenticeships for panel, paint and accident repair technicians, usually with 5 GCSEs including English and mathematics; college courses in body repair; or a direct application by a trained mechanic or sprayer | 3 | apprenticeships | VB-UK-NCS",
"uk-next | United Kingdom, same page: lead technician, supervisor or bodyshop manager, damage assessor for a workshop or an insurance company, own business, mobile repairs | 5 | moves | VB-UK-NCS",
"uk-near | United Kingdom, isocyanate paints: other people in bodyshops, such as maintenance staff, managers and those who work close to the spray booth, are sometimes affected as well | 1 | warning | VH-UK-ISO",
"us-ctx | United States, body repairers: contaminants daily 100 %; noise daily 84 %; hazardous conditions daily 81 %; protective equipment daily 88 %; more than 40 hours a week 66 %; bending or twisting almost always 52 %; time pressure daily 53 %; indoors without climate control daily 74 %; kneeling or crouching at least half of the time 81 %; hands always busy 95 % | 100 / 84 / 81 / 88 / 66 / 52 / 53 / 74 / 81 / 95 | % of answers | VB-US-ONET",
"us-tasks | United States, same group: read the damage report and the cost estimate; cut out damaged sections; pull frames straight on a hydraulic bench with chains or clamps; hold a block behind a dent and beat it out with a hammer; fill what cannot be beaten out; weld in new parts and grind the seams; prime and paint; test drive | 8 | tasks | VB-US-ONET",
"us-emp | United States: 163,200 employees in 2025, expected to grow by 3 to 4 % by 2035; 12,600 openings a year | 163200 / 3--4 / 12600 | employees / % / openings | VB-US-ONET",
"nl-2 | Netherlands, accident repairer, level 2: 1 to 2 years, at school or at work; taking parts off and on, beating out dents, welding, electronic systems; entry with the vmbo diploma of any track; 45 % of students passed in the last school year | 1--2 / 45 | years / % | VB-NL-2",
"nl-3 | Netherlands, first accident repairer, level 3: 2 to 3 years; also decides on the method of repair; entry with the vmbo diploma of the middle or upper track, or level 2 | 2--3 | years | VB-NL-3",
"nl-film | Netherlands, film of an apprentice in Honselersdijk: the damage comes in, parts are replaced or repaired, sprayed, and the car is handed over clean; the film of another shop names intake, taking apart, plate work, paint, and dents removed without spraying | 5 | steps | VB-NL-2",
"in-iti | India, trade Mechanic Auto Body Repair: 1 year, tenth class, from 14 years, 20 to a class; welding, plasma cutter, minor and structural damage, measuring systems, straightening the frame, plastic parts, doors and glass, windscreens glued in | 1 / 20 | year / trainees | VB-IN-DGT",
"in-alu | India, same curriculum: kinds of bodies, from the ladder frame to the body without a frame, and aluminium vehicles | 3 | kinds of construction | VB-IN-DGT",
"es-jobs | Spain, posts open to holders of the bodywork title: sheet-metal repairer and painter for cars, heavy vehicles, tractors, machines for farms, mines and building sites, and trains; fitter of windscreens and accessories | 3 | posts | VB-ES-CA",
"es-new | Spain, same decree, what will change in the trade: new alloys and composites that make vehicles lighter, new ways of joining parts, new treatments against rust, new effects in paint, equipment of higher precision, stricter quality checks for safety | 6 | changes | VB-ES-CA",
]
S+=[("UK-SE-0403","Skills England, apprenticeship standard Vehicle damage panel technician (version for delivery in December 2026)","https://skillsengland.education.gov.uk/apprenticeships/st0403-v1-3")]
R+=["uk-std | England, apprenticeship standard Vehicle damage panel technician, level 3: typical duration, without the assessment | 36 | months | UK-SE-0403"]
