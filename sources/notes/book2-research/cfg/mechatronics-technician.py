import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="mechatronics-technician"; prefix="mectro"; title="Mechatronics and robotics technician"
intro="""Pay: metal agreements (France, Netherlands, Madrid region, Portugal) with placing assumed; INB (Brazil, technician in electromechanics); HAL (India, operators with a trade certificate, on tenure); Jakarta minimum wage; Saudi class D;
national wages of occupation 17-3024 (United States); ASHE 3113 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `mplan` (Spanish title), `autotec` (Dutch course), `indmaint` (Portuguese course, Postal Service)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('477B','installation and maintenance technicians for industrial equipment, outside computing','Technicien en automatisme (entretien, dépannage, industrie)')  # 2026-12-23: survey band (notes, Stint 11)
_n="indpay:nl-mt-f indpay:nl-mt-g mectro:nl-place"
nl=[(3146,3146,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, groups assumed, a step a year; 8\\,\\% holiday allowance and 14\\,\\% for shift work on top.","group F"),
(3280,3348,"month",12,2026,"A",_n,"","group F"),(3742,3742,"month",12,2026,"A",_n,"","group G"),(3889,3889,"month",12,2026,"A",_n,"","group G, top step")]
es=es_met([(5,4),(4,4),(4,3),(3,3)],"mectro:es-place")
pt=pt_aim([(8,8),(7,7),(6,6),(5,4)],"mectro:pt-place")
br=br_inb("mectro",R,"a technician in electromechanics")
globals()["in"]=grow3("mectro",R,"in",40502,"mectro:in-hal-m indpay:in-hal indpay:in-ida","India","INR a month","IP-IN-HAL",("month",12,2026),"Operator with a trade certificate, on tenure of at most four years at the public aircraft maker HAL: basic pay with dearness allowance and allowances.")
id=id_min()
sa=sa_w("d","the highest class of the scale, assumed")
us=("17-3024","electro-mechanical and mechatronics technologists and technicians",47840,59780,73900,88540,109890)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("3113","engineering technicians")
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-BR-INB","IP-IN-HAL")+[
("FR-CIDJ-MEC","CIDJ, Mécatronicien / Mécatronicienne","https://www.cidj.com/s-orienter/metiers/mecatronicien-mecatronicienne"),
("FR-INRS-ROB","INRS, Robots collaboratifs, ce qu'il faut retenir","https://www.inrs.fr/risques/robots-collaboratifs/ce-qu-il-faut-retenir.html"),
("NL-KM-MEC","KiesMBO, Eerste monteur mechatronica","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-mechatronica"),
("ES-RD1576","Real Decreto 1576/2011, Técnico Superior en Mecatrónica Industrial (as read for `mplan`)","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19351"),
("IN-DGT-MEC","Directorate General of Training, curriculum of the Technician Mechatronics trade","https://www.dgt.gov.in/sites/default/files/2024-01/Technician%20Mechatronics_CTS2.0_NSQF-4%20%281%29.pdf"),
("ID-POLMAN-ME","Politeknik Manufaktur Bandung, programmes of study","https://polman-bandung.ac.id/sarjana-terapan-teknologi-rekayasa-mekatronika/"),
("US-USPS-JOB","United States Postal Service, maintenance jobs","https://about.usps.com/careers/job-types/maintenance/"),
("US-USPS-CHS","United States Postal Service, South Carolina newsroom, electronic technicians in Charleston","https://about.usps.com/newsroom/local-releases/sc/2025/0305-postal-service-seeking-to-hire-maintenance-electronic-technicians-in-charleston-sc-area.htm"),
("US-APWU-26B","American Postal Workers Union, pay table from March 2026 (as read for `indmaint`)","https://apwu.org/wp-content/uploads/2026/03/APWU-Rates-Effective-March-07-2026_v2.pdf"),
("US-ONET-MEC","O*NET OnLine, Electro-Mechanical and Mechatronics Technologists and Technicians 17-3024.00","https://www.onetonline.org/link/details/17-3024.00"),
("UK-SE-1326","Skills England, ST1326, Mechatronics maintenance technician","https://skillsengland.education.gov.uk/apprenticeships/st1326"),
]
R+=[
"fr-place | France, national metalworking agreement: the mechatronics technician placed in classes 5 to 6 on entry, 6 to 7 from two years, 7 at five, 8 at ten, assumed by this book | 5--8 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: the mechatronics technician placed in group F, in group G from five years, assumed by this book | F / G | groups | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: groups 5 to 4 on entry, 4 from two years, 4 to 3 at five, 3 at ten, assumed by this book | 5--3 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: grade 8 on entry, 7 from two years, 6 at five, 5 to 4 at ten, assumed by this book | 8--4 | grades | IP-PT-AIM10",
"in-hal-m | India, derived: HAL operator with a trade certificate (C5), a month: 22,000 x (1 + 59.1 % dearness allowance + 25 % allowances) (indpay:in-hal, indpay:in-ida) | 40502 | INR a month | IP-IN-HAL",
"us-apwu | United States, Postal Service, basic pay a year from March 2026: grade 10 from 78,237 (step D) by 920 a step: 80,997 after three steps, 82,837 after five; grade 11 from 81,094 (step D) by 1,034 a step: 89,366 after eight steps, 93,502 at the top (P) | 78237--93502 | USD a year | US-APWU-26B",
"fr-def | France: mechatronics joins mechanics, electronics and computing; found in anti-lock brakes, automatic guided vehicles, washing machines, camera focus, drones, robots that work beside people, numerically controlled machines, medical devices, the armed forces | 3 | subjects | FR-CIDJ-MEC",
"fr-tech | France, same page: the technician finds the cause of faults; repairs and prevents them on systems of mechanical, hydraulic, pneumatic, electrical and electronic parts; installs, starts up, adjusts; orders parts and writes reports; the engineer designs new products on the computer and tests them in the laboratory | 5 | kinds of parts | FR-CIDJ-MEC",
"fr-where | France, same page: cars, aircraft and space, building, chemicals, energy equipment; on an industrial site, in an assembly shop, a design office, an after-sales service, the armed forces | 5 | places | FR-CIDJ-MEC",
"fr-study | France, same page: open to technicians from one or two years after the baccalaureate; five years for design posts; BTS in the design and building of automatic systems; BTS in naval mechatronics; vocational bachelor in mechatronics and robotics | 1--2 | years | FR-CIDJ-MEC",
"fr-inrs | France, robots that work beside people have moving parts (arm, gripper, tool, the piece they carry) that can crush or strike; also burns, poisoning, vibration, and strain of body and mind | 1 | group of hazards | FR-INRS-ROB",
"nl-km | Netherlands, first mechanic in mechatronics, mbo: 2 to 3 years, at school or four days of work and one of school a week; metal, electrical and control engineering; subjects electrical engineering, electronics, computing, hydraulics, compressed air; advises the designers; changing workplaces; a school may ask for mathematics or physics; 77 % passed in the last school year | 77 | % passed | NL-KM-MEC",
"es-tsm | Spain, Técnico Superior en Mecatrónica Industrial, 2,000 hours: plans and supervises the installation and maintenance of machinery and automated lines, tests and starts them up; jobs: team leader of fitters or of maintainers; foresees that electric drives slowly replace compressed air and hydraulics | 2000 | hours | ES-RD1576",
"in-dgt | India, ITI trade Technician Mechatronics: two years, 2,400 hours and 300 in a firm or project; entry after class 10 with science and mathematics; 24 places a unit | 2400 / 24 | hours / places | IN-DGT-MEC",
"in-dgt2 | India, same trade: first year fitting, drilling, turning, milling, grinding, then electricity, soldering, panel wiring, microcontrollers; second year numerically controlled machines, sensors, hydraulics, compressed air, robotics; a working model as a project, for example a pick-and-place system | 2 | years | IN-DGT-MEC",
"id-pol | Indonesia, state polytechnic for manufacturing in Bandung: a department for the automation of manufacturing and mechatronics, with an applied bachelor in mechatronics engineering technology | 1 | department | ID-POLMAN-ME",
"us-usps-et | United States, Postal Service, electronic technician: complex testing, diagnosis, maintenance, alignment, calibration and overhaul of hardware and software of mail machines, customer service and building equipment; finds and corrects malfunctions; training by the employer | 1 | post | US-USPS-JOB",
"us-usps-chs | United States, Postal Service, Charleston, March 2025: electronic technicians, age 18 or over, drug screening, criminal background check, citizenship or permanent residence, a test of maintenance knowledge (test 955) | 18 | years of age | US-USPS-CHS",
"us-tasks | United States, mechatronics technicians: test assemblies with oscilloscopes and voltmeters; install or program software in systems with microprocessors; read drawings; repair electrical, electronic and mechanical parts; solder and assemble | 5 | tasks | US-ONET-MEC",
"us-ctx | United States, same group: exactness extremely important 70 %; more than 40 hours a week 71 %; heated or cooled rooms every day 80 %; time pressure every day 49 %; constant contact with others 56 %; hands in use all the time 52 %; error extremely serious 44 %; very high responsibility for the safety of others 33 %; regular schedule 83 %; safety equipment every day 64 %; noise every day 36 % | 70 / 71 / 80 / 49 / 56 / 52 / 44 / 33 / 83 / 64 / 36 | % of answers | US-ONET-MEC",
"us-edu | United States, same group, asked of a new hire: certificate after high school 32 %, associate degree 30 %, bachelor 11 % | 32 / 30 / 11 | % of answers | US-ONET-MEC",
"us-emp | United States, same group: 15,700 employees in 2025; growth of 3 to 4 % to 2035; 1,400 openings a year | 15700 / 1400 | employees / openings | US-ONET-MEC",
"uk-app | England, apprenticeship mechatronics maintenance technician (ST1326), which replaced the electromechanical option of an older one at the end of 2025; employers who wrote it include an airport, makers of cars, engines, diggers and soft drinks, the Royal Mail and the armed forces | 1 | apprenticeship | UK-SE-1326",
]
