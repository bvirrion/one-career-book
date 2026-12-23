import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="foundry-worker"; prefix="foundw"; title="Foundry worker"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal (which names the foundry operator); the foundry convention of the
state of São Paulo; BEML and BHEL; ASHE and the careers service for Britain. Looked for and not found: a current US foundry agreement with hourly rates (three
searches, 2026-12-22: one Canadian agreement of unknown date and job boards only), a federal grading standard for moulders (the address answers 404), a British
foundry agreement (one search: salary sites only), so percentiles are read as years for the US and Britain. BHEL's recruitment site did not answer; a list of
candidates by name for its foundryman posts was not opened. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `forgew`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('626B','other skilled operators: metal making, glass, building materials','Couleur fondeur; Malaxeur (fonderie)')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("d",(2914,2973,2996,3053,3144),"foundw:nl-place","group D")
es=es_met([(7,7),(6,6),(5,5),(5,5)],"foundw:es-place")
pt=pt_aim([(10,10),(9,9),(8,8),(7,7)],"foundw:pt-post")
_b="foundw:br-sp elec:br-13"
br=[(2100.94,2452.12,"month",13,2025,"A",_b,"Convention of the foundry industry, São Paulo unions, floors from January 2025, for firms of up to 350 employees and larger ones; 13 payments.","the floor"),
(2100.94,2452.12,"month",13,2025,"A",_b,"","the floor"),
(2163.97,2525.68,"month",13,2025,"E","foundw:br-est-5 indpay:br-imb-step "+_b,"","the floor raised by one grade of 3\\,\\%"),
(2228.89,2601.45,"month",13,2025,"E","foundw:br-est-10 indpay:br-imb-step "+_b,"","the floor raised by two grades of 3\\,\\%")]
globals()["in"]=in_psu("foundw:in-place")
id=id_sector("foundw",R,2538691,2538691,"foundw:id-klaten","foundw:id-klaten","The minimum wage of Klaten, the district of the Ceper foundries in Central Java, at entry.")
sa=sa_w("c","assistant technicians, among them workers of factories")
us=("51-4071","Foundry Mold and Coremakers",37160,41870,48110,57350,62640)
uk=[(24784.5,24784.5,"year","",2026,"E","foundw:uk-est-0 indpay:uk-floor","No British agreement or scale for foundries was found.","the legal minimum for a full-time year"),
(27270,27270,"year","",2025,"E","foundw:uk-est-2-3 forgew:uk-ashe-op","","the first quartile of metal machine operatives"),
(30000,30000,"year","",2026,"E","foundw:uk-est-5 foundw:uk-ncs-pay","","the careers service's figure for an experienced moulder"),
(30000,36690,"year","",2025,"E","foundw:uk-est-10 foundw:uk-ncs-pay forgew:uk-ashe","","that figure to the median of plate workers, smiths and moulders")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-IN-BHEL","IP-ID-JT")+[
("FR-CIDJ-FD","CIDJ, Opérateur / Opératrice en fonderie","https://www.cidj.com/s-orienter/metiers/operateur-operatrice-en-fonderie"),
("ES-BOE-MOL","Real Decreto 387/2011, Técnico en Conformado por Moldeo de Metales y Polímeros","https://www.boe.es/buscar/doc.php?id=BOE-A-2011-6712"),
("BR-ABC-FUN","Sindicato dos Metalúrgicos do ABC, Convenção Coletiva de Trabalho 2024/2025, Fundição","https://metalurgicos.org.br/noticias/convencao-coletiva-de-trabalho-2024-2025-fundicao/"),
("IN-DGT-FM","Directorate General of Training, Foundryman, Craftsmen Training Scheme","https://dgt.gov.in/sites/default/files/Foundryman_CTS2.0_NSQF-3.pdf"),
("US-ONET-MC","O*NET OnLine, Foundry Mold and Coremakers 51-4071.00","https://www.onetonline.org/link/details/51-4071.00"),
("US-ONET-PC","O*NET OnLine, Pourers and Casters, Metal 51-4052.00","https://www.onetonline.org/link/details/51-4052.00"),
("ONET-W-PC","O*NET OnLine, local wages 51-4052, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-4052.00"),
("UK-NCS-FM","National Careers Service, job profile Foundry moulder","https://nationalcareers.service.gov.uk/job-profiles/foundry-moulder"),
("UK-SE-0566","Skills England, Metal casting, foundry and patternmaking technician, ST0566","https://skillsengland.education.gov.uk/apprenticeships/st0566-v1-3"),
("ID-GEMA","Ministry of Industry, directorate for small and medium industry, magazine Gema Industri Kecil no. 75","https://ikm.kemenperin.go.id/storage/publication/gm-75.pdf"),
]
R+=[
"fr-place | France, national metalworking agreement: a foundry worker placed in classes 2 to 3 at entry, 3 to 4 after two years, 4 to 5 after five, 5 to 6 after ten, assumed by this book | 2--6 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a foundry worker placed in group D, assumed by this book | D | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 at entry, 6 after two years, 5 from five, assumed by this book | 7 / 6 / 5 | groups | IP-ES-MET",
"pt-post | Portugal, metalworking agreement: the foundry operator (operador de fundição) makes moulds by hand or machine for casting molten alloys; grades 7 to 10; the years for each grade are assumed by this book | 7--10 | grades | IP-PT-AIM10",
"br-sp | Brazil, foundry industry, convention 2024/2025 of the ABC metalworkers' union (state of São Paulo), 1 November 2024 to 31 October 2025, floors from January 2025: 2,100.94 in firms of up to 350 employees, 2,452.12 in larger ones; night work 35 % more | 2100.94--2452.12 | BRL a month | BR-ABC-FUN",
"br-est-5 | Estimate, Brazil, 5 years: the floors (foundw:br-sp) times one grade of 3 % (indpay:br-imb-step): 2,100.94 x 1.03; 2,452.12 x 1.03 | 2163.97--2525.68 | BRL a month | BR-ABC-FUN",
"br-est-10 | Estimate, Brazil, 10 years: the floors (foundw:br-sp) times two grades of 3 % (indpay:br-imb-step): x 1.0609 | 2228.89--2601.45 | BRL a month | BR-ABC-FUN",
"id-klaten | Indonesia, Klaten district (Central Java), minimum wage of 2026, for workers with less than one year of service | 2538691 | IDR a month | IP-ID-JT",
"id-ceper | Indonesia, Ceper in Klaten: 300 businesses that cast metal, up to 3,000 tonnes a month and 3,200 workers; manhole covers, hydrants, parts for ships, machines, trains, heavy equipment and cars | 300 / 3000 / 3200 | firms / tonnes a month / workers | ID-GEMA",
"in-place | India: no foundry worker's post was named in the pay pages read; this book uses operators and artisans in two public companies | 1 | assumption | IP-IN-BHEL",
"fr-cidj | France, foundry operator: makes half-finished pieces such as slabs and ingots or finished cast parts by hot processes; prepares the alloy and the equipment, checks the plant, watches each phase, corrects faults, first maintenance | 1 | statement | FR-CIDJ-FD",
"fr-cidj-skill | France, same sheet: production-planning software and technical drawings | 2 | skills | FR-CIDJ-FD",
"fr-cidj-where | France, same sheet: aircraft, space, cars, railways, machines, leisure and sports | 6 | sectors | FR-CIDJ-FD",
"fr-cidj-cond | France, same sheet: noise, heat of the molten metal, dust; at times work from an isolated cabin | 1 | statement | FR-CIDJ-FD",
"fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: the legal minimum | 1 | rule | FR-CIDJ-FD",
"fr-cidj-study | France, same sheet: open with a bac pro Fonderie; then BTS Fonderie; then a licence professionnelle in metallurgy, shaping of materials and welding; may become team leader | 3 | diplomas | FR-CIDJ-FD",
"es-title | Spain, Técnico en Conformado por Moldeo de Metales y Polímeros, grado medio: metals, plastics and composites | 2000 | hours | ES-BOE-MOL",
"es-jobs | Spain, same diploma, jobs: furnace operator, gravity casting technician, machine setter for injection and low pressure, casting machine operator, mould and core maker, moulder by hand or machine; also plastics and rubber machine operators | 8 | jobs | ES-BOE-MOL",
"es-tasks | Spain, same diploma: makes patterns, moulds and cores; casts in closed or open moulds; controls cooling and removal; trims, polishes and machines the castings; learns simulation of the filling | 1 | list | ES-BOE-MOL",
"in-cts | India, trade Foundryman: one year, 1,200 hours and 150 hours in a firm or on a project; after class 10; from 14 years; 24 trainees in a unit | 1200 / 150 / 24 | hours / hours / trainees | IN-DGT-FM",
"in-tasks | India, same trade: sieve, mix and test the sand; ram the mould, cut channels and gates; make and set cores for holes and hollows; line furnaces and ladles; melt; pour; knock out, clean (fettle) the casting; find defects | 1 | list | IN-DGT-FM",
"in-moulds | India, same trade: moulds of green sand, loam, CO2-hardened sand and pits in the floor; dies and centrifugal casting; cast iron, aluminium and other metals | 1 | list | IN-DGT-FM",
"us-tasks | United States, mould and core makers: sift and pack sand into mould halves by hand or pneumatic rammer; place the pattern, clamp the halves; spray parting agent; set the cores; clean and smooth; move moulds with a crane | 1 | list | US-ONET-MC",
"us-ctx | United States, mould and core makers: more than 40 hours a week 81; contaminants every day 97; very hot or cold every day 80; noise every day 74; protective equipment every day 100; standing almost all the time 79; small burns or cuts every day 55; time pressure every day 48 | 81 / 97 / 80 / 74 / 100 / 79 / 55 / 48 | % | US-ONET-MC",
"us-team | United States, same group: exactness very or extremely important 43 + 42; team work extremely or very important 52 + 25 | 85 / 77 | % | US-ONET-MC",
"us-pour | United States, pourers and casters: pour and regulate the flow from ladles; read gauges and watch the colour of the metal, adjust the furnace; clear metal and slag from nozzles; check that moulds are clean and coated; take samples; load metal and flux | 1 | list | US-ONET-PC",
"us-pour-team | United States, pourers and casters: put ladles, nozzles and crucibles in place or signal to other workers to do it; mould makers move moulds with cranes or signal to others | 1 | statement | US-ONET-PC",
"us-pour-gear | United States, pourers and casters: protective equipment every day | 100 | % | US-ONET-PC",
"us-pour-ctx | United States, pourers and casters: small burns, cuts or stings every day 76; contaminants every day 68 | 76 / 68 | % | US-ONET-PC",
"us-pour-pay | United States, pourers and casters of metal, May 2025: P10 38,480; P25 45,190; median 51,810; P75 61,700; P90 72,040 | 51810 | USD a year | ONET-W-PC",
"uk-ncs-pay | United Kingdom, careers service, foundry moulder: 23,000 starter to 30,000 experienced a year; 38 to 40 hours a week, between 8am and 6pm, on shifts | 23000--30000 | GBP a year | UK-NCS-FM",
"uk-ncs-tasks | United Kingdom, same profile: mix sand and clay, inject resin into sand for shell moulds, wax copies for investment casting, set furnaces, pour, clean castings with shot blasting and power tools, inspect; hot and physically demanding | 1 | list | UK-NCS-FM",
"uk-ncs-routes | United Kingdom, same profile: college course, apprenticeship, or direct application with experience in engineering, factory production or metal fabrication; level 2 apprenticeship usually with some GCSEs, level 3 with 5 GCSEs at grades 9 to 4 | 5 | GCSEs | UK-NCS-FM",
"uk-ncs-found | United Kingdom, same profile: foundation apprenticeship: 16 to 21 years, no specific qualifications; college courses in engineering operations give skills for a trainee job in a foundry | 16--21 | years | UK-NCS-FM",
"uk-ncs-next | United Kingdom, same profile: team leader, supervisor, quality control; with training welding, metal fabrication or industrial design | 1 | list | UK-NCS-FM",
"uk-app | England, apprenticeship Metal casting, foundry and patternmaking technician, level 3, under revision: 27 months without the assessment | 27 | months | UK-SE-0566",
"uk-app-opt | England, same apprenticeship: seven options: pattern and model making, methods development, material and process control, foundry production, furnace and ladle, post casting, inspection and quality | 7 | options | UK-SE-0566",
"uk-app-more | England, same apprenticeship: furnace and ladle: melting, control and transport of molten metal, energy efficiency; production: moulding, cores, die casting, investment casting; post casting: removal from the mould, fettling, heat treatment, repair, machining | 3 | options | UK-SE-0566",
"uk-app-new | England, same apprenticeship: patterns made with additive manufacturing, simulation software, complex automated equipment to maintain and control | 3 | techniques | UK-SE-0566",
"uk-est-0 | Estimate, United Kingdom, entry: the starter figure of the careers service (foundw:uk-ncs-pay) lies below the legal minimum, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24784.5 | GBP a year | UK-NCS-FM",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of metal machine operatives (forgew:uk-ashe-op) | 27270 | GBP a year | UK-NCS-FM",
"uk-est-5 | Estimate, United Kingdom, 5 years: the careers service's figure for an experienced moulder (foundw:uk-ncs-pay) | 30000 | GBP a year | UK-NCS-FM",
"uk-est-10 | Estimate, United Kingdom, 10 years: from that figure (foundw:uk-ncs-pay) to the median of plate workers, smiths and moulders (forgew:uk-ashe) | 30000--36690 | GBP a year | UK-NCS-FM",
]
