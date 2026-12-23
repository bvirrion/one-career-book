import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="delivery-driver"; prefix="deliv"; title="Delivery driver"
intro="""Pay: INSEE unit 643A (France); road haulage agreement 2026, scale C (Netherlands); logistics and parcels agreement of the Madrid region, 2026 (Spain); road haulage agreement 2026 (Portugal); road haulage floors for Guarulhos, 2026 (Brazil); legal minimum for semi-skilled work, central sphere (India); sector minimum of the district of Tangerang (Indonesia); Saudi class B; 53-3033 (United States); ASHE 8214 (United Kingdom)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("643A","delivery drivers and couriers")
fr_note="Median pay band of all delivery drivers and couriers in a survey of 2023, by age."
nl=nl_goed([("C",1,1),("C",3,4),("C",6,6),("C",6,6)],"deliv:nl-kc deliv:nl-sys","Road haulage agreement, January 2026; the sector's reference functions put van couriers in scale C; one step a year is assumed.")
es=es_mlog("mvan","Agreement for logistics and parcels in the Madrid region, 2026, driver of vans, a year with the three extra payments; seniority as the agreement grants it.")
pt=pt_road(941.60,"driver of light vehicles","Road haulage agreement, table of January 2026, driver of light vehicles; 14 payments; seniority after three, six and nine years.")
br=br_road([(2660.40,"driver with licence B")]*4,"Floor of the road haulage agreement for Guarulhos and Arujá, May 2026, one sum whatever the years; 13 payments.")
globals()["in"]=in_day(prefix,R,794,"minw:in-constr","semi-skilled work in area B","Legal minimum in the central government's sphere for semi-skilled work, area B, October 2026; no pay table for van drivers was found.")
id=id_veh(prefix,R,5252909,"roadt:id-tan2","Sector minimum of 2026 of the district of Tangerang, west of Jakarta, for forwarding and dispatch services, at entry.","RT-ID-BAN")
sa=sa_w("b","a craftsman, the group of drivers")
us=("53-3033","light truck drivers",30800,37270,44860,52310,80310)
uk=("8214","delivery drivers and couriers")
uk_note="Survey of all full-time delivery drivers and couriers, 2025; no first pay below the legal minimum. Self-employed drivers are not counted."
S=SS("RT-ID-BAN","MW-IN-SGC2")+[
("DD-UK-NCS","National Careers Service, Delivery van driver","https://nationalcareers.service.gov.uk/job-profiles/delivery-van-driver"),
("DD-FR-TP","France compétences, professional title RNCP41633 Conducteur livreur sur véhicule utilitaire léger","https://www.francecompetences.fr/recherche/rncp/41633/"),
("DD-US-ONET","O*NET OnLine, Light Truck Drivers 53-3033.00","https://www.onetonline.org/link/details/53-3033.00"),
("DD-NL-STL","STL (sector institute), reference functions of couriers, 2025","https://stl.files.prepr.io/4gprix1mddsk/koeriersfunctie-2025.pdf"),
]
R+=[
"uk-tasks | United Kingdom, delivery van driver: collect items from a warehouse; plan routes and arrange the items in the order of delivery; contact customers and update tracking systems; deliver, issue invoices and get signatures; record mileage and fuel; bring undelivered items back | 6 | tasks | DD-UK-NCS",
"uk-hours | United Kingdom, same page: 20 to 42 hours a week, with evenings and weekends; 20,000 pounds a year for starters, 27,000 for experienced workers | 20--42 | hours a week | DD-UK-NCS",
"uk-route | United Kingdom, same page: intermediate apprenticeship as express delivery operative or as urban driver, around 1 year, with some GCSEs; or a direct application, for which experience of warehouses or driving is useful but not always essential | 1 | year | DD-UK-NCS",
"uk-lic | United Kingdom, same page: the right licence for the vehicle; category C1 for a delivery lorry of 7.5 tonnes | 7.5 | tonnes | DD-UK-NCS",
"uk-self | United Kingdom, same page: self-employed drivers tend to be paid per delivery, so that pay can vary from month to month; they need their own vehicle and must check the insurance for the vehicle and for the goods | 3 | points | DD-UK-NCS",
"uk-next | United Kingdom, same page: delivery co-ordinator with a team of drivers; road transport manager; driver of cash and valuables, with a security licence and special training | 3 | moves | DD-UK-NCS",
"fr-tp | France, professional title delivery driver on a light commercial vehicle, level 3 | 3 | level | DD-FR-TP",
"fr-start | France, same title: at the start of the shift the driver checks the papers of vehicle and goods, the working order of the vehicle, its equipment and the digital devices, reads the instructions and reports what does not match | 5 | checks | DD-FR-TP",
"fr-load | France, same title: loads, spreads, wedges and lashes the goods along the route; warns the customer of the arrival; hands over, fills in the papers and has them signed; may exchange crates and pallets, assemble or start up an appliance and take an old one back | 7 | tasks | DD-FR-TP",
"fr-cond | France, same title: hours may be early or late; the route can cause stress; loading and delivering ask for good physical condition; the driver watches out for crime | 4 | points | DD-FR-TP",
"fr-self | France, same title: drivers who deliver to private homes often work in very small firms or are self-employed | 2 | statuses | DD-FR-TP",
"fr-emp | France, same title: parcel and express carriers, and industrial or trading firms with transport of their own, such as post and pharmacy supply | 4 | employers | DD-FR-TP",
"fr-dis | France, same title: the driver takes the needs of customers with a disability into account; eco-driving is part of the work | 2 | points | DD-FR-TP",
"nl-bike | Netherlands, reference function of the bicycle courier: delivers documents and medicines by cargo bike, electric or with a trailer; scale B | 1 | scale below the van | DD-NL-STL",
"nl-kc | Netherlands, reference function of the direct courier in a town: 40 to 60 express items a day, 5 to 15 trips, a van with a load of up to 1,000 kg and licence B; about 55,000 km a year; plans the route, checks numbers and damage, has the right person sign; scale C | 40--60 / 1000 / 55000 | items a day / kg / km a year | DD-NL-STL",
"nl-load | Netherlands, same function: parcels of up to 30 kg only now and then; the same posture at the wheel every day, in and out of the van all the time, stairs, and weather; a fixed time for the orders taken | 30 | kg | DD-NL-STL",
"nl-sys | Netherlands, reference function of the courier on a fixed route: 40 to 60 stops, shops, institutions and firms all over the country, about 80,000 km a year; takes returns back; finds a way around faults and closed roads; scale C | 40--60 / 80000 | stops / km a year | DD-NL-STL",
"nl-int | Netherlands, same document: couriers on international trips stand in scale D or E | 2 | scales | DD-NL-STL",
"us-tasks | United States, light truck drivers: check loads against the papers; load and unload; inspect tyres, lights, brakes, oil and water; read maps; collect payments; keep logs; report delays and accidents; change tyres or bulbs on the road | 8 | tasks | DD-US-ONET",
"us-ctx | United States, light truck drivers: in a closed vehicle daily 85 %; constant contact with others 79 %; more than 40 hours a week 72 %; outdoors in all weather daily 71 %; hands busy almost all the time 63 %; time pressure daily 56 %; protective equipment daily 52 %; contaminants daily 40 %; very hot or cold daily 35 % | 85 / 79 / 72 / 71 / 63 / 56 / 52 / 40 / 35 | % of answers | DD-US-ONET",
"us-kg | United States, the group ends below 26,001 pounds of total weight, which is 11.8 tonnes | 11.8 | tonnes | DD-US-ONET",
"us-emp | United States: 1,068,500 employees as light truck drivers in 2025 | 1068500 | employees | DD-US-ONET",
"us-walk | United States, same group: customers and the public extremely important 59 %; walking or running for more than half of the time or almost all of it 50 % | 59 / 50 | % of answers | DD-US-ONET",
]
