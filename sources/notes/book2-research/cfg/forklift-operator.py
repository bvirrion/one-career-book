import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="forklift-operator"; prefix="forkl"; title="Forklift operator"
intro="""Pay: INSEE unit 652A (France); road haulage agreement 2026, scale C (Netherlands); road haulage agreement of the province of Guadalajara, tables 2026 (Spain); road haulage agreement 2026 (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for semi-skilled work, central sphere (India); minimum wage of the city of Tangerang (Indonesia); Saudi class B; 53-7051 (United States); ASHE 8222 (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("652A","skilled handling workers and forklift operators")
nl=nl_goed([("C",1,1),("C",3,4),("C",6,6),("C",6,6)],"forkl:nl-reach","Road haulage agreement, January 2026; the sector's reference functions put the driver of a reach truck in scale C; one step a year is assumed.")
i="lorry:es-gua"
es=es_mlog("mspe","Agreement for logistics and parcels in the Madrid region, 2026, specialised hand, a year with the three extra payments; seniority as the agreement grants it; the forklift operator is placed there by assumption.")
pt=pt_road(965.63,"operator of forklifts","Road haulage agreement, table of January 2026, operator in warehouse, sorting and forklifts; 14 payments; seniority after three, six and nine years.")
br=br_road([(2956.92,"forklift operator")]*4,"Floor of the road haulage agreement for Guarulhos and Arujá, May 2026, forklift operator, one sum whatever the years; 13 payments.")
globals()["in"]=in_day(prefix,R,933,"minw:in-constr","semi-skilled work in area A","Legal minimum in the central government's sphere for semi-skilled work in the largest cities, October 2026; the grade is assumed, no pay table for forklift operators was found.")
id=id_veh(prefix,R,5566663.21,"roadt:id-cil2","Sector minimum of 2026 of the port city of Cilegon for warehouses and cargo handling, at entry, as for the warehouse operative.","RT-ID-BAN")
sa=sa_w("b","a craftsman; the class is assumed")
us=("53-7051","industrial truck and tractor operators",36840,40030,46420,54770,62520)
uk=("8222","fork-lift truck drivers")
SRC["AV-ID-UMK"]=("Governor of Banten, minimum wages 2026 (as read for `avion`)","sources/ledger/avionics-technician.md")
S=SS("MW-IN-SGC2","AV-ID-UMK","RT-ID-BAN")+[
("FL-UK-NCS","National Careers Service, Forklift driver","https://nationalcareers.service.gov.uk/job-profiles/forklift-driver"),
("FL-UK-HSE","Health and Safety Executive, Workplace transport, training and competence","https://www.hse.gov.uk/workplacetransport/factsheets/training.htm"),
("FL-FR-TP","France compétences, professional title RNCP40499 Cariste d'entrepôt","https://www.francecompetences.fr/recherche/rncp/40499/"),
("FL-NL-STL","STL (sector institute), reference functions of physical distribution","https://stl.files.prepr.io/3f3f6lkgo5d3/physical-distribution.pdf"),
("FL-BR-NR11","Ministry of Labour, NR-11, transport, movement, storage and handling of materials","https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-11.pdf"),
("FL-US-178","29 CFR 1910.178, powered industrial trucks, Cornell Legal Information Institute","https://www.law.cornell.edu/cfr/text/29/1910.178"),
("FL-UK-SEP","Health and Safety Executive, Workplace transport, separating pedestrians and vehicles","https://www.hse.gov.uk/workplacetransport/separating.htm"),
("FL-UK-FAT","Health and Safety Executive, Work-related fatal injuries in Great Britain, 2026","https://www.hse.gov.uk/statistics/assets/docs/fatalinjuries.pdf"),
("FL-US-ONET","O*NET OnLine, Industrial Truck and Tractor Operators 53-7051.00","https://www.onetonline.org/link/details/53-7051.00"),
]
R+=[
"uk-ncs | United Kingdom, forklift driver: 40 to 48 hours a week; 23,000 for starters, 32,000 for experienced drivers; works in warehouses, factories, ports, airports and on building sites | 40--48 / 23000 / 32000 | hours a week / GBP a year | FL-UK-NCS",
"uk-route | United Kingdom, same page: level 2 apprenticeship as warehouse operative, where the firm may include the forklift; or a direct application, with training by the employer; there is no forklift licence as such, but a certificate of training; a card for work on building sites | 2 | level | FL-UK-NCS",
"uk-tasks | United Kingdom, same page: safety checks at the start of a shift; loads and unloads lorries, ships or aircraft; radio contact with colleagues; moves and stacks goods; delivery notes and stock records | 5 | tasks | FL-UK-NCS",
"uk-next | United Kingdom, same page: other lifting equipment such as telescopic handlers; shift supervisor, team leader, warehouse manager; plant operator in construction; lorry driver | 6 | moves | FL-UK-NCS",
"uk-hse | United Kingdom, safety authority: drivers have to be trained; the employer checks what they say about experience, may test them on the site even with a certificate, repeats the training and keeps records | 4 | duties | FL-UK-HSE",
"fr-tp | France, professional title of warehouse forklift operator, level 3: drives rider trucks of the categories 3 and 5; checks the truck; loads and unloads lorries; checks goods and pallets; fills in the papers; stores in racks; protects people on foot | 3 | level | FL-FR-TP",
"fr-test | France, same title, examination: a truck of category 3 with racks at least 3.30 metres high, loading a vehicle from the side and from the ground; a truck of category 5 with racks at least 6 metres high; entries on a terminal | 3.30 / 6 | metres | FL-FR-TP",
"fr-cond | France, same title: noise, dust or temperatures below zero, by the kind of goods; heavy loads; outdoor work; early, late or rotating shifts; protective equipment | 6 | conditions | FL-FR-TP",
"nl-reach | Netherlands, reference function, driver of a reach truck: checks goods in and out for number, temperature, breakage and damage; scans and labels; moves pallets by the orders of the warehouse system and confirms them on the truck's computer; similar codes ask for great care; scale C | 4 | tasks | FL-NL-STL",
"nl-hard | Netherlands, same function: draughts and the noise of trucks; stands, walks and bends some hours a shift; now and then builds pallets by hand, with up to about 15 kg | 15 | kg | FL-NL-STL",
"nl-side | Netherlands, reference function, warehouse worker who also drives a reach truck: looks sideways again and again while driving; charges the battery; scale C | 1 | strain | FL-NL-STL",
"nl-err | Netherlands, reach truck function: mistakes with goods, places or the truck cost time and customers; a good choice of places saves trips | 2 | effects | FL-NL-STL",
"br-nr11 | Brazil, NR-11: the operator is trained by the firm for the vehicle; carries a card with name and photograph at work; the card is valid for one year and renewed after a complete health examination paid by the employer; the vehicle has a horn | 1 | year | FL-BR-NR11",
"us-178 | United States, federal rule: formal instruction, practical exercises and an evaluation at the workplace before a worker drives alone; trainees only under direct supervision; a new evaluation at least every three years, and refresher training after an accident, a near miss or unsafe driving | 3 | years | FL-US-178",
"us-rules | United States, same rule, driving: nobody stands or passes under the raised forks; slow down and sound the horn where the view is blocked; if the load blocks the view, drive with the load behind; on slopes go slowly, with the load on the upper side above 10 % | 10 | % slope | FL-US-178",
"us-park | United States, same rule: a truck counts as unattended when the driver is 25 feet, about 7.6 metres, away or cannot see it; then forks down, controls neutral, power off, brakes on, wheels blocked on a slope | 7.6 | metres | FL-US-178",
"us-plate | United States, same rule: bridge plates between hall and lorry are secured before anybody drives over them, slowly and never beyond their rated load; high lift trucks have a guard over the driver, against small falling objects and not against a full load | 2 | protections | FL-US-178",
"uk-sep | United Kingdom, safety authority: people on foot and vehicles are kept apart, with separate routes, doors, crossings and barriers | 4 | measures | FL-UK-SEP",
"uk-fat | United Kingdom, average of five years: 22 workers a year killed by a moving vehicle, 17 % of all deaths at work; 30 % of the deaths in transport and storage, 48 % in waste and recycling | 22 / 17 / 30 / 48 | deaths a year / % / % / % | FL-UK-FAT",
"us-tasks | United States, truck operators: move levers and controls to lift and stack; place the forks under, over or around the load and secure it; check the load; weigh and label; clean and grease the vehicle, charge batteries, change gas cylinders | 5 | tasks | FL-US-ONET",
"us-ctx | United States, truck operators: protective equipment daily 100 %; open vehicle daily 85 %; time pressure daily 75 %; more than 40 hours a week 74 %; very hot or cold daily 68 %; exactness extremely important 68 %; an error would be extremely serious 63 %; contaminants daily 62 %; noise daily 53 %; minor cuts daily 47 % | 100 / 85 / 75 / 74 / 68 / 68 / 63 / 62 / 53 / 47 | % of answers | FL-US-ONET",
"us-emp | United States, employed industrial truck and tractor operators in 2025 | 765200 | employees | FL-US-ONET",
]
