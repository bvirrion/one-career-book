import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="automation-technician"; prefix="autotec"; title="Automation and PLC technician"
intro="""Pay: INSEE pay bands for 473B (France); metal agreements (Netherlands, Madrid region); electrical goods agreement (Portugal, operational technician); INB (Brazil, technician in automation); HAL (India, diploma operators, on tenure);
Jakarta minimum wage; Saudi class C; national wages of occupation 49-2094 (United States); ASHE 5249 (United Kingdom).
Shared rows used: `indpay`, `indrt`, `elec`, `minw`, `ltec` (entry to Spanish higher titles), `instec` (Spanish title), `indmaint`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("473B","technicians for development and production methods in electricity, electromechanics and electronics")
nl=nl_mt("g",(3391,3528,3604,3742,3889),"autotec:nl-place","group G")
es=es_met([(4,4),(4,4),(3,3),(3,2)],"autotec:es-place")
_p="indpay:pt-ani-to elec:pt-14 autotec:pt-place"
pt=[(1108,1108,"month",14,2026,"A",_p,"Agreement of the electrical and electronic goods industry, April 2026, operational technician; the steps follow the years of service; 14 payments.","first step"),
(1108,1223,"month",14,2026,"A",_p,"","first and second steps"),(1244,1244,"month",14,2026,"A",_p,"","years 5 and 6"),(1373,1455,"month",14,2026,"A",_p,"","over six years, and principal technician")]
br=br_inb("autotec",R,"a technician in automation")
globals()["in"]=grow3("autotec",R,"in",42343,"autotec:in-hal-m indpay:in-hal indpay:in-ida","India","INR a month","IP-IN-HAL",("month",12,2026),"Operator with an engineering diploma, on tenure of at most four years at the public aircraft maker HAL: basic pay with dearness allowance and allowances.")
id=id_min()
sa=sa_w("c","an assistant technician, assumed")
us=("49-2094","repairers of electrical and electronic equipment in industry and commerce",46840,60040,74090,88710,105590)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("5249","electrical and electronic trades not named elsewhere")
S=SS("IP-NL-MT","IP-ES-MET","IP-PT-ANI","IP-BR-INB","IP-IN-HAL")+[
("FR-CIDJ-AUTO","CIDJ, Automaticien / Automaticienne","https://www.cidj.com/s-orienter/metiers/automaticien-automaticienne"),
("ES-RD1581","Real Decreto 1581/2011, Técnico Superior en Automatización y Robótica Industrial","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19530"),
("PT-CENFIM-ARM","CENFIM, Técnico/a Especialista em Automação, Robótica e Manutenção Industrial","https://www.cenfim.pt/uploads/fichas/APZmais/FCurso_APZmais_Automacao-Robotica-Manutencao-Industrial_Q1BE0519.pdf"),
("BR-SENAI-AUT","SENAI São Paulo, Técnico em Automação Industrial","https://www.sp.senai.br/curso/tecnico-em-automacao-industrial/95708"),
("IN-DGT-AUT","Directorate General of Training, curriculum of the Manufacturing Process Control and Automation Technician trade","https://www.dgt.gov.in/sites/default/files/2025-01/Mfg%20Process%20Control%20%26%20Automation%20Tech._CTS3.0_NSQF-3.5.pdf"),
("NL-KM-MEC","KiesMBO, Eerste monteur mechatronica","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/eerste-monteur-mechatronica"),
("US-OPM-2606","Office of Personnel Management, federal wage system standard 2606, Electronic Industrial Controls Mechanic, April 1987","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/2600/fws2606.pdf"),
("US-ONET-EIR","O*NET OnLine, Electrical and Electronics Repairers, Commercial and Industrial Equipment 49-2094.00","https://www.onetonline.org/link/details/49-2094.00"),
("UK-SE-0662","Skills England, ST0662, Automation and controls engineering technician, level 4","https://skillsengland.education.gov.uk/apprenticeships/st0662"),
]
R+=[
"nl-place | Netherlands, metal and engineering agreement: the automation technician placed in group G, assumed by this book | G | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 4 on entry and from two years, 3 at five, 3 to 2 at ten, assumed by this book | 4--2 | groups | IP-ES-MET",
"pt-place | Portugal, electrical goods agreement: the automation technician placed among the operational technicians, without a trainee stage, principal technician at ten years at most, assumed by this book | 1 | group | IP-PT-ANI",
"in-hal-m | India, derived: HAL operator with an engineering diploma (D6), a month: 23,000 x (1 + 59.1 % dearness allowance + 25 % allowances) (indpay:in-hal, indpay:in-ida) | 42343 | INR a month | IP-IN-HAL",
"fr-def | France, automation specialist: designs, installs, programs, sets or repairs automated equipment, machine tools or robots; mechanics, electronics, compressed air, hydraulics, computing | 5 | fields | FR-CIDJ-AUTO",
"fr-maint | France, same page: checks, sets, cleans or replaces cylinders, solenoid valves, contactors, relays; reprograms controllers in their own languages; connects with a hand-held unit or a portable computer; changes parameters when production changes (speed, flow); replaces batteries | 4 | kinds of parts | FR-CIDJ-AUTO",
"fr-steps | France, same page: reads the maintenance documents and identifies the controller, checks the parts at a standstill, looks for the fault with instruments, does the work, makes sure the circuit works; understands why it happened (a drifting value, overheating); fills in and signs the record | 6 | steps | FR-CIDJ-AUTO",
"fr-cond | France, same page: mostly two or three shifts; method and logic, working alone, adapting to new equipment; food, aircraft, cars, water, nuclear; in a factory, at a maker or at an engineering company; every level of diploma opens some posts; the BTS Maintenance des systèmes among them | 2--3 | shifts | FR-CIDJ-AUTO",
"fr-eng | France, same page: the automation engineer, at a higher level, designs controllers and programs and follows their complex maintenance and sale | 1 | post | FR-CIDJ-AUTO",
"es-auto | Spain, higher title in industrial automation and robotics, 2,000 hours, jobs listed: team leader for assembly or maintenance of automation systems, start-up technician, designer of control systems and of networks, programmer of industrial robots | 2000 | hours | ES-RD1581",
"pt-cenfim | Portugal, CENFIM, specialist technician for automation, robotics and industrial maintenance, level 5: 1,025 hours and 650 hours of practice in a firm; ages 18 to 29, 12 years of school; units on programmable controllers, operator panels, drives, robots, networks, electronics, faults, English | 1675 | hours | PT-CENFIM-ARM",
"br-senai | Brazil, SENAI São Paulo, technician in industrial automation: 1,200 hours; develops and integrates automation systems by standards, quality and safety | 1200 | hours | BR-SENAI-AUT",
"in-dgt | India, ITI trade Manufacturing Process Control and Automation Technician: one year, 1,200 hours and 150 in a firm or project; entry after class 10; 20 places a unit; programmable controllers, operator panels, supervision software; checks, repairs, wiring | 1200 / 20 | hours / places | IN-DGT-AUT",
"nl-mec | Netherlands, first mechanic in mechatronics, mbo level 3: 2 to 3 years, school or work-based; metal, electrical and control engineering, hydraulics, compressed air, computing; entry with a vmbo or an mbo level 2 diploma | 2--3 | years | NL-KM-MEC",
"us-2606 | United States, federal standard, electronic industrial controls mechanic: installs, maintains, repairs and calibrates electronic controls of machines, automated stores, test stands and energy systems, small computers that control machines included; grades 8, 10, 11 and 12 | 8--12 | grades | US-OPM-2606",
"us-2606-8 | United States, same standard, grade 8: repairs circuit cards and power supplies of simple design; in a team checks and connects cables and changes parts that others have found faulty | 8 | grade | US-OPM-2606",
"us-2606-11 | United States, same standard: grade 10 works on simpler machines with one or two axes; grade 11 on machining centres, nuclear plant controls, computer-controlled warehouses; follows a signal through the whole system, digital, electrical and mechanical, and has to know the process as well | 10 / 11 | grades | US-OPM-2606",
"us-tasks | United States, repairers of industrial electronics: test equipment with instruments or software; keep a log; set up and test machines; look for loose connections and frayed wires; show others how to use the equipment | 5 | tasks | US-ONET-EIR",
"us-ctx | United States, same group: safety equipment every day 100 %; indoors with heating or cooling every day 88 %; teamwork extremely important 75 %; constant contact with others 69 %; error serious 42 %, very serious 34 %; more than 40 hours a week 44 %; irregular schedule 55 %; noise once a week or more, not daily 37 % | 100 / 88 / 75 / 69 / 42 / 34 / 44 / 55 / 37 | % of answers | US-ONET-EIR",
"us-edu | United States, same group, asked of a new hire: associate degree 46 %, certificate after high school 32 % | 46 / 32 | % of answers | US-ONET-EIR",
"us-emp | United States, same group: 65,500 employees in 2025; little or no change to 2035; 4,700 openings a year | 65500 / 4700 | employees / openings | US-ONET-EIR",
"uk-app | England, apprenticeship automation and controls engineering technician, level 4, 48 months without the assessment; installs, maintains, finds faults and improves hardware and software: programmable controllers, operator panels, robots, industrial networks; builds control panels and lays cables | 48 | months | UK-SE-0662",
"uk-app2 | England, same apprenticeship: in a factory, or with a supplier as the link to the customer (installing, starting up, finding faults, support); systems are watched in the control room, in the office or from a distance; in a small firm more responsibility, with a supplier more work alone; car, food, oil and gas, medicines, building, logistics | 2 | kinds of post | UK-SE-0662",
]
