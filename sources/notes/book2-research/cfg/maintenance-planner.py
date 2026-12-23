import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="maintenance-planner"; prefix="mplan"; title="Maintenance planner"
intro="""Pay: national wages of the wide group 43-5061, one step higher (United States); Nuclep (whose scale names the planning of maintenance); metal agreements of France, the Netherlands, the Madrid region and
Portugal (technician for planning and production); Cochin Shipyard (junior technical assistant); ASHE 3116. The years count from the first post as a planner, which most people reach after some years in maintenance.
Shared rows used: `indpay`, `elec`, `minw`, `mfgt` (Portuguese post, ASHE 3116, Indian and Indonesian schools), `stitdip`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('477A','technicians for logistics, planning and scheduling','Technicien de planning, ordonnancement; Préparateur de travaux')  # 2026-12-23: survey band (notes, Stint 11)
fr_ages=("31","35","35","43")
_n="indpay:nl-mt-g mplan:nl-place"
nl=[(3391,3391,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, a step a year to the seventh, group assumed; 8\\,\\% holiday allowance on top.","group G"),
(3528,3604,"month",12,2026,"A",_n,"","group G"),(3742,3742,"month",12,2026,"A",_n,"","group G"),(3889,3889,"month",12,2026,"A",_n,"","group G, top step")]
es=es_met([(4,4),(4,3),(3,3),(3,3)],"mplan:es-place")
pt=pt_aim([(7,7),(6,6),(6,5),(5,5)],"mfgt:pt-post mplan:pt-place")
_b="indpay:br-nuc mplan:br-nuc"
br=[(9498.75,9498.75,"month",13,2025,"S",_b,"Pay table of the federal company Nuclep, October 2025, categories whose work includes planning maintenance; they are open after nine and twelve years of experience; 13 payments.","category I, first level"),
(9498.75,9498.75,"month",13,2025,"S",_b,"","category I, first level"),(11517.21,11517.21,"month",13,2025,"S",_b,"","category J, first level"),(11517.21,15377.05,"month",13,2025,"S",_b,"","category J, first to tenth level")]
globals()["in"]=grow3("mplan",R,"in",513276,"mplan:in-csl-y mplan:in-csl mplan:in-place","India","INR a year","IN-CSL-W7",("year","",2026),"Junior technical assistant (mechanical) at the public Cochin Shipyard, a post for diploma holders with four years of experience; it stands for the planner.",how="the first pay raised by 3\\,\\% a year")
id=id_min()
sa=sa_w("d","the highest class of the scale, assumed")
us=("43-5061","production, planning and expediting clerks",40080,47820,59650,75000,86000)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
us_up="a planner has already worked in maintenance, as in the British row"
uk=[(30103.3,30103.3,"year","",2025,"E","mplan:uk-est-0 mfgt:uk-ashe","No British agreement naming the planner was found; a planner has already worked in maintenance, so the first figure is the first quartile of the national survey.","the first quartile of planning, process and production technicians"),
(33507.2,33507.2,"year","",2025,"E","mplan:uk-est-2-3 mfgt:uk-ashe","","half-way from the first quartile to the median"),
(36911.1,36911.1,"year","",2025,"E","mplan:uk-est-5 mfgt:uk-ashe","","the median of the group"),
(43521.1,43521.1,"year","",2025,"E","mplan:uk-est-10 mfgt:uk-ashe","","the third quartile of the group")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-BR-NUCP","UK-ASHE-T14")+[
("FR-CNAM-PREP","Cnam, courses for the job Préparateur méthodes de travaux en maintenance industrielle","https://www.cnam.fr/formation/rechercher-par-metier/methodes-et-gestion-industrielles/preparateur-preparatrice-methodes-de-travaux-en-maintenance-industrielle"),
("FR-CIDJ-MAINT","CIDJ, Technicien / Technicienne de maintenance industrielle","https://www.cidj.com/s-orienter/metiers/technicien-technicienne-de-maintenance-industrielle"),
("NL-SBB-SO","SBB, certificate supplement Technicus service en onderhoud werktuigbouw, crebo 25310","https://s-bb.nl/doc/pdf/982929/nl-NL"),
("ES-RD1576","Real Decreto 1576/2011, Técnico Superior en Mecatrónica Industrial","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-19351"),
("PT-AIM10-P","Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("BR-SENAI-MEC","SENAI São Paulo, Curso Técnico em Mecânica","https://www.sp.senai.br/curso/tecnico-em-mecanica/109515"),
("IN-CSL-W7","Cochin Shipyard, vacancy notification for permanent workmen, 24 December 2025","https://cochinshipyard.in/uploads/career/2a20e6ee216c34a71e146b11d9879367.pdf"),
("ID-POLMAN26","Politeknik Manufaktur Bandung, admission of new students, independent path, 2026","https://pmb.polman-bandung.ac.id/wp-content/uploads/2026/04/PUM_MANDIRI_2026.pdf"),
("US-OPM-1152","Office of Personnel Management, position classification standard for Production Control, GS-1152, May 1992","https://piv.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/standards/1100/gs1152.pdf"),
("US-JOBS-WY","USAJOBS 859729300, Production Controller, Combined Support Maintenance Shop, Wyoming, March 2026","https://www.usajobs.gov/job/859729300"),
("US-JOBS-ME","USAJOBS 896105300, Production Controller, Surface Maintenance Management Office, 2026","https://www.usajobs.gov/job/896105300"),
("US-JOBS-CT","USAJOBS 880923100, Production Controller, Field Maintenance Shop, Connecticut, 2026","https://www.usajobs.gov/job/880923100"),
("US-ONET-PPE","O*NET OnLine, Production, Planning, and Expediting Clerks 43-5061.00","https://www.onetonline.org/link/details/43-5061.00"),
("UK-SE-0154","Skills England, ST0154, Maintenance and operations engineering technician, level 3","https://skillsengland.education.gov.uk/apprenticeships/st0154"),
]
R+=[
"fr-place | France, national metalworking agreement: a maintenance planner placed in class 6 in the first years of the post, 7 after five, 8 after ten, assumed by this book | 6--8 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a maintenance planner placed in group G, assumed by this book | G | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 4 at the start in the post, 4 to 3 from two years, 3 later, assumed by this book | 4 / 3 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: the planner of maintenance is paid here as the technician for planning and production (mfgt:pt-post), grades 7 to 5; post and years are assumed by this book | 7--5 | grades | PT-AIM10-P",
"br-nuc | Brazil, Nuclep: classes IX and X (categories I and J) carry out technical work in the planning of maintenance; class IX also plans and supervises mechanical and electrical maintenance and guides others; nine and twelve years of experience asked; the first and the tenth level of J: 11,517.21 and 15,377.05 a month | 11517.21--15377.05 | BRL a month | IP-BR-NUCP",
"br-senai | Brazil, SENAI São Paulo, technician in mechanics: 1,200 hours; manufacturing processes, technical solutions and the coordination of industrial production | 1200 | hours | BR-SENAI-MEC",
"in-csl | India, Cochin Shipyard, December 2025: Junior Technical Assistant (Mechanical), 36 posts, grade W7; three-year diploma in mechanical engineering with 60 % of the marks and four years of work on installing and commissioning mechanical systems, preferably ventilation, fire-fighting, cranes, compressors, pumps, piping; 42,773 a month in all | 42773 / 36 | INR a month / posts | IN-CSL-W7",
"in-csl-y | India, derived: Cochin Shipyard grade W7 on entry, a year: 42,773 (mplan:in-csl) x 12 | 513276 | INR a year | IN-CSL-W7",
"in-place | India: no public pay for a post of maintenance planner was found; the junior technical assistant of the shipyard stands for it, assumed by this book | 1 | post | IN-CSL-W7",
"id-polman | Indonesia, state polytechnic for manufacturing in Bandung, 2026: three-year diploma (D3) in machine maintenance; any upper-secondary diploma, at most 21 years old on 1 July; by test score or own test | 21 | years of age | ID-POLMAN26",
"fr-cnam | France, the Cnam lists the job préparateur méthodes de travaux en maintenance industrielle with courses on preventive, corrective and total maintenance and its management, and a vocational bachelor in the maintenance of industrial, production and energy systems | 1 | list | FR-CNAM-PREP",
"fr-maint | France, maintenance technician: preventive maintenance (checks, greasing, replacing worn parts) and corrective maintenance (finding the fault, repairing); every job is recorded in the maintenance software (GMAO), and the data on the machines are kept up to date; works closely with production | 2 | kinds | FR-CIDJ-MAINT",
"fr-maint2 | France, same page: every industry, transport, water and waste; CAP or vocational baccalaureate with experience, but most hires have two or three years after the baccalaureate; one vocational bachelor is on the organisation of maintenance; maintenance in some factories follows the shifts of production | 2--3 | years | FR-CIDJ-MAINT",
"nl-so | Netherlands, mbo level 4 technician for service and maintenance in mechanical engineering: inspects, finds complex faults, repairs, guides colleagues; can grow from a coordinating role into work planner for maintenance (werkvoorbereider maintenance) or project coordinator | 4 | level | NL-SBB-SO",
"es-mec | Spain, Técnico Superior en Mecatrónica Industrial: 2,000 hours; plans the assembly and maintenance of machines and automated lines, with the resources, times and control systems; first job listed: technician in the planning and scheduling of maintenance; critical paths, charts of labour, materials and means | 2000 | hours | ES-RD1576",
"us-def | United States, federal standard for production control: planning, estimating, scheduling and expediting labour, machines and materials to make, overhaul or repair equipment | 4 | activities | US-OPM-1152",
"us-func | United States, same standard, functions of nearly all posts: production plans; estimates of the skilled labour and hours; advice to the buyers on materials and dates; scheduling by capacity, priority and due date; status of the work and of materials and tools; expediting; reports on the money | 7 | functions | US-OPM-1152",
"us-same | United States, same standard: the overhaul or repair is seldom the same twice, since wear and use differ; unexpected changes alter the plan and the funding; for ships and aircraft the workers go to the product; emergency repairs elsewhere may take people and machines away, and the plan is made again | 1 | description | US-OPM-1152",
"us-bid | United States, same standard: more and more controllers prepare bids for new work, in competition with private firms: capacity, labour, material, services and machines are worked out to reach the best price; some products have limited or no precedents, few guidelines and special tools | 1 | description | US-OPM-1152",
"us-level | United States, same standard: full performance level from grade 7 to grade 12, depending on the product; becoming a full controller for large systems usually takes several years | 7--12 | grades | US-OPM-1152",
"us-wy | United States, army repair shop in Wyoming, March 2026: production controller, grade 7 to 9, 50,460 to 80,243 dollars a year; Monday to Friday, 7 am to 4.30 pm; grade 9 asks for experience in scheduling, in work orders and at journeyman level in a production facility | 50460--80243 | USD a year | US-JOBS-WY",
"us-me | United States, army maintenance office in Maine, 2026: production controller, grade 9, 69,905 to 90,882 dollars; plans and schedules the repair of vehicles, artillery and electronic equipment; short and long-term planning of workload, shop space and staff; enters work orders, changes priorities on the spot when unplanned work comes in; follows repair parts and shortages; studies repair methods | 69905--90882 | USD a year | US-JOBS-ME",
"us-me-skill | United States, same notice: two years of preparing work orders, scheduling and following up; initiative, prompt and decisive action against delays, clear speech and writing | 2 | years | US-JOBS-ME",
"us-ct | United States, army maintenance shop in Connecticut, 2026: production controller, grade 7, 56,934 to 74,016 dollars; plans, schedules, controls and monitors maintenance and helps a higher-graded controller | 56934--74016 | USD a year | US-JOBS-CT",
"us-tasks | United States, production, planning and expediting clerks: hand out schedules and work orders; change them when labour or material is short or other interruptions come; review documents to find the staff and material needed; talk with staff, suppliers and customers; order and keep stocks | 6 | tasks | US-ONET-PPE",
"us-ctx | United States, same group: time pressure every day 67 %, once a week 27 %; more than 40 hours 71 %; constant contact with others 65 %; teamwork extremely important 77 %; sitting more than half the time 47 %, almost all the time 36 %; safety equipment every day 73 %; distracting noise every day 42 %; error extremely serious 38 %; outdoors in all weather never 57 % | 67 / 27 / 71 / 65 / 77 / 47 / 36 / 73 / 42 / 38 / 57 | % of answers | US-ONET-PPE",
"us-edu | United States, same group, education asked of a new hire: high-school diploma 37 %, some college 21 %, less than high school 19 % | 37 / 21 / 19 | % of answers | US-ONET-PPE",
"us-emp | United States, same group: 392,100 employees in 2025; a decline to 2035; 32,600 openings a year | 392100 / 32600 | employees / openings | US-ONET-PPE",
"uk-est-0 | Estimate, United Kingdom, first years of the post: the first quartile of planning, process and production technicians (mfgt:uk-ashe) | 30103.3 | GBP a year | UK-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: half-way from the first quartile to the median of the same group (mfgt:uk-ashe) | 33507.2 | GBP a year | UK-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (mfgt:uk-ashe) | 36911.1 | GBP a year | UK-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the third quartile of the same group (mfgt:uk-ashe) | 43521.1 | GBP a year | UK-ASHE-T14",
"uk-moet | England, apprenticeship maintenance and operations engineering technician, level 3: installs, tests, services and repairs in planned preventive and reactive maintenance; power, oil and gas, pharmaceuticals; typically 3 GCSEs at grade C or higher with mathematics, English and science, or experience | 3 | GCSEs | UK-SE-0154",
]
S+=[("UK-SE-0154V","Skills England, apprenticeship standard Maintenance and operations engineering technician (version for delivery in December 2026)","https://skillsengland.education.gov.uk/apprenticeships/st0154-v1-6")]
R+=["uk-std | England, apprenticeship standard Maintenance and operations engineering technician, level 3: typical duration, without the assessment | 36 | months | UK-SE-0154V"]
