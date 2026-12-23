import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="refuse-collector"; prefix="refus"; title="Refuse collector"
intro="""Pay: city of Paris, first pay of its street and refuse workers, then INSEE unit 644A (France); municipal agreement, scale 5 (Netherlands); cleaning and refuse agreement of Majadahonda, 2026 (Spain); public service scale for operational assistants (Portugal); cleaning agreement of Teresina, 2026, with the 40 per cent for unhealthy work (Brazil); legal minimum for cleaning, central sphere (India); minimum wage of the city of Surakarta (Indonesia); Saudi class A; 53-7081 (United States), with the scale of the city of New York as an example; ASHE 9225 (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
i="refus:fr-paris"
fr=('684B','unskilled workers of sanitation and waste treatment','Eboueur; Ripeur; Agent de collectivité ramassage des ordures')  # 2026-12-23: survey band (notes, Stint 11)
i="parke:nl-tab"
nl=[(2472,2472,"month",12,2026,"A",i,"Municipal agreement, scale 5, July 2026; the scale is assumed, one step a year; many towns give the work to firms.","scale 5, step 0"),(2658,2760,"month",12,2026,"A",i,"","scale 5, steps 2 and 3"),(2965,2965,"month",12,2026,"A",i,"","scale 5, step 5"),(3476,3476,"month",12,2026,"A",i,"","scale 5, step 10")]
i="refus:es-maj refus:es-ant"
es=[(24088.92,24088.92,"year","",2026,"A",i,"Agreement for cleaning and refuse collection in Majadahonda, near Madrid, 2026, refuse worker by day; seniority of 5\\,\\% of base pay every two years, three times.","refuse worker"),
(24647,24647,"year","",2026,"A",i,"","with one seniority step"),(25205,25205,"year","",2026,"A",i,"","with two seniority steps"),(25763,25763,"year","",2026,"A",i,"","with three seniority steps")]
i="scipay:pt-ao elec:pt-14"
pt=[(934.99,934.99,"month",14,2026,"S",i,"Public service scale for operational assistants, 2026; the positions for the years are assumed; allowances for heavy and unhealthy work come on top; 14 payments.","position 1"),(934.99,983.00,"month",14,2026,"S",i,"","positions 1 to 2"),(1035.63,1035.63,"month",14,2026,"S",i,"","position 3"),(1074.56,1074.56,"month",14,2026,"S",i,"","position 4")]
i="refus:br-ter refus:br-terv elec:br-13"
br=[(2322.26,2322.26,"month",13,2026,"A",i,"Agreement for public cleaning in Teresina, 2026, refuse collector with 40\\,\\% for unhealthy work, one sum whatever the years; 13 payments." if k==0 else "","refuse collector, with 40\\,\\%") for k in range(4)]
globals()["in"]=in_day(prefix,R,840,"minw:in-clean","sweeping and cleaning in area A","Legal minimum in the central government's sphere for sweeping and cleaning in the largest cities, October 2026.")
id=id_veh(prefix,R,2570000,"veh:id-sol","Minimum wage of 2026 of the city of Surakarta, Central Java, at entry.")
sa=sa_w("a","an unskilled worker, the lowest group")
us=("53-7081","refuse and recyclable material collectors",33590,39080,49690,62020,75900)
us_note="Survey of employed refuse collectors in the whole country, 2025, read as years; the city of New York, which prints its own scale, pays far more."
uk=("9225","refuse and salvage occupations")
S=SS("MW-IN-SGC2","INSEE-BTS2023")+[
("VH-ID-JT","Governor of Central Java, minimum wages 2026 (as read for `veh`)","sources/ledger/study-vehicles.md"),
("RC-FR-PAR","City of Paris, La Ville de Paris recrute des éboueurs","https://www.paris.fr/pages/la-ville-de-paris-recrute-des-eboueurs-7819"),
("RC-FR-AVIS","City of Paris, recruitment notice for refuse and street workers, 2026","https://cdn.paris.fr/paris/2026/04/21/avis-de-recrutement-d-eboueur-2026-XH76.pdf"),
("RC-NL-STL","STL (sector institute), reference functions of drivers, refuse collection","https://stl.files.prepr.io/2lyrq9lj0541/chauffeursfuncties.pdf"),
("RC-NL-GEO","FNV and employers, Cao Grondstoffen, Energie en Omgeving, Services, 1 April 2024 to 31 March 2026","https://fnv.nl/getmedia/266a05ae-691f-4566-ad3b-7145f2af6e58/1771-grondstoffen-energie-en-omgeving-geo-services-cao-01-04-2024-tm-31-03-2026-v22072024.pdf?ext=.pdf"),
("RC-ES-MAJ","Boletín Oficial de la Comunidad de Madrid, 10 January 2026, agreement for street cleaning and refuse collection in Majadahonda","https://bocm.es/boletin/CM_Orden_BOCM/2026/01/10/BOCM-20260110-1.PDF"),
("RC-BR-TER","Collective agreement for public cleaning in Teresina, 2026","https://irp.cdn-website.com/f9ca31d9/files/uploaded/CCT+LIMPEZA+PUBLICA+CAPITAL+2026+REGISTRADA.pdf"),
("RC-UK-HSE","Health and Safety Executive, Transport in the waste industry","https://www.hse.gov.uk/waste/transport.htm"),
("RC-UK-STAT","Health and Safety Executive, Waste statistics in Great Britain, 2026","https://www.hse.gov.uk/statistics/assets/docs/waste-recycling.pdf"),
("RC-US-NYC","New York City Department of Sanitation, salary and benefits","https://www.nyc.gov/site/dsny/careers/sanitation-workers/salary-benefits.page"),
("RC-US-NYCH","New York City Department of Sanitation, hiring process","https://www.nyc.gov/site/dsny/careers/sanitation-workers/hiring-process.page"),
("RC-US-ONET","O*NET OnLine, Refuse and Recyclable Material Collectors 53-7081.00","https://www.onetonline.org/link/details/53-7081.00"),
]
R+=[
"fr-paris | France, city of Paris, refuse and street workers: about 2,032 a month gross at the start with allowances; rotating and unusual hours; 27 days of leave and 14 to 18.5 days in lieu of longer weeks | 2032 / 27 / 14--18.5 | EUR a month / days / days | RC-FR-PAR",
"fr-bts-drive | France, INSEE Base Tous salariés 2023, PCS-ESE 644A drivers of refuse lorries, full-time jobs held all year, median band of gross annual pay, all ages | 30000--34999 | EUR a year | INSEE-BTS2023",
"fr-work | France, city of Paris: collects refuse and bulky objects, sweeps and washes pavements, clears markets; in autumn dead leaves, in winter snow and ice; outdoors, in a team | 6 | tasks | RC-FR-AVIS",
"fr-140 | France, city of Paris: workers belong to one of 140 local workshops | 140 | workshops | RC-FR-AVIS",
"fr-exam | France, city of Paris: no diploma asked; written test of one hour with short questions and a route to find on a map; interview; practical tests of 10 to 20 minutes, against the clock, with carrying, loading and rolling a container; citizens of the European Union | 1 / 10--20 | hour / minutes | RC-FR-AVIS",
"nl-loader | Netherlands, reference function, loader for household refuse: collects bags, wheeled bins and bulky items, works the lift and the press, sweeps up what falls; signals to the driver by buzzer or hand; walks a clever line so that the lorry hardly stops; scale C | 5 | tasks | RC-NL-STL",
"nl-heavy | Netherlands, same function: two or three bags in one grip, many times a day; bulky items of up to about 35 kg; bins over kerbs and past parked cars; on and off the step at the back all day; about 40,000 km a year | 35 / 40000 | kg / km a year | RC-NL-STL",
"nl-risk | Netherlands, same function: crosses the street again and again; broken glass and knives in bags; exhaust, dust, smell and dirt; all weathers, in rain clothes | 4 | burdens | RC-NL-STL",
"nl-drive | Netherlands, reference functions: drivers of household refuse lorries scale C, drivers who also load scale D, drivers who collect and sort small hazardous waste scale E | 3 | scales | RC-NL-STL",
"es-maj | Spain, Majadahonda, table of 2026, a year: refuse worker by day 24,088.92, by night 25,652.15; driver 26,576.94; street cleaner 23,504.16 | 23504.16--26576.94 | EUR a year | RC-ES-MAJ",
"es-ant | Spain, same agreement: seniority of 5 % of base pay (930.28 a month) after every two years, three times, then 7 % every five years; derived with 12 payments: 46.51 x 12 = 558 a year for each step: 24,647; 25,205; 25,763 | 5 / 7 | % | RC-ES-MAJ",
"es-res | Spain, same agreement: a reserve of workers stands in for loaders and drivers; the reserve for drivers is filled in the order of an examination | 2 | reserves | RC-ES-MAJ",
"nl-firm | Netherlands, reference function, loader for business refuse: about 100 wheeled containers of up to 1,100 litres a day, some 500 fixed addresses a week such as restaurants, holiday parks, hospitals and offices; looks for chemicals and asbestos in the containers; helps the driver to reverse; hearing protection; scale B | 100 / 1100 / 500 | containers a day / litres / addresses a week | RC-NL-STL",
"nl-haz | Netherlands, reference function, driver for small hazardous waste: collects from firms, laboratories and dentists; checks packing, takes samples, weighs, labels and sorts; may refuse a load; keeps exact papers; needs the rules for dangerous goods | 4 | tonnes of load | RC-NL-STL",
"nl-geo | Netherlands, agreement for waste firms (GEO Services), table of April 2025: loaders in scale B, 2,768 to 2,943 a month; drivers who also load in scale D, 2,768 to 3,303 | 2768--3303 | EUR a month | RC-NL-GEO",
"nl-press | Netherlands, same loader function: watches that nobody of the team and no bystander gets under the lorry; a signal button at the back on both sides; usually one more loader in the team | 2 | buttons | RC-NL-STL",
"fr-up | France, city of Paris: the workers can rise in the hierarchy or change place and stay within the capital | 2 | moves | RC-FR-AVIS",
"es-35 | Spain, same agreement: 35 hours a week, 7 a day, with 10 minutes to wash at the end | 35 / 10 | hours / minutes | RC-ES-MAJ",
"br-ter | Brazil, Teresina, public cleaning, 2026: refuse collector 1,658.76 a month and 40 % for unhealthy work; driver 2,374.26 and 40 %; 44 hours a week; three collectors with every lorry for household refuse | 1658.76 / 40 / 3 | BRL a month / % / collectors | RC-BR-TER",
"br-terv | Brazil, derived: 1,658.76 x 1.40 = 2,322.26 | 2322.26 | BRL a month | RC-BR-TER",
"uk-people | United Kingdom, safety authority: every year people on foot are run over by refuse lorries or similar vehicles, often with fatal results; narrow streets, schools and stations need planning in advance | 1 | risk | RC-UK-HSE",
"uk-route | United Kingdom, same page: check each route, avoid the hours when schools begin and end, collect one side of the street at a time, reverse as little as possible, use mirrors, cameras and alarms, trained helpers for reversing | 6 | measures | RC-UK-HSE",
"uk-stat | United Kingdom, waste sector: 6 workers killed at work in the year to March 2026 (provisional), 5 a year on average; about 4,000 injured a year and 5,000 made ill by work | 6 / 5 / 4000 / 5000 | people | RC-UK-STAT",
"uk-ill | United Kingdom, waste sector: about 4.2 % of the workers had an illness caused by work | 4.2 | % of workers | RC-UK-STAT",
"us-nycx | United States, city of New York: extra pay for certain posts, and overtime, on top of the basic yearly pay | 2 | extras | RC-US-NYC",
"us-nyc | United States, city of New York, sanitation workers: first pay 47,752 a year; 95,316 after five and a half years; more for certain posts and for overtime | 47752 / 95316 | USD a year | RC-US-NYC",
"us-nych | United States, city of New York: written examination, place on a list, physical test, medical test, lorry licence of class A or B with the endorsement for tanks and air brakes; candidates are called in the order of the list when the department may hire | 6 | steps | RC-US-NYCH",
"us-tasks | United States, collectors: inspect the lorry, follow set routes, work the hoist and the press, dump at the disposal site, report faults, clean the lorry; tag containers to tell customers what is wrong; special rounds for food scraps, oil and electronics | 8 | tasks | RC-US-ONET",
"us-ctx | United States, collectors: protective equipment daily 99 %; outdoors in all weather daily 95 %; in a closed vehicle daily 90 %; more than 40 hours a week 64 %; same movements almost all the time 57 %; dangerous equipment daily 57 %; very hot or cold daily 56 %; time pressure daily 50 % | 99 / 95 / 90 / 64 / 57 / 57 / 56 / 50 | % of answers | RC-US-ONET",
"us-emp | United States, employed refuse and recyclable material collectors in 2025 | 156400 | employees | RC-US-ONET",
"us-med | United States, wages of refuse collectors, May 2025: lowest tenth 33,590, median 49,690, highest tenth 75,900 | 33590 / 49690 / 75900 | USD a year | RC-US-ONET",
]
