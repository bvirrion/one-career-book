import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="industrial-maintenance-technician"; prefix="indmaint"; title="Industrial maintenance technician"
intro="""Pay: INSEE pay bands for 477B (France); metal agreements (Netherlands, Madrid region); electrical goods agreement (Portugal, operational technician); Nuclep (Brazil, whose class IX names maintenance); BHEL artisan scale (India);
Jakarta minimum wage; Saudi class B; national wages of occupation 49-9041 (United States); ASHE 5223 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `mplan`, `bls`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("477B","installation and maintenance technicians for industrial equipment, outside computing")
nl=nl_mt("e",(3002,3111,3154,3263,3411),"indmaint:nl-place","group E")
es=es_met([(6,6),(5,5),(5,4),(4,4)],"indmaint:es-place")
_p="indpay:pt-ani-to elec:pt-14 indmaint:pt-place"
pt=[(960,1108,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, operational technician; the steps follow the years of service; 14 payments.","trainee to first step"),
(1108,1223,"month",14,2026,"A",_p,"","first and second steps"),(1244,1244,"month",14,2026,"A",_p,"","years 5 and 6"),(1373,1373,"month",14,2026,"A",_p,"","over six years")]
br=br_nuc(("A","E","G","I"),"indmaint:br-place mplan:br-nuc")
globals()["in"]=in_bhel("indmaint:in-place")
id=id_min()
sa=sa_w("b","a skilled trade, assumed")
_u="indmaint:us-apwu indmaint:us-steps indmaint:us-grades indmaint:us-place"
us=("49-9041","industrial machinery mechanics",46120,55010,64520,78780,95170)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("5223","metal working production and maintenance fitters")
S=SS("IP-NL-MT","IP-ES-MET","IP-PT-ANI","IP-BR-NUCP","IP-IN-BHEL")+[
("FR-CIDJ-MAINT","CIDJ, Technicien / Technicienne de maintenance industrielle","https://www.cidj.com/s-orienter/metiers/technicien-technicienne-de-maintenance-industrielle"),
("FR-CIDJ-EMEC","CIDJ, Electromécanicien / Electromécanicienne","https://www.cidj.com/s-orienter/metiers/electromecanicien-electromecanicienne"),
("FR-RNCP-42746","France compétences, BTS Maintenance des systèmes, RNCP42746","https://www.francecompetences.fr/recherche/rncp/42746/"),
("NL-KM-SOW","KiesMBO, Eerste monteur service en onderhoud werktuigbouw","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-service-en-onderhoud-werktuigbouw"),
("ES-RD1589","Real Decreto 1589/2011, Técnico en Mantenimiento Electromecánico","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19538"),
("PT-ATEC-MI","ATEC, Curso de Técnico/a de Manutenção Industrial -- Mecatrónica","https://www.atec.pt/cursos-formacao-profissional/curso-de-tecnico-a-de-manutencao-industrial-mecatronica.html"),
("BR-SENAI-MMI","SENAI São Paulo, Técnico em Manutenção de Máquinas Industriais","https://www.sp.senai.br/curso/tecnico-em-manutencao-de-maquinas-industriais/109568"),
("IN-DGT-FIT","Directorate General of Training, curriculum of the Fitter trade","https://www.dgt.gov.in/sites/default/files/2026-08/Fitter_CTS3.0_NSQF-4.pdf"),
("US-OPM-5350","Office of Personnel Management, federal wage system standard 5350, Production Machinery Mechanic, November 1980","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/5300/fws5350.pdf"),
("US-ONET-IMM","O*NET OnLine, Industrial Machinery Mechanics 49-9041.00","https://www.onetonline.org/link/details/49-9041.00"),
("US-USPS-MNT","United States Postal Service, Careers, Maintenance","https://about.usps.com/careers/job-types/maintenance/"),
("US-USPS-PIT","United States Postal Service, Maintenance mechanics needed, Pittsburgh, 9 March 2026","https://about.usps.com/newsroom/local-releases/pa/2026/0309-maintenance-mechanics-needed.htm"),
("US-USPS-PB","United States Postal Service, Postal Bulletin 22397, September 2014, Handbook EL-304 revision","https://about.usps.com/postal-bulletin/2014/pb22397/html/updt_003.htm"),
("US-APWU-26","American Postal Workers Union, pay rates from 7 March 2026","https://apwu.org/wp-content/uploads/2026/03/APWU-Rates-Effective-March-07-2026_v2.pdf"),
("US-APWU-MNT","American Postal Workers Union, career maintenance craft, rights and benefits, September 2025","https://apwu.org/wp-content/uploads/2025/08/Career-Maintenance-Craft-Rights-and-Benefits-Flier-Rev.-Sept-2025.pdf"),
("UK-NCS-EMT","National Careers Service, Engineering maintenance technician","https://nationalcareers.service.gov.uk/job-profiles/engineering-maintenance-technician"),
("UK-SE-1426","Skills England, ST1426, Engineering maintenance technician, level 3","https://skillsengland.education.gov.uk/apprenticeships/st1426"),
("EU-OSHWIKI-M","European Agency for Safety and Health at Work, OSHwiki, Why is maintenance a high-risk activity?","https://oshwiki.osha.europa.eu/en/themes/why-maintenance-high-risk-activity"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: a maintenance mechanic with an mbo diploma placed in group E, assumed by this book | E | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 6 on entry, 5 from two years, 5 to 4 at five, 4 at ten, assumed by this book | 6--4 | groups | IP-ES-MET",
"pt-place | Portugal, electrical goods agreement: the maintenance technician of a factory placed among the operational technicians, assumed by this book | 1 | group | IP-PT-ANI",
"br-place | Brazil, Nuclep: the maintenance technician placed in category A without experience, E at two years, G at five, I at ten; only class IX (I) names mechanical and electrical maintenance; placing assumed by this book | A / E / G / I | categories | IP-BR-NUCP",
"in-place | India: the maintenance fitter is paid on the BHEL artisan scale, assumed by this book | 1 | scale | IP-IN-BHEL",
"fr-prev | France: preventive maintenance: settings and working of the machines checked, levels, greasing, worn parts changed; after a breakdown: fault found, diagnosis, repair or change of the part, new settings or changes in the program, checks and tests before the machine runs again | 2 | kinds | FR-CIDJ-MAINT",
"fr-rec | France: each job is written into the maintenance software (GMAO); advice on safety, performance and new machines; may train the users of the machines; sometimes works at a distance | 4 | tasks | FR-CIDJ-MAINT",
"fr-field | France: automation, hydraulics, compressed air, electricity, mechanics; a wider field than the electromechanic's; careful and quick to react, thoughtful, methodical, with a sense of safety and teamwork | 5 | fields | FR-CIDJ-MAINT",
"fr-where | France: food, mechanical, aircraft, pharmaceutical, metal, electrical and nuclear industry, transport and logistics, water and waste; on the site, in a maintenance company or at the maker of the machines (after-sales service) | 3 | kinds of employer | FR-CIDJ-MAINT",
"fr-shift | France: in some factories maintenance follows production, with two or three shifts of eight hours | 2--3 | shifts | FR-CIDJ-MAINT",
"fr-route | France: CAP or vocational baccalaureate with experience opens the job; those with two or three years after the baccalaureate are preferred | 2--3 | years | FR-CIDJ-MAINT",
"fr-emec | France, electromechanic: compressors, industrial robots, pumps, motors, transformers; hours may be shifted, with on-call duty; authorisations are compulsory for work on certain equipment | 5 | kinds of machines | FR-CIDJ-EMEC",
"fr-emec-up | France, same page: may become project officer for electromechanical works, team leader, head of maintenance | 3 | posts | FR-CIDJ-EMEC",
"fr-ms | France, BTS Maintenance des systèmes: four options: production systems; energy and fluid systems; wind turbines; lifts | 4 | options | FR-RNCP-42746",
"nl-km | Netherlands, first mechanic for service and maintenance in mechanical engineering, mbo: 2 to 3 years, at school (bol) or four days of work and one of school a week, usually with a contract and pay (bbl); entry with a vmbo diploma, an mbo level 2 diploma, or the move up from year 3 of havo or vwo; opens level 4 | 2--3 | years | NL-KM-SOW",
"nl-km-stat | Netherlands, same course: petrol pumps and cranes are named as examples; measuring instruments, inspections, taking apart, mounting and repairing, dealing with customers; changing shifts and places; 70 % of the students passed in the last school year; the students' mark 7.1 | 70 | % passed | NL-KM-SOW",
"es-tme | Spain, Técnico en Mantenimiento Electromecánico: 2,000 hours, intermediate level; assembles and maintains industrial machinery and automated production lines; diagnoses faults, repairs, puts back into service with safety tests, fills in the documents, also draws up a budget | 2000 | hours | ES-RD1589",
"es-tme-jobs | Spain, same title, jobs listed: maintenance mechanic, industrial fitter, fitter of electrical equipment, fitter of electronic equipment, maintainer of an automated line, fitter of capital goods, fitter of pneumatic and hydraulic automation | 7 | jobs | ES-RD1589",
"pt-atec | Portugal, ATEC, technician of industrial maintenance, mechatronics: three years, with the 12th-year diploma and a level 4 certificate; after the 9th year; free of charge; a compulsory placement in a partner firm, on the firm's hours; may go on to level 5 or higher education; runs only with enough trainees and funding | 3 | years | PT-ATEC-MI",
"br-senai | Brazil, SENAI São Paulo, technician in the maintenance of industrial machines: 1,200 hours; keeps the mechanics of machines and installations working, coordinates maintenance, raises the reliability of production | 1200 | hours | BR-SENAI-MMI",
"in-fit | India, ITI trade Fitter: two years, 2,400 hours; entry after class 10 with science and mathematics, from the age of 14; 20 places a unit; one of the most popular courses; bench work and drilling, lathe work, hydraulic and pneumatic circuits, repair and maintenance of machines such as lathes, day-to-day preventive maintenance | 2400 | hours | IN-DGT-FIT",
"us-5350 | United States, federal standard, production machinery mechanic: installs, repairs and tests machine tools; grades 8, 10 and 11; parts aligned to 0.0002 inch at grade 10; parts up to 45 pounds handled often at grade 8; cramped positions under and over the machine, cuts and bruises, noise and vibration | 0.0002 | inch | US-OPM-5350",
"us-5350-11 | United States, same standard, grade 11: one sign may come from many possible causes; the mechanic must see an electrical or electronic fault through the mechanical, hydraulic or pneumatic parts, finds the trouble alone, plans the work, tests and adjusts | 11 | grade | US-OPM-5350",
"us-tasks | United States, industrial machinery mechanics: repair or keep in working order production machinery; replace broken parts; clean, grease, adjust; take machines apart and put them together again; look for breakage and wear | 6 | tasks | US-ONET-IMM",
"us-ctx | United States, same group: safety equipment every day 87 %; noise every day 43 %; dirt or contaminants every day 44 %; hazardous equipment every day 54 %; small burns, cuts or stings every day 46 %; high places once a week or more often, but not daily 45 %; cramped space the same 42 %; standing almost all the time 40 %; hands in use almost all the time 71 % | 87 / 43 / 44 / 54 / 46 / 45 / 42 / 40 / 71 | % of answers | US-ONET-IMM",
"us-ctx2 | United States, same group: teamwork extremely important 54 %; more than 40 hours a week 47 %, 40 hours 53 %; regular schedule 76 %; time pressure once a week 49 %, every day 22 %; error not serious at all 37 %, serious 29 % | 54 / 47 / 53 / 76 / 49 / 22 / 37 / 29 | % of answers | US-ONET-IMM",
"us-edu | United States, same group, asked of a new hire: certificate after high school 47 %, high-school diploma 39 %, associate degree 14 % | 47 / 39 / 14 | % of answers | US-ONET-IMM",
"us-emp | United States, same group: 446,900 employees in 2025; growth of 7 % or more to 2035; 44,400 openings a year | 446900 / 44400 | employees / openings | US-ONET-IMM",
"us-usps | United States, Postal Service: machines sort up to 56,000 packages an hour; the mechanic for mail processing equipment (MPE) troubleshoots, inspects, sets standards for maintenance; needs thorough knowledge of mechanical, electrical and electronic mechanisms; the maintenance mechanic does semi-skilled work on machines and buildings, plumbing and heating too | 56000 | packages an hour | US-USPS-MNT",
"us-usps-pit | United States, Postal Service, Pittsburgh, March 2026: maintenance mechanics start at 59,559 dollars; age 18, drug screening and background check; weekends and holidays; bearings, chains, motors, belts; helps skilled colleagues to take machines apart; free training for other posts | 59559 | USD a year | US-USPS-PIT",
"us-grades | United States, Postal Service: maintenance mechanic grades 6 and 7, mechanic for mail processing equipment grade 9, electronic technician grades 10 and 11 | 6--11 | grades | US-USPS-PB",
"us-apwu | United States, Postal Service, basic pay a year from March 2026: grade 7 from 59,808 through 60,812, 61,816, 62,820 to 63,824 in the fifth step; grade 9 from 74,422 (step D), 76,744 (G), to 83,710 (P, top) | 59808--83710 | USD a year | US-APWU-26",
"us-steps | United States, Postal Service: steps every 36 weeks in grades 5 to 7 and every 30 weeks in grades 9 to 11; overtime one and a half times the pay; 104 hours of leave a year in the first three years; a test for higher-paid posts is open at once | 30--36 | weeks | US-APWU-MNT",
"uk-ncs | United Kingdom, engineering maintenance technician: 27,000 pounds for a starter to 48,000 with experience; 40 to 42 hours; service schedules, motors, gearboxes and pumps, control panels, faults and parts, job reports, risk assessments, stock and records | 27000--48000 | GBP a year | UK-NCS-EMT",
"uk-ncs-in | United Kingdom, same page: college, T Level in maintenance, apprenticeship, degree course; usually 4 or 5 GCSEs at grades 9 to 4 with English and mathematics for a T Level; factory, building site or plant | 4--5 | GCSEs | UK-NCS-EMT",
"uk-app | England, apprenticeship engineering maintenance technician, level 3, open since 23 June 2025, in one field: mechanical, electrical, or control and instrumentation (ST1443 joins two of them) | 3 | level | UK-SE-1426",
"eu-risk | Europe, 2006: around 10 to 15 % of all fatal accidents at work in several countries were linked to maintenance; in a study of 93 accidents 76 % happened on a running machine or one that started again, and 41 % lacked the normal protection | 76 / 41 | % of accidents | EU-OSHWIKI-M",
"eu-expo | Europe, same page: maintenance staff in Spain are more exposed to noise, vibration, heat in summer (44 % against 19 %) and cold in winter (44 % against 17 %) than other workers; work close to a running process, unusual tasks, time pressure after a breakdown; maintenance is among the functions most often given to outside firms | 44 / 44 | % of workers | EU-OSHWIKI-M",
]
