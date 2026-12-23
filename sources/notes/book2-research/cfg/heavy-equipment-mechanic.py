import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="heavy-equipment-mechanic"; prefix="hvyeq"; title="Heavy equipment mechanic"
intro="""Pay: agreement for farm, building and handling machinery, March 2026 (France); metal and engineering agreement, group F (Netherlands); metal agreement of the Madrid region, 2026 (Spain); construction agreement, metal trades, 2026 (Portugal); notice of a town in Goiás, 2026 (Brazil); public companies BEML and BHEL (India); sectoral minimum of Semarang for the hire of construction machines (Indonesia); Saudi class C; national wages of occupation 49-3042 (United States); legal minimum to the figure of the careers service (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('634D','skilled mechanics who maintain and repair equipment outside industry',"Mécanicien dépanneur (hors industrie); Mécanicien d'entretien (hors industrie, transport)")  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("f",(3146,3280,3348,3480,3651),"hvyeq:nl-place","group F assumed")
es=es_met([(6,6),(5,5),(4,4),(4,4)],"")
_p="veh:pt-con elec:pt-14"
pt=[(920,920,"month",14,2026,"S","minw:pt-rmmg elec:pt-14","The legal minimum of 2026 at entry, then the metal trades of the construction agreement; the classes for the years are assumed; 14 payments.","the legal minimum"),(940,940,"month",14,2026,"A",_p,"","third class"),(949,949,"month",14,2026,"A",_p,"","second class"),(983,983,"month",14,2026,"A",_p,"","first class")]
br=br_sma(prefix,R,4200,"a mechanic of light and heavy machines")
globals()["in"]=in_psu("",note="Two public engineering companies: BEML, which builds mining and construction machines (contract posts), and BHEL (artisans); basic pay with 59.1\\,\\% dearness allowance, 3\\,\\% more a year; private workshops pay less than this.")
id=id_veh(prefix,R,3721126,"veh:id-semh","Sectoral minimum wage of 2026 for the hire of construction machines in the city of Semarang, Central Java, at entry.")
sa=sa_w("c","a skilled worker, assumed")
us=("49-3042","mobile heavy equipment mechanics, except engines",46820,56970,65510,79270,94460)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=uk_ncs(prefix,R,42,44000,"HE-UK-NCS",("hvyeq:uk-hours","hvyeq:uk-hours"))
S=SS("VH-FR-SDLM","IP-NL-MT","IP-ES-MET","VH-PT-CON","VH-BR-SMA","IP-IN-BEML","IP-IN-BHEL","VH-ID-JT","VH-ES-MQ")+[
("HE-UK-NCS","National Careers Service, Construction plant mechanic","https://nationalcareers.service.gov.uk/job-profiles/construction-plant-mechanic"),
("HE-US-ONET","O*NET OnLine, Mobile Heavy Equipment Mechanics, Except Engines 49-3042.00","https://www.onetonline.org/link/details/49-3042.00"),
("HE-US-OPM","Office of Personnel Management, Job Grading Standard for Heavy Mobile Equipment Mechanic, 5803","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5800/fws5803.pdf"),
("HE-UK-HSET","Health and Safety Executive, safety alert FOD 2-2017, Track tensioning incident","https://www.hse.gov.uk/safetybulletins/track-tensioning.htm"),
("HE-UK-HSEP","Health and Safety Executive, Construction, mobile plant and machinery, questions and answers","https://www.hse.gov.uk/construction/faq-plant.htm"),
("HE-IN-DGT","DGT, India, Mechanic Mining Machinery, curriculum","https://dgt.gov.in/sites/default/files/2024-01/Mech.%20Mining%20Machinery_CTS2.0_NSQF-4.pdf"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: a heavy equipment mechanic placed in group F, one above the farm machinery technician, assumed by this book | F | group | IP-NL-MT",
"us-5803 | United States, federal standard, heavy mobile equipment mechanic: the repairer of grade 8 gets help with harder repairs; the mechanic of grade 10, the full level of the trade, finds faults in hydraulic and other main systems by eye, by ear and with test equipment, decides how much repair is needed, and works with little or no review; tanks, missile carriers, locomotives, dock and floating cranes belong to grade 11 | 8 / 10 / 11 | grades | HE-US-OPM",
"us-5803t | United States, same standard, test equipment named: engine analysers, dynamometers, exhaust analysers, injector testers, voltmeters, micrometers, calipers, dial indicators; parts fitted to set clearances: pistons, valves, bearings, gears, cylinders | 8 | instruments | HE-US-OPM",
"uk-hours | United Kingdom, construction plant mechanic: 40 to 44 hours a week, evenings or weekends, away from home; 26,000 for starters, 44,000 for experienced workers | 40--44 | hours a week | HE-UK-NCS",
"uk-route | United Kingdom, same page: apprenticeship of 2 to 3 years: construction equipment maintenance mechanic (level 2, some GCSEs), construction equipment maintenance technician or lift truck and powered access technician (level 3, usually 5 GCSEs including English and mathematics); a college course; or a direct application with experience of forklifts, lorries, buses, military vehicles or farm machines | 2--3 | years | HE-UK-NCS",
"uk-card | United Kingdom, same page: a construction skills card (CSCS) or an equal one is needed to train and work on a building site; a full driving licence is required | 2 | papers | HE-UK-NCS",
"uk-tasks | United Kingdom, same page: visits clients for routine work and breakdowns; finds problems with tools and digital equipment; services building machines, forklifts and heavy machinery; inspects engines, gearboxes, electrics and hydraulics; takes parts apart and puts them together; tests and safety checks before signing off; records | 7 | tasks | HE-UK-NCS",
"uk-place | United Kingdom, same page: building site or workshop; dirty, noisy, physically demanding; nights away from home are possible; protective clothing | 4 | conditions | HE-UK-NCS",
"uk-next | United Kingdom, same page: construction plant technician, technical services representative, supervisor or manager of a repair workshop, own service and repair business, training apprentices | 5 | moves | HE-UK-NCS",
"us-ctx | United States, mobile heavy equipment mechanics: protective equipment daily 100 %; hands busy almost all the time 88 %; indoors without climate control daily 80 %; contaminants daily 78 %; dangerous equipment daily 71 %; cramped positions daily 69 %; noise daily 62 %; telephone daily 62 %; very hot or cold daily 60 %; outdoors daily 55 % | 100 / 88 / 80 / 78 / 71 / 69 / 62 / 62 / 60 / 55 | % of answers | HE-US-ONET",
"us-resp | United States, same group: decides something every day 79 %; work in a team extremely important 57 %; consequence of an error extremely serious 43 % | 79 / 57 / 43 | % of answers | HE-US-ONET",
"us-tasks | United States, same group: replace worn parts; test after repair; operate machines to find defects; read manuals, blueprints and drawings; take machines apart with hoists; repair gearboxes and crawler heads; rewire; measure wear with micrometers; weld; fit bearings; keep the stock of parts; plan maintenance and keep service records | 12 | tasks | HE-US-ONET",
"us-emp | United States: 180,300 employees in 2025, expected to grow by 7 % or more by 2035; 15,000 openings a year | 180300 / 7 / 15000 | employees / % / openings | HE-US-ONET",
"uk-track | United Kingdom, safety alert of 2017: the tracks of a machine are tightened by pumping grease into a short cylinder with a hand gun; on a piling rig the grease nipple came off, the grease under high pressure was injected into the fitter, who died; parts that have come off under pressure must not be fitted or used again | 1 | case | HE-UK-HSET",
"uk-hitch | United Kingdom, quick hitches that change the bucket of an excavator: several fatal accidents in five years; most with semi-automatic hitches, which need a pin to lock them; without the pin the machine still works, but after a loss of power the bucket falls off | 1 | pin | HE-UK-HSEP",
"us-opmw | United States, same standard: tiring and awkward positions for long periods, on top of, under and inside machines; parts of up to 18 kilograms lifted without help, heavier ones with others or with hoists; draughts and loud noise inside, mud, snow and ice outside; cuts, burns, bruises, electric shock and falls | 18 | kg | HE-US-OPM",
"uk-trackr | United Kingdom, same alert: tension stays within the limits of the maker; a track that keeps losing tension is examined for the cause and not tightened more; only trained people tighten tracks, and each time is entered in the log of the machine; tracks are cleaned every day | 4 | rules | HE-UK-HSET",
"in-iti | India, trade Mechanic Mining Machinery: 2 years, 2,400 hours and 300 hours at work; tenth class with science and mathematics; from 14 years; 24 to a class | 2 / 2400 / 300 / 24 | years / hours / hours at work / trainees | HE-IN-DGT",
"in-cont | India, same curriculum: first year fitting to 0.2 mm, lathe work, pumps, engines, electricity; second year hydraulics, tyres, then operation and maintenance of hydraulic shovels, walking draglines, blast hole drills, bulldozers, wheel loaders, dumpers, motor graders and surface miners, and conveyor belts | 0.2 | mm | HE-IN-DGT",
]
