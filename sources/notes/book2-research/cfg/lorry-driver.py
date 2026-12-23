import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="lorry-driver"; prefix="lorry"; title="Lorry driver"
intro="""Pay: legal minimum, then INSEE unit 641A (France); road haulage agreement 2026, scale D (Netherlands); road haulage agreement of the province of Guadalajara, tables 2026 (Spain); road haulage agreement 2026 with the pay for drivers away from the firm (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for skilled work, central sphere (India); sector minimum of the city of Cilegon for road haulage (Indonesia); Saudi class B; 53-3032 (United States); ASHE 8211 (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('641A','lorry drivers on long hauls','')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_goed([("D",1,1),("D",3,4),("D",6,6),("D",6,6)],"roadt:nl-chf","Road haulage agreement, January 2026; the sector's reference functions put drivers of containers and international general cargo in scale D; one step a year is assumed.")
i="lorry:es-gua"
es=es_mlog("mdrv","Agreement for logistics and parcels in the Madrid region, 2026, driver-mechanic, a year with the three extra payments; seniority as the agreement grants it; meals and nights away are paid apart.")
i="lorry:pt-year roadt:pt-tab roadt:pt-diu"
pt=[(v,v,"year","",2026,"A",i,"Road haulage agreement of 2026, driver of a lorry of 7.5 to 44 tonnes inside Portugal, with the supplement and the 48\\,\\% for work away from the firm, and seniority." if k==0 else "",l) for k,(v,l) in enumerate(((20914,"national driver"),(20914,"national driver"),(21412,"with one seniority payment"),(22409,"with three seniority payments")))]
br=br_road([(2956.92,"licence C or D"),(3245.96,"articulated lorry, licence E"),(3245.96,"articulated lorry, licence E"),(3732.81,"combination with 7 axles or more")],"Floors of the road haulage agreement for Guarulhos and Arujá, May 2026; the larger vehicle for the later years is assumed; 13 payments.")
globals()["in"]=in_day(prefix,R,1024,"minw:in-constr","skilled work in area A","Legal minimum in the central government's sphere for skilled work in the largest cities, October 2026; the grade is assumed, no pay table for lorry drivers was found.")
id=id_veh(prefix,R,5606670.54,"roadt:id-cil1","Sector minimum of 2026 of the port city of Cilegon for goods transport by road, at entry.","RT-ID-BAN")
sa=sa_w("b","a craftsman, the group of drivers")
us=("53-3032","heavy and tractor-trailer truck drivers",40140,47960,58640,69120,79380)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=("8211","large goods vehicle drivers")
S=SS("RT-ID-BAN","MW-IN-SGC2","INSEE-BTS2023")+[
("LD-UK-NCS","National Careers Service, Large goods vehicle driver","https://nationalcareers.service.gov.uk/job-profiles/large-goods-vehicle-driver"),
("LD-FR-TP","France compétences, professional title RNCP39796 for drivers of goods vehicles, and the title for all vehicles RNCP39795","https://www.francecompetences.fr/recherche/rncp/39795/"),
("LD-FR-BP","France compétences, bac pro RNCP40706 Conducteur routier de marchandises","https://www.francecompetences.fr/recherche/rncp/40706/"),
("LD-NL-STL","STL (sector institute), reference functions of drivers","https://stl.files.prepr.io/2lyrq9lj0541/chauffeursfuncties.pdf"),
("LD-ES-GUA","Boletín Oficial de la Provincia de Guadalajara, 5 February 2026, road haulage agreement, tables 2026","https://boletin.dguadalajara.es/boletin/pdf/pdf2026_298.pdf"),
("LD-PT-ANT","Boletim do Trabalho e Emprego no. 9 of 8 March 2026, road haulage agreement (ANTRAM)","https://bte.dgcp.mtsss.gov.pt/completos/2026/bte9_2026.pdf"),
("LD-US-ONET","O*NET OnLine, Heavy and Tractor-Trailer Truck Drivers 53-3032.00","https://www.onetonline.org/link/details/53-3032.00"),
]
R+=[
"es-gua | Spain, province of Guadalajara, road haulage, table of 2026, a year: driver-mechanic 20,740.45; driver 20,499.33; packer of removals and forklift hand 20,291.06; ordinary hand 20,128.19; head of traffic 21,149.16 to 22,037.01 | 20128.19--22037.01 | EUR a year | LD-ES-GUA",
"pt-61 | Portugal, road haulage agreement: drivers of vehicles above 7.5 tonnes who work away from the firm get 48 % of base pay, seniority and supplement on top, instead of ordinary overtime; supplement of 20.28 a month for 7.5 to 44 tonnes at home, 30.42 with nights in Spain, 50.70 beyond the peninsula | 48 / 20.28 / 30.42 / 50.70 | % / EUR a month | LD-PT-ANT",
"pt-year | Portugal, derived from the agreement (roadt:pt-tab, roadt:pt-diu, lorry:pt-61), national driver, a year: 14 x 1,014.02 + 13 x (20.28 + 48 % of 1,034.30) = 20,914; each seniority payment of 24.63 adds 14 x 24.63 + 13 x 48 % of 24.63 = 498.5: 21,412 with one, 22,409 with three; 13 months for the supplements are assumed; meals, night work and rest days worked come on top | 20914--22409 | EUR a year | LD-PT-ANT",
"pt-ex | Portugal, same agreement, printed example of a national driver with five seniority payments, a month with night work, loading and two rest days worked: 2,040.26; international driver 2,311.22 | 2040.26 / 2311.22 | EUR a month | LD-PT-ANT",
"uk-ncs | United Kingdom, large goods vehicle driver: 38 to 52 hours a week, with evenings and weekends; 27,000 for starters, 47,000 for experienced drivers | 38--52 / 27000 / 47000 | hours a week / GBP a year | LD-UK-NCS",
"uk-route | United Kingdom, same page: apprenticeship of around 1 year for licence C+E; or a course and the 4 parts of the CPC test; or a Skills Bootcamp of up to 16 weeks, with a car licence at entry and an interview with an employer at the end | 1 / 4 / 16 | year / parts / weeks | LD-UK-NCS",
"uk-tasks | United Kingdom, same page: plan deliveries and routes; check the vehicle and report problems; help to load and unload; keep records of deliveries and driving hours; watch traffic reports and change the route | 5 | tasks | LD-UK-NCS",
"uk-next | United Kingdom, same page: dangerous loads with the ADR certificate; special loads such as food; instructor or heavy vehicle technician; road transport manager; self-employed or a haulage firm of one's own | 5 | moves | LD-UK-NCS",
"fr-tp | France, professional title for drivers of all goods vehicles, level 3: vehicles above 3.5 tonnes, at home and abroad, all kinds of routes, in all weathers, by day and by night; checks vehicle and papers, coupling, loading, lashing and unloading, and counts the goods; drives economically | 3.5 | tonnes | LD-FR-TP",
"fr-bp | France, bac pro Conducteur routier de marchandises: long distances at home and abroad, weekends, holidays and nights, several days away; a foreign language, usually English; the licences B, C and CE are prepared and passed within the course | 3 | licences | LD-FR-BP",
"nl-beer | Netherlands, reference function, drinks on pallets: fixed runs between factories, wholesalers and distribution centres, an articulated lorry with about 28 tonnes, a few runs a day, about 75,000 km a year; sometimes long waits; stacks returned bags by hand, some dozens of times a day, up to about 15 kg; scale C | 28 / 75000 / 15 | tonnes / km a year / kg | LD-NL-STL",
"nl-meat | Netherlands, reference function, refrigerated meat at home and abroad: about 125,000 km a year; measures the temperature when in doubt, checks the cooling, drives bends with care because hanging meat has a high centre of gravity; pushes with up to 35 kg for short times; cleans the hold after every trip; scale E | 125000 / 35 | km a year / kg | LD-NL-STL",
"nl-lang | Netherlands, same function: deals with inspectors, slaughterhouse staff and, outside the European Union, customs; has to manage with foreign languages; often some time pressure | 3 | contacts | LD-NL-STL",
"us-tasks | United States, heavy truck drivers: check papers and load; inspect mechanical, safety and emergency equipment; couple and uncouple trailers, crank the landing gear; get signatures; keep logs; go to weigh stations; do small repairs on the road; secure the load with ropes, chains and covers | 8 | tasks | LD-US-ONET",
"us-ctx | United States, heavy truck drivers: closed vehicle daily 96 %; more than 40 hours a week 80 %; outdoors in all weather daily 76 %; protective equipment daily 67 %; irregular schedules 61 %; time pressure daily 60 %; sitting almost all the time 56 %; an error would be extremely serious 56 %; noise daily 49 %; very hot or cold daily 46 %; whole-body vibration daily 36 % | 96 / 80 / 76 / 67 / 61 / 60 / 56 / 56 / 49 / 46 / 36 | % of answers | LD-US-ONET",
]
