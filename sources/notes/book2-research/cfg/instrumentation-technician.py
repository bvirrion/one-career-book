import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="instrumentation-technician"; prefix="instec"; title="Instrumentation technician"
intro="""Pay: metal agreements (France, Netherlands, Portugal) with placing assumed; chemical industry agreement (Spain); INB (Brazil, technician in instrumentation); Indian Oil (India, junior engineering assistant, instrumentation); Jakarta minimum wage; Saudi class D;
national wages of occupation 49-9012 (United States); ASHE 5224 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `stitdip`, `indmaint`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('477B','installation and maintenance technicians for industrial equipment, outside computing','Instrumentiste de raffinerie; Technicien en régulation')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("f",(3146,3280,3348,3480,3651),"instec:nl-place","group F")
_e="indpay:es-qui-3 indpay:es-qui-5 indpay:es-qui-def instec:es-place"
es=[(23561.31,26201.81,"year","",2026,"A",_e,"Agreement of the chemical industry, guaranteed yearly pay of 2026; the groups for the years are assumed; shift work is paid on top.","groups 3 to 4"),
(26201.81,26201.81,"year","",2026,"A",_e,"","group 4"),(26201.81,29856.97,"year","",2026,"A",_e,"","groups 4 to 5"),(29856.97,29856.97,"year","",2026,"A",_e,"","group 5")]
pt=pt_aim([(8,7),(7,6),(6,5),(5,5)],"instec:pt-place")
br=br_inb("instec",R,"a technician in instrumentation")
globals()["in"]=grow3("instec",R,"in",39775,"instec:in-iocl indpay:in-ida","India","INR a month","IN-IOCL-25",("month",12,2026),"Junior engineering assistant (instrumentation) in the refineries of the public company Indian Oil, notice of December 2025: basic pay with 59.1\\,\\% dearness allowance; housing and shift allowances on top.")
id=id_min()
sa=sa_w("d","the highest class of the scale, assumed")
us=("49-9012","control and valve installers and repairers",45910,54950,74340,97120,112500)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("5224","precision instrument makers and repairers")
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-QUI","IP-PT-AIM10","IP-BR-INB")+[
("FR-RNCP-35384","France compétences, BTS Contrôle industriel et régulation automatique, RNCP35384","https://www.francecompetences.fr/recherche/rncp/35384/"),
("FR-CIDJ-CIRA","CIDJ, BTS CIRA","https://www.cidj.com/s-orienter/diplomes/bts-cira-controle-industriel-et-regulation-automatique"),
("NL-KM-EI","KiesMBO, Eerste monteur service en onderhoud elektrotechniek en instrumentatie","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/eerste-monteur-service-en-onderhoud-elektrotechniek-en-instrumentatie"),
("ES-RD1581","Real Decreto 1581/2011, Técnico Superior en Automatización y Robótica Industrial","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19530"),
("BR-SENAI-INS","SENAI São Paulo, Técnico em Instrumentação Industrial","https://www.sp.senai.br/curso/tecnico-em-instrumentacao-industrial/98279"),
("IN-DGT-INS","Directorate General of Training, curriculum of the Instrument Mechanic trade","https://www.dgt.gov.in/sites/default/files/2024-01/Instrument%20Mechanic_CTS2.0_NSQF-4.pdf"),
("IN-IOCL-25","Indian Oil, Refineries Division, recruitment of non-executive personnel, 20 December 2025","https://iocl.com/admin/img/UploadedFiles/LatestJobOpening/Files/e25f411f0ba24be8ae6c62f038050cc2.pdf"),
("US-OPM-3359","Office of Personnel Management, federal wage system standard 3359, Instrument Mechanic, March 1995","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3300/fws3359.pdf"),
("US-ONET-CV","O*NET OnLine, Control and Valve Installers and Repairers 49-9012.00","https://www.onetonline.org/link/details/49-9012.00"),
("UK-HSE-BF","Health and Safety Executive, Safety alert to operators of oil and fuel storage sites, after the Buncefield fire","https://www.hse.gov.uk/safetybulletins/comah-large-tanks.htm"),
("UK-SE-1426","Skills England, ST1426, Engineering maintenance technician, level 3 (as read for `indmaint`)","https://skillsengland.education.gov.uk/apprenticeships/st1426"),
]
R+=[
"fr-place | France, national metalworking agreement: the instrumentation technician placed in class 5 on entry, 6 from two years, 6 to 7 at five, 7 to 8 at ten, assumed by this book | 5--8 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: the instrumentation technician placed in group F, assumed by this book | F | group | IP-NL-MT",
"es-place | Spain, chemical industry agreement: groups 3 to 4 on entry, 4 from two years, 4 to 5 at five, 5 at ten, assumed by this book | 3--5 | groups | IP-ES-QUI",
"pt-place | Portugal, metalworking agreement: grades 8 to 7 on entry, 7 to 6 from two years, 6 to 5 at five, 5 at ten, assumed by this book | 8--5 | grades | IP-PT-AIM10",
"fr-def | France, control means keeping a physical quantity at a wished value, the set point, by acting on another quantity, in spite of what disturbs it | 1 | definition | FR-RNCP-35384",
"fr-act | France, BTS CIRA: draws up the diagrams of the control loops and the list of instruments; programs and starts up the control system; prepares and does the maintenance of the instruments; analyses faults; looks for savings and new technology; weighs risks for health, safety and the environment; careful, analytical, in contact with users and customers | 6 | activities | FR-RNCP-35384",
"fr-sect | France, same diploma, industries: chemicals, oil and gas, medicines, cosmetics, food, paper, plastics, metal, cars and aircraft, energy, water, waste | 11 | industries | FR-RNCP-35384",
"fr-why | France, same diploma: new rules on emissions to air, water and soil give instrumentation new tasks; saving energy and intelligent networks as well | 3 | reasons | FR-RNCP-35384",
"fr-cidj | France, BTS CIRA: 1,122 hours in the first year and 1,088 in the second, 32 to 33 hours a week; work placement of twelve to sixteen weeks; also by apprenticeship; applicants with the vocational baccalaureate in electricity or chemical processes may apply; may go on to a vocational bachelor; jobs in nuclear, energy, chemicals, food, aircraft, shipyards, railways | 2 | years | FR-CIDJ-CIRA",
"nl-km | Netherlands, first mechanic for service and maintenance in electrical engineering and instrumentation, mbo: 2 to 3 years, school or work-based; measuring instruments, tools, safety, planning a job alone; entry with a vmbo or an mbo level 2 diploma; 70 % passed in the last school year | 70 | % passed | NL-KM-EI",
"es-auto | Spain, Técnico Superior en Automatización y Robótica Industrial: 2,000 hours, higher level; projects, assembly and maintenance of automatic installations that measure, regulate and control processes; a designer of measuring and regulating systems is among its jobs | 2000 | hours | ES-RD1581",
"br-senai | Brazil, SENAI São Paulo, technician in industrial instrumentation: 1,200 hours; installs, maintains and designs systems of instrumentation, control of continuous processes, automation and industrial networks | 1200 | hours | BR-SENAI-INS",
"in-dgt | India, ITI trade Instrument Mechanic: two years, 2,400 hours and 300 in a firm or project; entry after class 10 with science and mathematics; 24 places a unit | 2400 / 24 | hours / places | IN-DGT-INS",
"in-dgt2 | India, same trade, second year: pressure gauges and transmitters, dead weight tester; flow meters; level; temperature with thermocouples and resistance sensors in an oil bath; humidity, acidity, oxygen; control valves; PID controllers, programmable controllers, HART devices, distributed control systems | 7 | quantities measured | IN-DGT-INS",
"in-iocl | India, Indian Oil refineries, notice of 20 December 2025: Junior Engineering Assistant-IV (Instrumentation), scale 25,000 to 1,05,000 a month plus industrial dearness allowance, housing and other allowances; diploma in instrumentation or a neighbouring subject with 50 % of the marks; operations in shifts; derived: 25,000 x 1.591 = 39,775 | 25000--105000 | INR a month | IN-IOCL-25",
"us-3359 | United States, federal standard, instrument mechanic: installs, aligns, repairs, tests and calibrates instruments with electric, mechanical, pneumatic, hydraulic or electronic parts; grades 8, 10 and 11 | 8 / 10 / 11 | grades | US-OPM-3359",
"us-3359-10 | United States, same standard: grade 8 does standard repairs on simple devices; grade 10 finds faults in instruments with several linked parts, for pressure, temperature, weight, speed, voltage; simulates working conditions; works from manuals and diagrams | 10 | grade | US-OPM-3359",
"us-3359-11 | United States, same standard, grade 11: the most difficult faults; manuals may be vague or incomplete, so the mechanic develops new ways to test and repair, and may make custom parts | 11 | grade | US-OPM-3359",
"us-3359-cond | United States, same standard: often seated for long periods, light and heated workshops, sometimes clean rooms with special garments; items of up to 18 kilograms lifted often; fumes of solvents, electric shock, burns from solder, cuts | 18 | kilograms | US-OPM-3359",
"us-tasks | United States, control and valve installers and repairers: calibrate meters, gauges and regulators for pressure, temperature, flow and level; test valves for leaks; take apart and repair regulators; test electric meters and relays; grease; record results | 6 | tasks | US-ONET-CV",
"us-ctx | United States, same group: safety equipment every day 97 %; outdoors in all weather every day 74 %; in a vehicle every day 68 %; hazardous conditions every day 56 %; noise every day 54 %; error extremely serious 53 %; exactness extremely important 51 %; teamwork extremely important 58 %; time pressure every day 45 %; 40 hours a week 61 %, more 39 % | 97 / 74 / 68 / 56 / 54 / 53 / 51 / 58 / 45 / 61 / 39 | % of answers | US-ONET-CV",
"us-edu | United States, same group, asked of a new hire: high-school diploma 47 %, certificate after it 42 % | 47 / 42 | % of answers | US-ONET-CV",
"us-emp | United States, same group: 50,400 employees in 2025; growth of 3 to 4 % to 2035; 3,600 openings a year | 50400 / 3600 | employees / openings | US-ONET-CV",
"uk-bf | United Kingdom, safety alert after the explosion and fire at the Buncefield oil depot on 11 December 2005: a level switch is tested by raising a lever; if the lever is not put back and locked with its padlock, the switch may not work although it seemed to in the test | 1 | alert | UK-HSE-BF",
"uk-app | England, apprenticeship engineering maintenance technician, level 3: one of the three fields is control and instrumentation | 3 | fields | UK-SE-1426",
]
