import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="warehouse-operative"; prefix="wareh"; title="Warehouse operative"
intro="""Pay: INSEE unit 653A (France); road haulage agreement 2026, scale B (Netherlands); logistics and parcels agreement of the Madrid region, 2026 (Spain); road haulage agreement 2026, goods checker (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for loading and unloading, central sphere (India); sector minimum of the city of Cilegon for warehouses (Indonesia); Saudi class A; 53-7065 (United States); ASHE 9252 (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("653A","skilled warehouse workers")
nl=nl_goed([("B",1,1),("B",3,4),("B",6,6),("B",6,6)],"wareh:nl-log","Road haulage agreement, January 2026; the sector's reference functions put logistics workers in scale B; one step a year is assumed.")
es=es_mlog("mhan","Agreement for logistics and parcels in the Madrid region, 2026, ordinary hand, a year with the three extra payments; seniority as the agreement grants it.")
pt=pt_road(935,"goods checker","Road haulage agreement, table of January 2026, goods checker; 14 payments; seniority after three, six and nine years.")
br=br_road([(1870.20,"stockroom assistant"),(2013.64,"dispatch assistant"),(2490.34,"stower"),(2625.59,"goods checker")],"Floors of the road haulage agreement for Guarulhos and Arujá, May 2026; the order of the posts over the years is assumed; 13 payments.")
globals()["in"]=in_day(prefix,R,704,"minw:in-clean","loading and unloading in area B","Legal minimum in the central government's sphere for loading and unloading in middle-sized cities, October 2026.")
id=id_veh(prefix,R,5566663.21,"roadt:id-cil2","Sector minimum of 2026 of the port city of Cilegon for warehouses and cargo handling, at entry.","RT-ID-BAN")
sa=sa_w("a","an unskilled worker, the lowest group")
us=("53-7065","stockers and order fillers",30110,34450,37330,44650,49260)
uk=("9252","warehouse operatives")
S=SS("RT-ID-BAN","MW-IN-SGC2")+[
("WO-UK-NCS","National Careers Service, Warehouse worker","https://nationalcareers.service.gov.uk/job-profiles/warehouse-worker"),
("WO-UK-LIFT","Health and Safety Executive, Manual handling at work, good handling technique","https://www.hse.gov.uk/msd/manual-handling/good-handling-technique.htm"),
("WO-UK-MH","Health and Safety Executive, Manual handling at work","https://www.hse.gov.uk/msd/manual-handling/index.htm"),
("WO-FR-TP","France compétences, professional title RNCP40498 Préparateur de commandes en entrepôt","https://www.francecompetences.fr/recherche/rncp/40498/"),
("WO-NL-STL","STL (sector institute), reference functions of physical distribution","https://stl.files.prepr.io/3f3f6lkgo5d3/physical-distribution.pdf"),
("WO-NL-SBB","S-BB, qualification file Logistics, profile Logistiek medewerker","https://kwalificatie-mijn.s-bb.nl/Details/DownloadDocument/1249133"),
("WO-UK-MSD","Health and Safety Executive, Work-related musculoskeletal disorders statistics, 2026","https://www.hse.gov.uk/statistics/assets/docs/msd.pdf"),
("WO-US-ONET","O*NET OnLine, Stockers and Order Fillers 53-7065.00","https://www.onetonline.org/link/details/53-7065.00"),
]
R+=[
"uk-ncs | United Kingdom, warehouse worker: 40 to 48 hours a week; 21,000 for starters, 30,000 for experienced workers; some jobs are temporary or seasonal | 40--48 / 21000 / 30000 | hours a week / GBP a year | WO-UK-NCS",
"uk-route | United Kingdom, same page: apprenticeships of about one year as supply chain warehouse operative or express delivery sortation hub operative, level 2; or a direct application, where qualifications may not be needed; employers often train on the forklift after the probation period | 1 / 2 | year / level | WO-UK-NCS",
"uk-tasks | United Kingdom, same page: receives deliveries; inspects papers and looks for damaged or missing items; moves goods with lifting equipment; checks stock; packs, wraps and loads | 5 | tasks | WO-UK-NCS",
"uk-next | United Kingdom, same page: team leader, shift supervisor, warehouse manager; distribution and delivery | 4 | moves | WO-UK-NCS",
"uk-lift | United Kingdom, safety authority, lifting: plan the lift; feet apart; load close to the waist with its heavy side to the body; no twisting; turn with the feet; look ahead; put down first and adjust afterwards | 7 | points | WO-UK-LIFT",
"uk-mh | United Kingdom, safety authority: the law sets no fixed weight limit; employers avoid dangerous lifting where they can, assess what is left and reduce the risk, for instance with lifting aids | 3 | duties | WO-UK-MH",
"fr-tp | France, professional title for order pickers in a warehouse, level 3: takes goods from stock, builds stable packages and pallets, labels them; drives low trucks of the categories 1A and 1B; gets orders on a terminal and confirms them; puts mistakes right or reports them | 3 | level | WO-FR-TP",
"fr-test | France, same title, examination: an order of whole boxes on one or more mixed pallets with a truck whose forks rise to 1.20 metres at most; wrapping and labelling | 1.20 | metres | WO-FR-TP",
"fr-cond | France, same title: mostly standing; loads of all sizes and weights; noise, dust or temperatures below zero by the kind of goods; early, late or rotating shifts | 4 | conditions | WO-FR-TP",
"nl-voice | Netherlands, reference function, order picker by voice: a headset gives the place; the worker reads back the code and the number; items of up to about 10 kg go into a box and along a roller track; walks, stands and reaches a large part of the day; scale A | 10 | kg | WO-NL-STL",
"nl-log | Netherlands, reference function, logistics worker: unloads, loads, sorts, packs, clicks or screws parts together, adds labels and instructions; loads of up to about 15 kg; draughts and weather at the door; some risk from trucks and hand tools; rush orders; monotony in long series; scale B | 15 | kg | WO-NL-STL",
"nl-err | Netherlands, same function: an error may only show later, and costs customers and repairs | 1 | risk | WO-NL-STL",
"nl-rack | Netherlands, reference function, warehouse worker with a reach truck: lifts boxes of up to about 20 kg in and out of racks; answers questions about stock differences; scale C | 20 | kg | WO-NL-STL",
"nl-lead | Netherlands, reference function, working foreman of a warehouse: divides the work of about 10 people, guides them, checks the lists and lends a hand; scale D | 10 | people | WO-NL-STL",
"nl-mbo | Netherlands, vocational qualification Logistiek medewerker, level 2: receiving and storing, collecting and working on orders, sending | 2 | level | WO-NL-SBB",
"uk-msd | United Kingdom, painful muscles and joints caused by work, average of three years to March 2026: 1,890 per 100,000 workers in transport and storage, 1,180 in all industries | 1890 / 1180 | cases per 100,000 | WO-UK-MSD",
"nl-scan | Netherlands, reference function, order picker with scanner: one order for each pallet or roll cage; an electric pallet truck; compares goods with the label; reports breakage and low stock; lifts goods of up to about 10 kg many dozens of times a day; scale A | 10 | kg | WO-NL-STL",
"nl-lead2 | Netherlands, same foreman: divides the work so that people do not get in each other's way; solves routine problems without asking; corrects and instructs | 3 | tasks | WO-NL-STL",
"nl-mbod | Netherlands, same qualification file: the work is physically heavy in spite of all aids and means of transport; one warehouse may serve several customers, each with storage rules of its own; health, environment and hygiene rules apply | 3 | points | WO-NL-SBB",
"us-tasks | United States, stockers and order fillers: receive and count; compare invoices with the goods; mark items with tags and labels; fill shelves and racks; take inventory; read orders for numbers, sizes, colours and quantities; put away damaged items; answer customers | 8 | tasks | WO-US-ONET",
"us-ctx | United States, stockers and order fillers: heated or cooled rooms daily 82 %; standing almost all the time 68 %; constant contact with others 68 %; walking for more than half the time or almost all of it 77 %; bending or twisting for more than half the time or almost all of it 72 %; same movements almost all the time 43 %; more than 40 hours a week 36 %; time pressure daily 27 % | 82 / 68 / 68 / 77 / 72 / 43 / 36 / 27 | % of answers | WO-US-ONET",
"us-emp | United States, employed stockers and order fillers in 2025 | 2804300 | employees | WO-US-ONET",
]
