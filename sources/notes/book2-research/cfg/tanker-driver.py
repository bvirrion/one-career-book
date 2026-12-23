import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="tanker-driver"; prefix="tankd"; title="Tanker and hazardous goods driver"
intro="""Pay: INSEE unit 641A (France); road haulage agreement 2026, scale E (Netherlands); company agreement of Exolum, 2026 (Spain); road haulage agreement 2026 with the allowances for dangerous goods in tanks (Portugal); road haulage floors for Guarulhos with the legal 30 per cent for danger (Brazil); legal minimum for highly skilled work, central sphere (India); sector minimum of the city of Cilegon for special goods by road (Indonesia); Saudi class C; national wages of all heavy lorry drivers, 53-3032, one step higher (United States); National Careers Service (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("641A","lorry drivers on long hauls")
fr_note="Median pay band of all employed lorry drivers in a survey of 2023, by age; tanker drivers are not counted apart."
nl=nl_goed([("E",1,1),("E",3,4),("E",6,6),("E",7,7)],"roadt:nl-chf tankd:nl-petrol","Road haulage agreement, January 2026; the sector's reference functions put drivers of petrol and chemical tankers in scale E; one step a year is assumed.")
i="tankd:es-exo"
es=[(23430.93,23430.93,"year","",2026,"A",i,"Company agreement of Exolum, which stores fuel and supplies aircraft, 2026: skilled workers, entry level, basic level after three years, then the first development level.","entry level"),
(23430.93,27281.51,"year","",2026,"A",i,"","entry to basic level"),(27281.51,27281.51,"year","",2026,"A",i,"","basic level"),(29358.51,29358.51,"year","",2026,"A",i,"","first development level")]
i="tankd:pt-year roadt:pt-tab roadt:pt-diu"
pt=[(v,v,"year","",2026,"A",i,"Road haulage agreement of 2026, lorry driver inside Portugal with the 48\\,\\% for work away from the firm, the risk allowance for 220 days and the allowance for tanks, and seniority." if k==0 else "",l) for k,(v,l) in enumerate(((24189,"tanker driver"),(24189,"tanker driver"),(24687,"with one seniority payment"),(25684,"with three seniority payments")))]
i="tankd:br-year roadt:br-gua tankd:br-nr16 elec:br-13"
br=[(v,v,"month",13,2026,"A",i,"Floors of the road haulage agreement for Guarulhos and Arujá, May 2026, with the 30\\,\\% that the labour ministry's rule grants for work with flammables; the larger vehicle after ten years is assumed; 13 payments." if k==0 else "",l) for k,(v,l) in enumerate(((3844.00,"rigid lorry, with 30\\,\\%"),(4219.75,"articulated lorry, with 30\\,\\%"),(4219.75,"articulated lorry, with 30\\,\\%"),(4852.65,"7 axles or more, with 30\\,\\%")))]
globals()["in"]=in_day(prefix,R,1111,"minw:in-constr","highly skilled work in area A","Legal minimum in the central government's sphere for highly skilled work in the largest cities, October 2026; the grade is assumed, no pay table for tanker drivers was found.")
id=id_veh(prefix,R,5606670.54,"roadt:id-cil1","Sector minimum of 2026 of the port city of Cilegon for special goods transport by road, at entry.","RT-ID-BAN")
sa=sa_w("c","a skilled craftsman; the class is assumed")
us=("53-3032","heavy and tractor-trailer truck drivers",40140,47960,58640,69120,79380)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
us_up="the certificate for dangerous goods comes on top of the lorry licence, as in the British row; an assumption of this book"
uk=[]
for p,v,w in (("0",33660,"the first quartile"),("2-3",36760,"half-way from the first quartile to the median"),("5",39850,"the median"),("10",46580,"the third quartile")):
    R.append(f"uk-est-{p} | Estimate, United Kingdom, {rng(p)} years: {w} of large goods vehicle drivers (lorry:uk-ashe), one step above the lorry driver at each point because the certificate for dangerous goods comes on top of the lorry licence; an assumption of this book | {v} | GBP a year | ONS-ASHE-T14")
    uk.append((v,v,"year","",2025,"E",f"tankd:uk-est-{p} lorry:uk-ashe","Survey of all lorry drivers, 2025, read one step higher than in the chapter on them; no British figure for tankers alone was found." if p=="0" else "",w+" of all lorry drivers"))
S0=[("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md")]
S=S0+SS("RT-ID-BAN","MW-IN-SGC2")+[
("TD-UK-NCS","National Careers Service, Large goods vehicle driver","https://nationalcareers.service.gov.uk/job-profiles/large-goods-vehicle-driver"),
("TD-UK-ADR","GOV.UK, Become a qualified dangerous goods (ADR) vehicle driver, taking a training course","https://www.gov.uk/become-dangerous-goods-driver/taking-a-training-course"),
("TD-UK-ADRS","GOV.UK, Become a qualified dangerous goods (ADR) vehicle driver, staying qualified","https://www.gov.uk/become-dangerous-goods-driver/staying-qualified"),
("TD-UK-SYL","Driver and Vehicle Standards Agency, Dangerous goods (ADR) driver training syllabus","https://www.gov.uk/government/publications/dangerous-goods-adr-driver-training-syllabus/dangerous-goods-adr-driver-training"),
("TD-NL-STL","STL (sector institute), reference functions of drivers, tank transport","https://stl.files.prepr.io/2lyrq9lj0541/chauffeursfuncties.pdf"),
("TD-ES-EXO","BOE-A-2026-5691, company agreement of Exolum","https://www.boe.es/boe/dias/2026/03/11/pdfs/BOE-A-2026-5691.pdf"),
("TD-PT-ANT","Boletim do Trabalho e Emprego no. 9 of 8 March 2026, road haulage agreement (ANTRAM)","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte9_2026.pdf"),
("TD-BR-NR16","Ministry of Labour, NR-16, dangerous activities and operations","https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-16-atualizada-2023.pdf"),
("TD-IN-CMVR","Central Motor Vehicles Rules 1989, rule 9, copy of the Comptroller and Auditor General","https://cag.gov.in/uploads/media/Cmvr1989-20200726065919.pdf"),
("TD-IN-HAZ","Transport department of Andhra Pradesh, Transportation of goods of dangerous or hazardous nature","https://aptransport.org/html/hazardous-substance.html"),
("TD-UK-DGSA","GOV.UK, Moving dangerous goods, dangerous goods safety adviser","https://www.gov.uk/moving-dangerous-goods/dangerous-goods-safety-adviser"),
("TD-US-HM","49 CFR 172.704, training requirements, Cornell Legal Information Institute","https://www.law.cornell.edu/cfr/text/49/172.704"),
]
R+=[
"uk-ncs | United Kingdom, lorry drivers: 38 to 52 hours a week; 47,000 for experienced drivers; dangerous loads such as fuel oil ask for the ADR certificate; drivers connect hoses or pumps for materials like fuel | 38--52 / 47000 | hours a week / GBP a year | TD-UK-NCS",
"uk-adr | United Kingdom, dangerous goods course: up to 7 days with the examinations; a core module and a module for each class of goods; it differs for goods in packages and in tanks | 7 | days | TD-UK-ADR",
"uk-syl | United Kingdom, syllabus: core 12 units of 45 minutes, 5 of them practical; tanks 10 units, plus 2 units with the employer on the vehicle to be driven; refresher course half as long | 12 / 10 / 2 | units | TD-UK-SYL",
"uk-sylt | United Kingdom, same syllabus, tanks: construction and inspection, filling limits, pressure, checks of vehicle and load, placards, papers on board, fire extinguishers | 7 | topics | TD-UK-SYL",
"uk-stay | United Kingdom: the card for dangerous goods is valid for 5 years; refresher training and examination before it expires | 5 | years | TD-UK-ADRS",
"nl-petrol | Netherlands, reference function, petrol tanker at home: loads at the depot, pumps fuel into the tanks of filling stations, garages, factories and farms; earths the lorry; avoids mixing products; reports faults at the place of unloading; about 60,000 km a year; scale E | 60000 | km a year | TD-NL-STL",
"nl-hand | Netherlands, same function: couples hoses, opens and closes lids, bends and lifts when unloading; bothered by vapours and gases; stands outside by the lorry while it loads and unloads | 4 | burdens | TD-NL-STL",
"nl-chem | Netherlands, reference function, chemical liquids across Europe: tank of 25,000 litres with several compartments; products from below 0 to +150 °C, sometimes toxic; checks pump and couplings for leaks all the time; has the tank cleaned by a specialist and checks the certificate; prescribed routes; about 100,000 km a year; scale E | 25000 / 150 / 100000 | litres / °C / km a year | TD-NL-STL",
"nl-suit | Netherlands, same function: crouches, lifts and walks on the platform of the trailer; protective clothing and a mask where needed; some German, English and French | 3 | languages | TD-NL-STL",
"es-exo | Spain, Exolum, skilled workers, yearly base pay of 2026: entry level 23,430.93; basic level after three years 27,281.51; development levels 29,358.51, 32,154.66 and 34,094.53 | 23430.93--34094.53 | EUR a year | TD-ES-EXO",
"es-exol | Spain, same agreement: a guarantee of employment for workers who lose the driving licence or the permit for dangerous goods, under conditions | 1 | guarantee | TD-ES-EXO",
"pt-risk | Portugal, road haulage agreement: 7.50 euros of risk pay for every day with dangerous goods; 125 euros a month, 13 times a year, for drivers who regularly load and unload dangerous liquids or gases in tanks | 7.50 / 125 | EUR a day / EUR a month | TD-PT-ANT",
"pt-year | Portugal, derived from the agreement (roadt:pt-tab, roadt:pt-diu, lorry:pt-year, tankd:pt-risk), a year: national lorry driver 20,914 + 7.50 x 220 days (assumed) + 13 x 125 = 24,189; with one seniority payment 24,687, with three 25,684 | 24189--25684 | EUR a year | TD-PT-ANT",
"pt-ex | Portugal, same agreement, printed example of a driver of dangerous goods in tanks with five seniority payments, a month with night work and two rest days worked | 2258.76 | EUR a month | TD-PT-ANT",
"uk-dgsa | United Kingdom, whoever transports dangerous goods must have a safety adviser, with some exceptions: a trained member of staff or an outside adviser | 1 | adviser | TD-UK-DGSA",
"pt-cert | Portugal, road haulage agreement: the risk pay goes to drivers with the valid training certificate that the national rules for dangerous goods by road ask for | 1 | certificate | TD-PT-ANT",
"br-nr16 | Brazil, NR-16: 30 % on top of the salary for work with flammables, among others the loading and unloading of tanker lorries | 30 | % | TD-BR-NR16",
"br-year | Brazil, derived: floors of the haulage agreement (roadt:br-gua) x 1.30 (tankd:br-nr16): 2,956.92 gives 3,844.00; 3,245.96 gives 4,219.75; 3,732.81 gives 4,852.65 | 3844.00--4852.65 | BRL a month | TD-BR-NR16",
"in-rule | India, drivers of dangerous goods: a course of 3 days at a recognised institute, passed; able to read and write one Indian language and English; the third day is about the products, their labels, toxicity and flammability | 3 | days | TD-IN-CMVR",
"in-haz | India, same goods: the vehicle carries class labels and an instrument that records driving time and speed; owner and sender lay down the route; the driver reports an accident at once to the nearest police station and to the owner | 4 | rules | TD-IN-HAZ",
"us-hm | United States, workers with hazardous materials: general, task-related, safety and security training; within 90 days of starting, under supervision until then; again at least every three years; the employer tests and keeps records | 90 / 3 | days / years | TD-US-HM",
]
