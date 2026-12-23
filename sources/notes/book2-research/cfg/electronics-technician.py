import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="electronics-technician"; prefix="eltech"; title="Electronics technician"
intro="""Pay: INSEE pay bands for 473C (France); metal agreements (Netherlands, Madrid region); electrical goods agreement (Portugal); INB (Brazil, technician in electronics); CSIR-CMERI, Technician (1), electronics mechanic, level 2 (India);
Jakarta minimum wage; Saudi class C; national wages of occupation 17-3023 (United States); ASHE 3112 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `ltec` (entry to Spanish higher titles)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("473C","technicians for production and quality control in electricity, electromechanics and electronics")
_n="indpay:nl-mt-e indpay:nl-mt-f eltech:nl-place"
nl=[(3002,3002,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, groups assumed, a step a year; 8\\,\\% holiday allowance on top.","group E"),
(3111,3154,"month",12,2026,"A",_n,"","group E"),(3480,3480,"month",12,2026,"A",_n,"","group F"),(3651,3651,"month",12,2026,"A",_n,"","group F, top step")]
es=es_met([(5,5),(4,4),(4,4),(3,3)],"eltech:es-place")
_p="indpay:pt-ani-to elec:pt-14 eltech:pt-place"
pt=[(1108,1108,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, operational technician; the steps follow the years of service; 14 payments.","first step"),
(1108,1223,"month",14,2026,"A",_p,"","first and second steps"),(1244,1244,"month",14,2026,"A",_p,"","years 5 and 6"),(1373,1373,"month",14,2026,"A",_p,"","over six years")]
br=br_inb("eltech",R,"a technician in electronics")
globals()["in"]=in_matrix(2,"eltech:in-cmeri","Technician (1), electronics mechanic, at the public research institute CSIR-CMERI, 2026: central pay matrix, level 2, with 63\\,\\% dearness allowance; house rent and transport allowances on top.")
id=id_min()
sa=sa_w("c","an assistant technician, assumed")
us=("17-3023","electrical and electronic engineering technologists and technicians",49510,61610,78190,97650,115700)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("3112","electrical and electronics technicians")
S=SS("IP-NL-MT","IP-ES-MET","IP-PT-ANI","IP-BR-INB","IP-IN-7CPC","IP-IN-PIB-DA")+[
("FR-CIDJ-ELN","CIDJ, Electronicien / Electronicienne","https://www.cidj.com/s-orienter/metiers/electronicien-electronicienne"),
("NL-KM-T4","KiesMBO, Technicus elektrotechnische industriële systemen en installaties","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/technische-installaties-en-systemen/technicus-elektrotechnische-industriele-systemen-en-installaties"),
("ES-RD1578","Real Decreto 1578/2011, Técnico Superior en Mantenimiento Electrónico","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19528"),
("BR-SENAI-ELE","SENAI São Paulo, Técnico em Eletroeletrônica","https://www.sp.senai.br/curso/tecnico-em-eletroeletronica/107748"),
("IN-DGT-EM","Directorate General of Training, curriculum of the Electronics Mechanic trade","https://www.dgt.gov.in/sites/default/files/2026-08/Electronics_Mechanic_CTS3.0_NSQF-4.pdf"),
("IN-CMERI-26","CSIR-Central Mechanical Engineering Research Institute, Advertisement No. 01/2026, Technician (1)","https://www.cmeri.res.in/sites/default/files/vacancy/Detail-Advt.No_.01_2026.pdf"),
("US-OPM-2604","Office of Personnel Management, federal wage system standard 2604, Electronics Mechanic, December 1997","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/2600/fws2604.pdf"),
("US-ONET-ELT","O*NET OnLine, Electrical and Electronic Engineering Technologists and Technicians 17-3023.00","https://www.onetonline.org/link/details/17-3023.00"),
("UK-NCS-ELT","National Careers Service, Electronics engineering technician","https://nationalcareers.service.gov.uk/job-profiles/electronics-engineering-technician"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: the electronics technician placed in group E, in group F from five years, assumed by this book | E / F | groups | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 5 on entry, 4 from two years, 3 at ten, assumed by this book | 5--3 | groups | IP-ES-MET",
"pt-place | Portugal, electrical goods agreement: the electronics technician placed among the operational technicians, without a trainee stage, assumed by this book | 1 | group | IP-PT-ANI",
"fr-jobs | France, electronics technicians by post: design office (draws the circuit, tests the model, may program the microprocessors); test (prototypes and products, vibration, tolerance; results go back to the design office); methods (new ways to produce, better and cheaper); maintenance (repairs circuit cards of computers, scanners, aircraft); home automation; sales | 6 | posts | FR-CIDJ-ELN",
"fr-qual | France, same page: initiative, curiosity, care for detail; makers of components and cards, cars, aircraft, consumer goods, subcontractors, defence, transport, engineering companies | 3 | qualities | FR-CIDJ-ELN",
"fr-study | France, same page: BTS, university diploma of technology (BUT) and vocational bachelor suit the technician, after a technological or vocational baccalaureate of the field; five years for engineers | 2--5 | years | FR-CIDJ-ELN",
"nl-km | Netherlands, technician for industrial electrical systems, mbo level 4, 3 to 4 years, work-based: drives, controls, much mathematics; wiring, setting and adjusting controls; entry with a vmbo or an mbo level 2 or 3 diploma; may go on to a university of applied sciences; 43 % passed in the last school year | 43 | % passed | NL-KM-T4",
"es-tsme | Spain, Técnico Superior en Mantenimiento Electrónico, 2,000 hours: keeps and repairs professional, industrial and consumer electronics and plans the maintenance; twelve jobs or more: radio and television, audio and video, broadcasting, home automation and security, local networks, industrial equipment | 2000 | hours | ES-RD1578",
"es-waste | Spain, same decree: European and national rules on waste will ask for ways to use parts and materials again | 1 | trend | ES-RD1578",
"br-senai | Brazil, SENAI São Paulo, technician in electro-electronics, 1,200 hours: projects, installation and maintenance of low-voltage systems, with connectivity and energy saving | 1200 | hours | BR-SENAI-ELE",
"in-dgt | India, ITI trade Electronics Mechanic (curriculum revised in August 2025): two years, 2,400 hours and 300 in a firm or project; 24 places a unit; entry after class 10 with science and mathematics | 2400 / 24 | hours / places | IN-DGT-EM",
"in-dgt2 | India, same trade: first year filing and drilling, oscilloscope, batteries, printed circuit boards, soldering, amplifiers and timers; second year tiny surface-mounted parts, computers, radio, sensors, robotics, optical fibre, power supplies, solar panels, mobile telephones and television sets | 2 | years | IN-DGT-EM",
"in-cmeri | India, CSIR-CMERI (public research institute for mechanical engineering), notice of 2026, Technician (1), electronics or instrument mechanic: level 2, 19,900 to 63,200, about 39,000 a month with allowances; 4 posts of 27; class 10 with 55 % of the marks and an ITI certificate; repairs circuits, makes boards, solders, wires, programs microcontrollers, field trials; at most 28 years old | 19900 / 4 | INR a month / posts | IN-CMERI-26",
"us-2604 | United States, federal standard, electronics mechanic: builds, installs, tests and repairs radio, radar, sonar, satellite, microwave, laser, navigation and similar equipment on the ground, in aircraft and on ships; grades 8, 10, 11 and 12 | 8--12 | grades | US-OPM-2604",
"us-2604-8 | United States, same standard, grade 8: routine work on circuit cards and chassis with automatic test equipment, voltmeter, oscilloscope, signal generator; removes and replaces parts others have found faulty; detailed instructions; solders with micro soldering units | 8 | grade | US-OPM-2604",
"us-2604-11 | United States, same standard, grade 11: whole systems of many linked parts, such as air traffic control radar, aircraft navigation, satellite links, a television studio; reads the pilots' reports of trouble | 11 | grade | US-OPM-2604",
"us-2604-cond | United States, same standard: well-lit, heated and ventilated rooms; sometimes in aircraft or ships, in high and narrow places, in heat, cold and bad weather; lifts items of up to 18 kilograms often; magnifying glasses and microscopes for tiny parts | 18 | kilograms | US-OPM-2604",
"us-ctx | United States, electrical and electronic engineering technicians: 40 hours a week 85 %; regular schedule 85 %; heated or cooled rooms every day 71 %; teamwork extremely important 69 %; error extremely serious 26 %; noise every day 22 %; hands in use more than half the time 36 % | 85 / 85 / 71 / 69 / 26 / 22 / 36 | % of answers | US-ONET-ELT",
"us-tasks | United States, same group: read wiring diagrams; assemble and test circuits; repair and change equipment; keep logs and records; check plans against rules | 5 | tasks | US-ONET-ELT",
"us-edu | United States, same group, asked of a new hire: associate degree 34 %, some college 21 %, high-school diploma 16 % | 34 / 21 / 16 | % of answers | US-ONET-ELT",
"us-emp | United States, same group: 96,900 employees in 2025; growth of 1 to 2 % to 2035; 8,100 openings a year | 96900 / 8100 | employees / openings | US-ONET-ELT",
"uk-ncs | United Kingdom, electronics engineering technician: 26,000 pounds for a starter, 42,000 with experience; may work evenings, weekends and bank holidays; in a plant, a laboratory or an office; may become project team leader, maintenance manager or electronics engineer | 26000--42000 | GBP a year | UK-NCS-ELT",
"uk-ncs2 | United Kingdom, same page, ways in: college course, T Level with 4 or 5 GCSEs at grades 9 to 4, apprenticeship as engineering technician (level 3) with 5 GCSEs, higher national diploma, the Army; computer drawing of printed circuit boards; calibrating instruments | 5 | GCSEs | UK-NCS-ELT",
]
