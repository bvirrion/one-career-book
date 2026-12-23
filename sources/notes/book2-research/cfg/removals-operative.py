import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="removals-operative"; prefix="remov"; title="Removals operative"
intro="""Pay: legal minimum, then INSEE unit 676B (France); road haulage agreement, scales B to D, with the sector's reference functions for removals (Netherlands); road haulage agreement of Guadalajara, 2026, hand and packer of removals (Spain); road haulage agreement, driver's helper (Portugal); road haulage agreement for Guarulhos, helper and stower (Brazil); legal minimum for loading, central sphere (India); minimum wage of the district of Cilacap (Indonesia); Saudi class A; BLS 53-7062 (United States); ASHE 9253 as the nearest group (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('676B','removals workers who do not drive, unskilled','Déménageur; Aide déménageur')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_goed([("B",1,1),("C",3,4),("D",6,6),("D",6,6)],"remov:nl-scale","Road haulage agreement, January 2026; the sector's reference functions put a helper in scale B, an assistant in C and a full removals worker in D; the years at each step are assumed.")
i="lorry:es-gua"
es=[(20128.19,20128.19,"year","",2026,"A",i,"Road haulage agreement of the province of Guadalajara, table of 2026: ordinary hand, then packer of removals; the change after two years is assumed.","ordinary hand")]+[(20291.06,20291.06,"year","",2026,"A",i,"","packer of removals")]*3
pt=pt_road(937,"driver's helper","Road haulage agreement, table of January 2026, driver's helper; 14 payments; seniority after three, six and nine years.")
br=br_road([(2108.03,"helper"),(2108.03,"helper"),(2490.34,"stower"),(2490.34,"stower")],"Floors of the road haulage agreement for Guarulhos and Arujá, May 2026: helper, then stower; the change is assumed; 13 payments.")
globals()["in"]=in_day(prefix,R,840,"minw:in-clean","loading and unloading in area A","Legal minimum in the central government's sphere for loading and unloading in the largest cities, October 2026.")
id=id_veh(prefix,R,2773184,"veh:id-cil","Minimum wage of 2026 of the district of Cilacap, a port on the south coast of Java, at entry.")
sa=sa_w("a","an unskilled worker, the lowest group")
us=("53-7062","hand labourers and material movers",31270,36090,40240,46920,55140)
us_note="Wages of hand labourers and material movers in May 2025, the group that takes in furniture movers."
uk=("9253","delivery operatives, the nearest group")
S=SS("RT-ID-BAN","MW-IN-SGC2","INSEE-BTS2023","VH-ID-JT")
S=[s for s in S if s[0]!="RT-ID-BAN"]+[
("RE-FR-CAP","France compétences, RNCP37895 CAP Déménageur sur véhicule utilitaire léger","https://www.francecompetences.fr/recherche/rncp/37895/"),
("RE-NL-STL","STL (sector institute), reference functions of removals","https://stl.files.prepr.io/6uro2jwl8kyk/verhuisfuncties.pdf"),
("RE-ES-COR","Boletín Oficial de la Provincia de Córdoba, 6 February 2026, road haulage agreement","https://bop.dipucordoba.es/visor-pdf/06-02-2026/BOP-A-2026-260.pdf"),
("RE-UK-NCS","National Careers Service, Removals worker","https://nationalcareers.service.gov.uk/job-profiles/removals-worker"),
("RE-US-ONET","O*NET OnLine, Laborers and Freight, Stock, and Material Movers, Hand 53-7062.00","https://www.onetonline.org/link/details/53-7062.00"),
]
R+=[
"fr-cap | France, CAP for removals with a light van, level 3: works for private people and firms with a padded van, sometimes with a trailer or a furniture lift; prepares packing, taking apart and putting together, handling and carrying; takes charge of the goods; hands vehicle and material back | 3 | level | RE-FR-CAP",
"fr-serv | France, same diploma: service is part of the job; punctuality, dress, road safety, rules on working and rest times | 4 | rules | RE-FR-CAP",
"fr-gen | France, same diploma: also general subjects such as French, history and geography, and mathematics; a special activity is driving a forklift of category 3 | 3 | parts | RE-FR-CAP",
"nl-scale | Netherlands, reference functions of removals: helper scale B, assistant C, removals worker D, export packer D, foreperson E, site manager F | 6 | posts | RE-NL-STL",
"nl-help | Netherlands, helper: carries goods from house to van and back under supervision; knows the hoist, the furniture lift and the low trolley, and how to lift; careful at the open window; trustworthy, since the work is in other people's homes | 3 | aids | RE-NL-STL",
"nl-asst | Netherlands, assistant: packs kitchenware, books, linen and clothes; takes furniture apart and puts it together; codes the goods after a fixed system; fills in inventory and damage report; has the trade's diploma for assistants and a safety certificate | 4 | tasks | RE-NL-STL",
"nl-mover | Netherlands, removals worker: also glass, clocks, works of art, lamps and musical instruments; loads, stows and secures; decides the order of loading; repairs small damage such as dents and loose parts; drives the van; now and then leads one or two others | 2 | people | RE-NL-STL",
"nl-export | Netherlands, export packer: packs for sea containers, air freight boxes and export crates; papers in Dutch or English | 3 | kinds | RE-NL-STL",
"nl-fore | Netherlands, foreperson: leads a team of about 5, looks at the place, decides the approach and the equipment; needs a diploma as foreperson and one in first aid | 5 | people | RE-NL-STL",
"nl-site | Netherlands, site manager of removals: large or special moves with several teams, up to about 15 people, also to neighbouring countries | 15 | people | RE-NL-STL",
"nl-heavy | Netherlands, same functions: lifts with a force of up to about 20 kg many dozens of times a day, now and then up to about 40 kg; awkward shapes; stands, walks, bends and reaches all day; in all weathers; dusty or greasy goods; some risk at the open window; about 35,000 km a year in the van | 20 / 40 / 35000 | kg / kg / km a year | RE-NL-STL",
"nl-client | Netherlands, same functions: adapts to ever new customers and puts oneself in their place; speaks Dutch well enough to agree on the work | 2 | skills | RE-NL-STL",
"es-pack | Spain, Córdoba agreement, packer of removals: carries out a move, packs and prepares, takes apart and puts together, carries furniture, pictures, clothes, pianos, safes and machines up and down, loads vans and containers at homes, stations, ports and warehouses, sets up the lifting gear, may stand in for the foreperson | 5 | tasks | RE-ES-COR",
"nl-own | Netherlands, removals worker: carries out standard moves independently, usually as one of a team; answers for the damage that could have been avoided; sees to the rules on safe work | 3 | duties | RE-NL-STL",
"nl-stores | Netherlands, same functions: inventory, storage report and damage report are the papers of a move | 3 | papers | RE-NL-STL",
"nl-warn | Netherlands, foreperson and site manager: guide and instruct the team, correct where needed, stay tactful with customers and offices; the site manager hires extra people or equipment | 4 | duties | RE-NL-STL",
"fr-fork | France, same diploma: checks papers, vehicle, coupling and load before the start | 4 | checks | RE-FR-CAP",
"es-hand | Spain, same agreement: in removals firms the helpers work under the packers and assist them | 1 | rule | RE-ES-COR",
"uk-min | United Kingdom, derived: legal minimum 12.71 an hour (minw:uk-nlw) x 40 hours x 52 weeks = 26,437 a year, above the 26,000 of the careers service | 26437 | GBP a year | RE-UK-NCS",
"es-insp | Spain, same agreement, inspector of removals firms: studies the move beforehand, values it, may agree the contract, checks how it was carried out | 4 | tasks | RE-ES-COR",
"es-over | Spain, same agreement: staff finish a move that was begun before the end of the ordinary day, as overtime within the legal limit | 1 | rule | RE-ES-COR",
"es-carp | Spain, same agreement: removals firms may have a carpenter for crates and for the wooden parts of a move | 1 | post | RE-ES-COR",
"uk-ncs | United Kingdom, removals worker: 40 to 45 hours a week, evenings and weekends; 22,000 for starters, 26,000 for experienced workers | 40--45 / 22000 / 26000 | hours a week / GBP a year | RE-UK-NCS",
"uk-tasks | United Kingdom, same page: checks instructions with customers and lists the items; removes sofas, tables, beds, carpets and kitchen appliances; takes large pieces apart; packs, loads, secures; drives, unloads; fills in inventories for goods sent overseas | 7 | tasks | RE-UK-NCS",
"uk-route | United Kingdom, same page: level 2 apprenticeship as removals operative, or a direct application with training on the job and no particular qualifications; licence of category C1 for vans of 3.5 to 7.5 tonnes an advantage, a lorry licence above that | 2 / 3.5 / 7.5 | level / tonnes | RE-UK-NCS",
"uk-next | United Kingdom, same page: supervisor, co-ordinator or manager; office or exhibition removals; a removals or house clearance firm of one's own | 5 | moves | RE-UK-NCS",
"us-ctx | United States, hand movers of goods: contaminants daily 84 %; protective equipment daily 80 %; outdoors in all weather daily 76 %; hands in use almost all the time 74 %; more than 40 hours a week 62 %; exactness extremely important 58 %; same movements almost all the time 45 % | 84 / 80 / 76 / 74 / 62 / 58 / 45 | % of answers | RE-US-ONET",
"us-secure | United States, same page: fits braces, padding and straps so that nothing shifts; ties labels to containers | 3 | aids | RE-US-ONET",
"us-emp | United States, employed hand labourers and material movers in 2025 | 2940300 | employees | RE-US-ONET",
]
