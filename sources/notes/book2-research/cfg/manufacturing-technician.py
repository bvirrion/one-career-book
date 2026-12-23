import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="manufacturing-technician"; prefix="mfgt"; title="Manufacturing technician"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the technician for planning and production); INB and Nuclep; HAL operators with an engineering diploma;
the national wages of occupation 17-3026 (United States); ASHE 3116. The scope is the methods technician: how a part is made, in which steps, times and layouts.
Shared rows used: `indpay`, `elec`, `minw`, `qtech` (HAL yearly pay), `prsup` (Spanish diploma), `stitdip` (Indian polytechnics), `indrt`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('474B','technicians for development and production methods in mechanics and metalwork','Technicien de méthodes (mécanique, travail des métaux)')  # 2026-12-23: survey band (notes, Stint 11)
_n="indpay:nl-mt-f indpay:nl-mt-g mfgt:nl-place"
nl=[(3146,3391,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, a step a year to the seventh, groups assumed; 8\\,\\% holiday allowance on top.","groups F to G"),
(3280,3604,"month",12,2026,"A",_n,"","groups F to G"),(3480,3742,"month",12,2026,"A",_n,"","groups F to G"),(3889,3889,"month",12,2026,"A",_n,"","group G, top step")]
es=es_met([(4,4),(4,4),(4,3),(3,2)],"mfgt:es-place")
pt=pt_aim([(7,7),(6,6),(5,5),(5,5)],"mfgt:pt-post")
_b="indpay:br-nuc indpay:br-nuc-exp mfgt:br-nuc"
br=[(3452,3452,"month",13,2026,"S","indpay:br-inb mfgt:br-inb","Two federal makers of heavy and nuclear equipment: at entry INB, a technician in mechanics, 2026; then Nuclep, October 2025, first level of the category open after that many years of experience; 13 payments.","INB, technician in mechanics"),
(4394.76,4394.76,"month",13,2025,"S",_b,"","Nuclep, category E"),(6461.02,6461.02,"month",13,2025,"S",_b,"","Nuclep, category G"),(9498.75,9498.75,"month",13,2025,"S",_b,"","Nuclep, category I")]
globals()["in"]=grow3("mfgt",R,"in",508116,"qtech:in-hal-y mfgt:in-hal","India","INR a year","IP-IN-HAL",("year","",2026),"Technician with an engineering diploma at the public aircraft maker HAL, first pay with dearness allowance and other allowances; a contract of four years.",how="the first pay raised by 3\\,\\% a year")
id=id_min()
sa=sa_w("d","the highest class of the scale, assumed")
us=("17-3026","industrial engineering technologists and technicians",47300,55760,66120,80280,99150)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(26499.1,26499.1,"year","",2025,"E","mfgt:uk-est-0 mfgt:uk-ashe","No British agreement naming this technician was found; percentiles of the national survey are read as years.","the tenth percentile of planning, process and production technicians"),
(30103.3,30103.3,"year","",2025,"E","mfgt:uk-est-2-3 mfgt:uk-ashe","","the first quartile of the group"),
(36911.1,36911.1,"year","",2025,"E","mfgt:uk-est-5 mfgt:uk-ashe","","the median of the group"),
(43521.1,43521.1,"year","",2025,"E","mfgt:uk-est-10 mfgt:uk-ashe","","the third quartile of the group")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-BR-NUCP","IP-BR-INB","IP-IN-HAL","UK-ASHE-T14")+[
("FR-CIDJ-METH","CIDJ, Technicien / Technicienne méthodes","https://www.cidj.com/s-orienter/metiers/technicien-technicienne-methodes"),
("FR-RNCP35466","France compétences, RNCP35466, BUT Génie mécanique et productique: Simulation numérique et réalité virtuelle","https://www.francecompetences.fr/recherche/rncp/35466/"),
("PT-AIM10-P","Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("BR-SENAI-FM","SENAI São Paulo, Curso Técnico em Fabricação Mecânica","https://www.sp.senai.br/curso/tecnico-em-fabricacao-mecanica/98722"),
("IN-HAL-B","HAL, LCA Tejas Division, engagement of personnel on tenure basis, Bangalore, February 2026","https://hal-india.co.in/backend//wp-content/uploads/career/Diploma%20and%20ITI%20Bangalore%20Based%2011.02.2026_1770806673.pdf"),
("ID-POLMAN26","Politeknik Manufaktur Bandung, admission of new students, independent path, 2026","https://pmb.polman-bandung.ac.id/wp-content/uploads/2026/04/PUM_MANDIRI_2026.pdf"),
("US-OPM-0800T","Office of Personnel Management, job family standard for technical work in engineering and architecture, 0800, May 2007","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/standards/0800/gs0800t.pdf"),
("US-OPM-0895Q","Office of Personnel Management, qualification standard, Industrial Engineering Technical Series 0895","https://www.opm.gov/policy-data-oversight/classification-qualifications/general-schedule-qualification-standards/0800/industrial-engineering-technical-series-0895/"),
("US-JOBS-PNSY","USAJOBS 876219700, Industrial Engineering Technician, Portsmouth Naval Shipyard, July 2026","https://www.usajobs.gov/job/876219700"),
("US-ONET-IET","O*NET OnLine, Industrial Engineering Technologists and Technicians 17-3026.00","https://www.onetonline.org/link/details/17-3026.00"),
("UK-SE-0841","Skills England, ST0841, Engineering manufacturing technician, level 4","https://skillsengland.education.gov.uk/apprenticeship-standards/st0841"),
("UK-NCS-MSE","National Careers Service, Manufacturing systems engineer","https://nationalcareers.service.gov.uk/job-profiles/manufacturing-systems-engineer"),
]
R+=[
"fr-place | France, national metalworking agreement: a methods technician placed in class 6 at entry (a job for a two-year degree), 7 after two years, 8 after five, 9 after ten, assumed by this book | 6--9 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a methods technician placed in groups F to G, on the top step of G after ten years, assumed by this book | F / G | groups | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 4 at entry, 4 to 3 after five years, 3 to 2 after ten, assumed by this book | 4 / 3 / 2 | groups | IP-ES-MET",
"pt-post | Portugal, metalworking agreement, post Técnico de planeamento e produção industrial, grades 5, 6 and 7: plans the making of parts, mechanical assemblies and metal structures and has the plan carried out, for the best quality and quantity, under the safety rules; which years go with which grade is assumed by this book | 5--7 | grades | PT-AIM10-P",
"br-nuc | Brazil, Nuclep: class VII (category G) and up include technical work in production planning and control; class VIII plans and details operation sheets, sketches, schedules and devices; class IX methods and processes; class X plans machining, times and motions, tools and devices; the young technician placed in E is an assumption of this book | 7--10 | classes | IP-BR-NUCP",
"br-inb | Brazil, INB, technician in mechanics: 40 hours, technical diploma of upper-secondary level in mechanics, registration with the professional council | 3452 | BRL a month | IP-BR-INB",
"br-senai | Brazil, SENAI São Paulo, technician in mechanical manufacturing: 1,200 hours; planning, coordination and running of mechanical manufacturing processes | 1200 | hours | BR-SENAI-FM",
"in-hal | India, HAL, Bangalore divisions, February 2026: diploma technician (mechanical), grade D6, 22 posts; three-year diploma in mechanical engineering with 60 % of the marks (50 % for reserved groups); basic pay 23,000, dearness allowance, 25 % for perks; 3 % more a year; the contract ends after four years | 23000 / 22 / 4 | INR a month / posts / years | IN-HAL-B",
"in-hal-test | India, HAL, same notice: written test of two and a half hours, 160 questions, 100 of them on the trade; eight weeks of induction training | 160 | questions | IN-HAL-B",
"id-polman | Indonesia, state polytechnic for manufacturing in Bandung, 2026: three-year diplomas (D3) in manufacturing technology, precision tool making, tool design, metal casting, machine maintenance, and applied bachelor courses; any upper-secondary diploma, at most 21 years old on 1 July, no colour blindness; by test score or own test | 21 | years of age | ID-POLMAN26",
"fr-job | France, methods technician: defines and improves the technical solutions of production with standards, quality, costs and time limits in mind; link between the design office and production; sets the tasks and times, the materials and equipment, the job sheets; writes production sheets and technical notices; fills the process database | 1 | description | FR-CIDJ-METH",
"fr-job2 | France, same page: follows production, analyses what goes wrong and starts corrective action; proposes better processes, output, equipment and work organisation; needs knowledge of the sector, software for design, manufacturing and production planning, technical English, precision, order and good relations with other departments | 1 | description | FR-CIDJ-METH",
"fr-where | France, same page: aircraft, food, cosmetics, medicines, cars, mechanics, chemistry, water, textiles; in the quality or methods department, under a methods engineer; regular hours, at times on call | 9 | industries | FR-CIDJ-METH",
"fr-start | France, same page: from two years after the baccalaureate (BTS), also BUT and vocational bachelor; beginner 2,200 euros gross a month | 2200 | EUR a month | FR-CIDJ-METH",
"fr-next | France, same page: after several years head of methods, head of quality, workshop manager; with further training methods engineer or lean engineer | 5 | jobs | FR-CIDJ-METH",
"fr-but | France, BUT in mechanical engineering and production: production file, assembly model, programme, layout of a line with rate, processes, safety, ergonomics; continuous improvement; measures performance; the digital twin of a process; jobs include technician in methods and industrialisation and in process simulation | 1 | description | FR-RNCP35466",
"us-def | United States, federal standard for industrial engineering technicians: plan, analyse, improve and install work systems of people, materials and equipment; time standards, methods, layout of work centres, control systems, handling of materials, use of labour | 6 | fields | US-OPM-0800T",
"us-time | United States, same standard: a time standard is the time a qualified worker needs for a task by a given method, at a normal pace, with the allowed personal time and without lost time; the technician chooses how to gather the data, finds the elements of the work and gives each a time | 1 | description | US-OPM-0800T",
"us-method | United States, same standard: methods improvement analyses each element of the work to take out unnecessary motions and find the most efficient and economical way; layout drawings and process charts | 1 | description | US-OPM-0800T",
"us-layout | United States, same standard: the layout is built around standard methods and the comfort and safety of the operator; equipment is altered for easy movement | 1 | description | US-OPM-0800T",
"us-report | United States, same standard: written reports with recommendations and data; technicians take part in winning management over to the change; found in shipyards, arsenals, aircraft repair and supply depots; from simple data collection to methods for a prototype | 1 | description | US-OPM-0800T",
"us-qual | United States, qualification standard for the series: grade 4 with two years of study beyond school, grade 5 with a bachelor's degree or 24 semester hours in the subjects, or with specialised experience such as work measurement | 4--5 | grades | US-OPM-0895Q",
"us-yard | United States, Portsmouth Naval Shipyard, July 2026: industrial engineering technician, grades 11 and 12, 84,579 to 131,790 dollars a year; a year at the grade below; advises on standards, methods and organisation, studies productivity and the need for staff; helmet, gloves, glasses and safety shoes; security clearance | 84579--131790 | USD a year | US-JOBS-PNSY",
"us-emp | United States, same group: 76,700 employees in 2025; average growth (3 to 4 %) to 2035; 6,600 openings a year | 76700 / 6600 | employees / openings | US-ONET-IET",
"us-edu | United States, same group, education asked of a new hire: bachelor's degree 53 %, two-year degree 29 %, master's degree 11 % | 53 / 29 / 11 | % of answers | US-ONET-IET",
"us-ctx | United States, same group: regular schedule 97 %; 40 hours 54 %, more 43 %; safety equipment every day 65 %; distracting noise every day 46 %; contaminants every day 36 %; sitting about half the time 37 %, almost all the time 33 %; standing about half the time 41 %; constant contact with others 55 %; time pressure once a week or more often 61 % | 97 / 54 / 43 / 65 / 46 / 36 / 37 / 33 / 41 / 55 / 61 | % of answers | US-ONET-IET",
"us-tasks | United States, same group: follow the safety and environmental rules, find ways to better quality, cost or efficiency, solve problems of production, materials, safety or quality, test products at given stages, read or make drawings, compile statistics on quality | 6 | tasks | US-ONET-IET",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 3116 Planning, process and production technicians, full-time employee jobs (46 thousand), gross annual pay: P10 26,499.1; P25 30,103.3; median 36,911.1; P75 43,521.1 | 36911.1 | GBP a year | UK-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the tenth percentile of planning, process and production technicians (mfgt:uk-ashe) | 26499.1 | GBP a year | UK-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of the same group (mfgt:uk-ashe) | 30103.3 | GBP a year | UK-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (mfgt:uk-ashe) | 36911.1 | GBP a year | UK-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the third quartile of the same group (mfgt:uk-ashe) | 43521.1 | GBP a year | UK-ASHE-T14",
"uk-se | England, apprenticeship engineering manufacturing technician, level 4: typically 42 months; higher national certificate in engineering or manufacturing; 14 duties, among them time and motion analysis and line balancing, new products, cost estimates, equipment from purchase to commissioning, build manuals and operating instructions, root causes | 42 / 14 | months / duties | UK-SE-0841",
"uk-titles | England, same standard: job titles include process engineer, costing engineer, production support engineer, quality engineer, manufacturing production engineer; office, plant or both; deals with production leaders, designers, customers, suppliers and auditors | 9 | titles | UK-SE-0841",
"uk-ncs | United Kingdom, manufacturing systems engineer: 37 to 41 hours a week, weekends or a rota possible; a higher or degree apprenticeship usually asks for 4 or 5 GCSEs at grades 9 to 4 and A levels; starter 26,000, experienced 50,000 pounds; later lead engineer, or registration as an engineer | 37--41 | hours a week | UK-NCS-MSE",
]
