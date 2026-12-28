from offbase import *
slug='military-logistics-officer';pfx='milioffi';no=26;title='Military logistics officer'
caption='A logistics officer checks a delivery list with the team before lorries leave a depot.'
codes='ISCO-08 0110; O*NET-SOC 55-1019.00; SOC 2020 1161; PCS 334A; CNO-11 0011; CBO 0102-05'
shared="Officers for supply, transport and administration in the army, navy and air force; civilian logistics is in Books 2 and 10. Pay counts from the first post as an officer. Shared rows: study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`), army-officer.md, naval-officer.md, air-force-officer.md."
refused="reclutamiento.defensa.gob.es (robots.txt closed); army.mod.uk, sccd.royalnavy.mod.uk, recruitment.raf.mod.uk (403); aman.eb.mil.br, esslog.eb.mil.br (certificate errors); cporbh.eb.mil.br (connection reset); alu.army.mil (time out); pmpp-tni.mil.id page (404); BOE-A-2026-17524 (list of named persons, not opened)."
W='https://werkenbijdefensie.nl/vacatures/militaire-vacatures/'
sources=[
('FR-SENG-LOGT','Armée de Terre, job page, officier sous contrat logistique et transport','https://www.sengager.fr/tous-nos-postes/officier-sous-contrat-dencadrement-logistique-transports'),
('FR-SENG-LOGC','Armée de Terre, sengager.fr, Logistique de combat','https://www.sengager.fr/editos/logistique-de-combat'),
('FR-SENG-LOGD','Armée de Terre, sengager.fr, Logistique et transports','https://www.sengager.fr/emplois/domaines-specialites/logistique-et-transports'),
('NL-WBD-BT','Defensie, vacancy Officier Logistiek Bevoorrading & Transport (VWO), army',W+'officier-logistiek-bevoorrading-transport-vwo-e16143'),
('NL-WBD-BTH','Defensie, vacancy Officier Logistiek Bevoorrading & Transport (HBO/WO), army',W+'officier-logistiek-bevoorrading-transport-hbowo-e24781'),
('NL-WBD-LDV','Defensie, vacancy Officier Logistieke Dienst (VWO), navy',W+'officier-logistieke-dienst-vwo-e12343'),
('NL-WBD-LDH','Defensie, vacancy Officier Logistieke Dienst (HBO/WO), navy, November 2026',W+'officier-logistieke-dienst-hbowo-e12444'),
('NL-WBD-LUL','Defensie, vacancy Officier Logistiek (VWO), air force',W+'officier-logistiek-vwo-e12862'),
('NL-WBD-KMAR','Defensie, vacancy Officier Logistiek (HBO/WO), Marechaussee',W+'officier-logistiek-hbowo-e14001'),
('ES-BOE-8621','Boletín Oficial del Estado, BOE-A-2026-8621, entry to the supply corps (Cuerpos de Intendencia), April 2026','https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-8621'),
('ES-BOE-4073','Boletín Oficial del Estado, BOE-A-2024-4073, courses for the specialities of the second stage of the military career, February 2024','https://www.boe.es/buscar/doc.php?id=BOE-A-2024-4073'),
('PT-AM-N26','Academia Militar, Portugal, rules of the competition 2026/2027','https://academiamilitar.pt/images/concurso_admissao_2026_-_2027/Normas_do_concurso_AM_26_27_alteracao_25Jun26.pdf'),
('PT-AM-FAQ','Academia Militar, Portugal, frequent questions','https://academiamilitar.pt/admissao/perguntas-frequentes.html'),
('IN-PIB-DTC','Press Information Bureau, India, defence training centres, 2012','https://www.pib.gov.in/newsite/PrintRelease.aspx?relid=81173&reg=48&lang=2'),
('US-GOARMY-90A','U.S. Army, Logistics Officer','https://www.goarmy.com/careers-and-jobs/support-logistics/transportation-inventory/90a-logistics-officer'),
('US-DVIDS-QM','DVIDS, United States, The making of a quartermaster lieutenant, 30 August 2017','https://www.dvidshub.net/news/248158/making-quartermaster-lieutenant'),
('US-DVIDS-ALU','DVIDS, United States, pilot classes for a logistics basic officer course, 28 November 2018','https://www.dvidshub.net/news/301414/alu-conducts-pilot-classes-proposed-logistics-basic-officer-course'),
('US-UCCS-BR','Army ROTC, University of Colorado Colorado Springs, branch information','https://armyrotc.uccs.edu/about/branch-information'),
('US-AF-LRO','U.S. Air Force, Logistics Readiness Officer','https://www.airforce.com/careers/logistics-and-administration/logistics-readiness-officer'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','UK-AFPRB26','NL-AMB-DEF',
]
rows=[
('fr-lead','France, army, officer on contract for logistics and transport: leads a section of 15 to 30 people and is responsible for their training; exercises and missions in France and abroad; three years of study; one year at the academy of Saint-Cyr Coëtquidan, one month in a unit, up to 12 months in the speciality; posts in transport regiments and others; 45 days of leave','15--30; 3; 1; 12; 45','people; years; months; days','FR-SENG-LOGT'),
('fr-pay','France, army, officer on contract for logistics and transport: 2,618 euros gross a month after the first year in the regiment, single, without bonuses; up to 2.5 times on operations abroad; 2,618 x 12 = 31,416','2618; 2.5; 31416','EUR a month; times; EUR a year','FR-SENG-LOGT'),
('fr-goods','France, army, logistics and transport: food, spare parts, fuel and ammunition for the soldiers in every terrain; protection of the convoys','text','text','FR-SENG-LOGD'),
('fr-base','France, army, combat logistics: in a few days a camp that supplies itself is built on empty ground; road transport, energy and repair, supply chain, kitchens','text','text','FR-SENG-LOGC'),
('nl-task','Netherlands, army, officer for supply and transport: fuel, food, water, ammunition; plans, carries out and escorts road transport with lorries, fork-lifts and special vehicles; mobile drinking water, kitchens and showers; leads about 40 people; reports, contact with suppliers, stock system SAP; training and assessment of the staff','40','people','NL-WBD-BT'),
('nl-first','Netherlands, army, supply and transport: first post as platoon commander in a logistics company at Stroe; bachelor at the military academy for school leavers; 4,200 to 5,600 euros a month advertised','4200; 5600','EUR a month','NL-WBD-BT'),
('nl-grad','Netherlands, army, supply and transport, for graduates: short officers’ course in Breda, then the technical course for logistics','text','text','NL-WBD-BTH'),
('nl-navy','Netherlands, navy, logistics officer: supply and stock, personnel and money administration, catering and services of the fleet and the marines; first post as junior head of the logistics department on a ship, then posts on land and at sea in turn; training of four years and eleven months with a bachelor and time at sea','4; 11','years; months','NL-WBD-LDV'),
('nl-navyg','Netherlands, navy, logistics officer for graduates: training of one year and eleven months; the later posts follow the study: personnel, logistics, finance or law','1; 11','year; months','NL-WBD-LDH'),
('nl-air','Netherlands, air force, logistics officer: coordinates, plans and checks the flow of goods; posts in supply chain management, transport, purchasing, warehouses, services; base at Woensdrecht; bachelor of four years in military management, then a course of some months','4','years','NL-WBD-LUL'),
('nl-kmar','Netherlands, Marechaussee, logistics officer: head of support in a brigade; the right equipment on time; about 19 months of training: one year in Breda and seven months at the logistics training centre in Soesterberg','19; 1; 7','months; year','NL-WBD-KMAR'),
('es-places','Spain, supply corps, officers 2026: 91 places, 65 of them direct; army 27 career places and 8 on contract, navy 27 and 7, air and space force 20 and 2; no age limit for the career places, 30 on contract; contract of eight years','91; 65; 27; 8; 27; 7; 20; 2; 30; 8','places; age; years','ES-BOE-8621'),
('es-test','Spain, supply corps, test for members of the forces: 100 questions in two hours, among them the organisation of the money administration of the army','100; 2','questions; hours','ES-BOE-8621'),
('es-second','Spain: logistics is a speciality of the second stage of the officers’ career; such courses have at least 48 credits','48','credits','ES-BOE-4073'),
('pt-course','Portugal, military academy: military administration is one of the courses in military sciences; five years at the academy','5','years','PT-AM-FAQ'),
('pt-group','Portugal, military academy, competition 2026/2027: military administration is in the first group with infantry, artillery and cavalry; entrance grade of at least 120 of 200','120; 200','points','PT-AM-N26'),
('in-schools','India, list of defence training centres: College of Materials Management in Jabalpur, Army Service Corps in Bangalore','2','schools','IN-PIB-DTC'),
('us-goal','United States Army, logistics officer: maintenance, transport, supply and field services, so that soldiers get what they need','text','text','US-GOARMY-90A'),
('us-course','United States Army, basic course for quartermaster officers at Fort Lee, Virginia: 16 weeks, with members of the active army, the reserve and the National Guard in one class; among other parts one on water','16','weeks','US-DVIDS-QM'),
('us-pilot','United States Army, 2018: test of one course for maintenance, supply and transport officers instead of three, with more than 400 students; the three courses lasted 16 weeks and 4 days, 15 weeks and 2 days, 15 weeks and 3 days','400; 16; 4; 15; 2; 3','students; weeks; days','US-DVIDS-ALU'),
('us-corps','United States Army: quartermaster officers for food, water, fuel, spare parts and services in the field; transportation officers for movement by lorry, ship and aircraft, for example the loading of large ships or the supply of peacekeeping posts','text','text','US-UCCS-BR'),
('us-air','United States Air Force, logistics readiness officer: distribution and shipping, needs of the base, fuel, vehicles, loading of aircraft, budget rules; degree in logistics, economics, management, computer science, finance or engineering for petroleum or chemistry; Officer Training School of 8.5 weeks; 18 to 41 years','8.5; 18; 42','weeks; age','US-AF-LRO'),
('sa-gap','Saudi Arabia: no official page on the training or pay of logistics officers could be read','none','text','SA-PSAU-GEN'),
('id-gap','Indonesia: no official page on the logistics course of the army was read','none','text','ID-PP6'),
]
pay=off()
pay['fr']=("Pay the army publishes for the job; then junior officers of all forces, with bonuses, placed on years of service.",[y((31416,),2026,'S','base','milioffi:fr-pay')]+[y((v,),2024,'E','total',F,a,a+' of the junior officers','FR-HCECM25') for v,a in [(43058,'lowest tenth'),(52736,'lowest quarter'),(61873,'median')]])
pay['nl']=("Pay in the vacancy; then one step a year as a lieutenant, and captain; the personal budget of 16.33~\\% left out.",[p((4200,5600),2026,'S','milioffi:nl-first'),p((4332.64,4485.72),2026,'S','acaapay:nl-mil-off'),p((4836.12,),2026,'S','acaapay:nl-mil-off'),p((5404.11,5606.50),2026,'E','acaapay:nl-mil-capt','captain, third to fifth step assumed','captain with three to five years in the rank assumed','NL-AMB-DEF')])
people=('military logistics officers','organised and practical, good with numbers and with people; used to plans that change','30/72/50, 64/92/80, 42/82/62, 34/72/53, 11/44/26',111,12,109,12)
prompt=('logistics-officer-depot-lorries','On the wide yard of a depot in cold morning light, a man in his late thirties of Persian appearance in a plain green field jacket without badges holds a clipboard and talks with a woman of Polynesian appearance in a high-visibility vest beside two plain dark green lorries with open tarpaulins. A young man of Northern European appearance drives a fork-lift with a pallet of water bottles, and an older woman of Southeast Asian appearance ties down boxes of food on the loading area. Breath visible in the cold air, wet asphalt, a big hall with an open gate behind. Busy but calm. No weapons, no lettering, no numbers, no licence plates, no flags, no emblems.')
