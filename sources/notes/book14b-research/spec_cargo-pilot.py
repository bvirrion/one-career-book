exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
SLUG='cargo-pilot'; PRE='cargpil'; NO=14
NAME='cargo pilot'; TITLE='Cargo pilot'; CHART='a cargo pilot'
CODES='ISCO-08 3153; O*NET-SOC 53-2011; SOC 2020 3511; CBO 2153-05'
IMG=('cargo-pilot-loading','A cargo pilot checks the loading of a freighter at night.',"""A freighter aircraft at night on a floodlit apron, its large side cargo door open, a pallet of plain wrapped boxes on a raised loader. In the foreground a cargo pilot, a man of about forty-five of South-East Asian appearance with an ordinary natural face, not any real person, stands in a high-visibility vest over a white shirt and dark trousers, ear defenders over his ears, holding a plain clipboard and looking up at the door. A ground worker, a woman in overalls, high-visibility vest, helmet and ear defenders, stands beside the loader. Wet concrete reflects the lights. No readable text, no screen, no logo, no brand, no flag, no insignia, aircraft painted plain white.""")
GLANCE=[('The job','Flies freight, parcels and mail between airports, often at night. [[us-what, us-night]]'),
('Route in','Commercial licence from a flight school, then flight hours as an instructor or on small aircraft, then a freight airline. [[us-route, uk-wa]]'),
('Licence','Required: commercial or airline transport licence, instrument rating, class 1 medical certificate. [[uk-wa, in-bd]]'),
('Pay',''),
('Hours','Nights, blocks of duty away from home, then days off in a row. [[uk-one, us-work]]'),
('Status','Employee of a freight or parcel airline. [[us-what, uk-one]]')]
NOTES="""Pay counts from the first post as co-pilot of a freight airline. Shared rows: `minw`, `teach:sa-prof-wage`, `finapay:id-grad`, `scipay:sa-g8`, `bls:airline-and-commercial-pilots`; rows `airlpil:*` and `helipil:in-*`.
No agreement for the pilots of a Spanish freight airline is in the BOE (searches: Swiftair, Cygnus Air, Gestair; only ground staff and mechanics). The Dutch agreement is the text published by the union AVV.
Not read or not used: fnv.nl agreement of 2021 (404); careers.klm.com (connection closed by the server); careers.fedex.com/pilots, atlasairworldwide.com, ameriflight.com (404); jobs-ups.com (no text); flightdeckfriend.com (403); aviationjobs.me (certificate expired); cdc.gov (403); pilotsglobal.com, payscale, glassdoor; pilotjobsinternational.com (aggregator, opened, its figures not used)."""
SOURCES={
'US-CAU-CARGO':('California Aeronautical University, Cargo pilot (freight pilot), 2026','https://calaero.edu/become-a-pilot/commercial-pilots/transportation-infrastructure-careers/cargo-pilot-freight-pilot/'),
'US-ONET-532011':ON('53-2011','airline pilots, copilots and flight engineers'),
'US-CFR-121503':('Cornell Law School, Legal Information Institute, 14 CFR 121.503, flight time limitations: pilots','https://www.law.cornell.edu/cfr/text/14/121.503'),
'UK-ONE-FO':('One Air, Pilots -- First Officers, vacancy at East Midlands Airport','https://oneair.aero/job_listings/pilots-first-officers/'),
'UK-WA-23':('Aircrew Network, West Atlantic, non type-rated first officer, 26 July 2023','https://aircrewnetwork.com/job/west-atlantic-united-kingdom-12-non-type-rated-first-officer/'),
'UK-NCS-AIR':('National Careers Service, Airline pilot','https://nationalcareers.service.gov.uk/job-profiles/airline-pilot'),
'NL-KLM-CARGO':('AVV, agreement on the collective agreement for KLM cargo pilots 2024/2025','https://alternatiefvoorvakbond.nl/f/files/inline/documenten/cao-teksten/2024-05-01-cao-akkoord-cao-klm-cargo-vliegers-2024-2025-madjoe-akkoord.pdf'),
'FR-ASL-19':('Maitredata, company agreement of ASL Airlines France for pilots, 2019','https://www.maitredata.com/app/accords-entreprise/asl-airlines-france-sa/56114'),
'PT-RYR-23':('Company agreement between Ryanair and SPAC, pilots, 2023 (scale of airlpil:pt-pay)','https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/AE%20-%20RYANAIR%20E%20O%20SPAC_2023.pdf'),
'BR-CCT-REG':('Sindicato Nacional dos Aeronautas, agreement for regular aviation 2025/2026','https://aeronautas.org.br/wp-content/uploads/2026/01/2025.12.30-CCT-25-26-AERONAUTAS-para-site-1.pdf'),
'IN-BDART':('Blue Dart Aviation, Senior First Officer B737-800, Bengaluru','https://www.bluedartaviation.com/jobs/senior-first-officer-b737-800-flight-operations/'),
'AE-ETIHAD-F':('Etihad Airways, Freighter First Officer B777, vacancy','https://jobs.smartrecruiters.com/EtihadAirways5/744000123428260-freighter-first-officer-b777'),
'FP-ID-JT':('Shared row finapay:id-grad, estimate for a graduate in Indonesia','sources/ledger/study-9b-pay.md'),
}
ROWS=[
('us-what','United States: cargo pilots carry packages, mail, medical supplies and industrial equipment by air; duties: inspection before the flight, weather and flight plan, flying, radio, systems, fuel, balance and securing of the cargo, paperwork and reports','text','text','US-CAU-CARGO'),
('us-night','United States: often at night, because many shipping companies deliver overnight','text','text','US-CAU-CARGO'),
('us-work','United States: regional, domestic and long-haul routes; some pilots are home every day, others travel for several days; aircraft from the Cessna Caravan and ATR 72 to the Boeing 777F','text','text','US-CAU-CARGO'),
('us-route','United States: school diploma, private licence, instrument rating, commercial licence, multi-engine rating, airline transport certificate for airline freight; experience as flight instructor, regional, charter or military pilot; a college degree helps but is not always required','text','text','US-CAU-CARGO'),
('us-pay','United States, cargo pilots, estimates of a university for flying: entry 60,000 to 100,000; middle of the career 120,000 to 200,000; captain of a large freight airline above 250,000','60000--100000; 120000--200000; 250000','USD a year','US-CAU-CARGO'),
('us-duty','United States, supplemental operations: at most 8 hours of flight in 24 hours without rest, 16 hours of rest after more than 8 hours, one free day in seven, 100 flight hours in 30 days, 1,000 in a year','8; 16; 1; 100; 1000','hours; days','US-CFR-121503'),
('us-ctx','United States, survey of airline pilots: an error would be extremely serious 77 %; time pressure every day 72 %; sitting almost all the time 74 %','77; 72; 74','%','US-ONET-532011'),
('us-style','United States, work styles rated highest: attention to detail, caution and self-control, each 100 of 100','100','score','US-ONET-532011'),
('uk-one','United Kingdom, One Air, freight airline with Boeing 777: first officer 78,000 a year; fixed roster of 20 days of duty and 10 days free, or 16 and 8; 108 pounds of allowance for 24 hours away; 33 days of leave','78000; 20; 10; 16; 8; 108; 33','GBP; days','UK-ONE-FO'),
('uk-one2','United Kingdom, One Air: extra pay for flight hours beyond 60 in a calendar month','60','hours','UK-ONE-FO'),
('uk-one-req','United Kingdom, One Air: full airline licence, class 1 medical certificate, at least 1,500 flight hours, experience on wide-body aircraft preferred','1500','hours','UK-ONE-FO'),
('uk-wa','United Kingdom, West Atlantic, July 2023: first officer without type rating from 34,721 a year plus allowances; commercial or airline licence, theory of the airline licence, multi-crew course, instrument rating, class 1 medical certificate, at least 70 hours in command','34721; 70','GBP a year; hours','UK-WA-23'),
('uk-wa2','United Kingdom, West Atlantic: the company pays the type course under a credit agreement of 24 months; 28 days of leave; home base within 90 minutes; able to swim 25 metres and to leave the aircraft by escape rope','24; 28; 90; 25','months; days; minutes; metres','UK-WA-23'),
('uk-sfo','United Kingdom, West Atlantic: senior first officer by the earlier of two years of service, 500 hours in a multi-pilot crew or the full airline licence','2; 500','years; hours','UK-WA-23'),
('uk-wa3','United Kingdom, West Atlantic, duties: safety of aircraft, cargo and occupants; follow procedures; report problems of airworthiness; keep to the roster and the flight time limits','text','text','UK-WA-23'),
('uk-cap','United Kingdom, airline pilot, experienced; captain usually three to five years after the full licence','150000; 3; 5','GBP a year; years','UK-NCS-AIR'),
('nl-pay','Netherlands, KLM cargo pilots, monthly pay from 1 July 2024 by yearly step: first officer step 0 4,109.77, step 2 6,280.22, step 3 6,965.65, step 5 8,137.40, step 10 10,580.47; captain step 10 12,243.22','4109.77; 6280.22; 6965.65; 8137.40; 10580.47; 12243.22','EUR a month','NL-KLM-CARGO'),
('nl-top','Netherlands, KLM cargo pilots, step 16: first officer 13,515.21, captain 15,471.25; increases of 14.7 % in March 2024 and 3 % in July 2024','13515.21; 15471.25; 14.7; 3','EUR a month; %','NL-KLM-CARGO'),
('nl-hol','Netherlands, KLM cargo pilots: holiday allowance of 8 % on the monthly pay','8','%','NL-KLM-CARGO'),
('nl-payy','Netherlands, computed, monthly pay x 12.96 (12 months and 8 %): 53,263; 81,392 and 90,275; 105,461; 137,123 and 158,672','53263; 81392; 90275; 105461; 137123; 158672','EUR a year','NL-KLM-CARGO'),
('nl-night','Netherlands, KLM cargo pilots, night flight from Nairobi to Amsterdam: number of such flights with a single crew limited for each pilot, 5 or 6 in the year of the agreement','5; 6','flights','NL-KLM-CARGO'),
('fr-pay','France, ASL Airlines France (freight and passengers), guaranteed monthly pay in 2019: co-pilot 3,695.15 in the first six months, 3,926.78 in the next; 4,619.07 after 2 years, 4,780.51 after 3; 4,948.08 after 4; 5,496.18 after 10; captain of class C5 7,950.36','3695.15; 3926.78; 4619.07; 4780.51; 4948.08; 5496.18; 7950.36','EUR a month','FR-ASL-19'),
('fr-top','France, ASL, highest classes in 2019: co-pilot 5,877.14 after 15 years, captain 9,442.83 after 21','5877.14; 9442.83; 15; 21','EUR a month; years','FR-ASL-19'),
('fr-payy','France, computed, x 13 (year-end bonus of one twelfth): 48,037 and 51,048; 60,048 and 62,147; 64,325; 71,450 and 103,355','48037; 51048; 60048; 62147; 64325; 71450; 103355','EUR a year','FR-ASL-19'),
('fr-night','France, ASL: hours of flight at night count 50 % more in the monthly account of activity; a snack is served on every night duty','50','%','FR-ASL-19'),
('pt-base','Portugal, Ryanair, passenger pilots: 36,000; 48,000 to 50,000; 51,500; 51,500 to 96,500','36000; 48000; 50000; 51500; 96500','EUR a year','PT-RYR-23'),
('br-pay','Brazil, regular aviation 2025/2026, passengers and freight, lowest monthly pay: co-pilot 6,069.34; captain 11,643.24','6069.34; 11643.24','BRL a month','BR-CCT-REG'),
('in-bd','India, Blue Dart Aviation, senior first officer on the freighter Boeing 737-800: airline licence, instrument rating, class 1 medical certificate, at least 500 flight hours, 25 years of age','500; 25','hours; years','IN-BDART'),
('in-duty','India, Blue Dart Aviation, duties of the first officer: read the checklists, keep the radio watch, report positions, obtain the weather, navigate, take over when the commander is unfit; senior first officers are prepared for the post of captain','text','text','IN-BDART'),
('ae-pay2','United Arab Emirates, Etihad, conditions: 2,500 flight hours with 1,500 on multi-crew aircraft and 1,000 on a Boeing, or 3,000 hours with 2,000 on a wide-body Boeing; below 50 years of age; English level 4','2500; 1500; 1000; 3000; 2000; 50; 4','hours; years','AE-ETIHAD-F'),
('ae-pay','United Arab Emirates, Etihad, first officer on the Boeing 777 freighter: basic pay 216,000 dirhams a year, working pattern of 175 days, from 2,500 flight hours, below 50 years of age','216000; 175; 2500; 50','AED a year; days; hours; years','AE-ETIHAD-F'),
]
RYR=[36000,(48000,50000),51500,(51500,96500)]
rF=64325/73801
sv=sa_vals(232140)
PAY=[]
add(PAY,'fr',[(48037,51048),(60048,62147),64325,(71450,103355)],'A','fr-pay fr-payy',year=2019,note='Scale of 2019 of an airline with freight and passengers; at ten years from co-pilot to captain.')
add(PAY,'nl',[53263,(81392,90275),105461,(137123,158672)],'A','nl-pay nl-hol nl-payy',year=2024,note='Cargo pilots of KLM; at ten years from first officer to captain.')
add(PAY,'es',sc([(48037,51048),(60048,62147),64325,(71450,103355)],17094/22768.20),'E','fr-payy minw:es-smi minw:fr-smic',note='No agreement of a Spanish freight airline is published.',method='French freight scale times the ratio of the two minimum wages')
add(PAY,'pt',sc(RYR,rF),'E','pt-base fr-payy airlpil:fr-payy',basis='base',note='No agreement of a Portuguese freight airline is published.',method='pay of passenger pilots times the French ratio of freight to regional passenger pilots')
add(PAY,'br',['6069.34','6069.34','6069.34',('6069.34','11643.24')],'A','br-pay',period='month',per=13,year=2025,basis='base',note='Lowest pay in regular aviation; at ten years from co-pilot to captain.')
add(PAY,'in',[int(round(x*232140/123220*rF,-3)) for x in (150000,229000,308000,387500)],'E','airlpil:in-est-0 helipil:in-ahp helipil:in-lev fr-payy airlpil:fr-payy',period='month',per=12,note='No published pay could be read.',method='estimate for passenger pilots times the French ratio of freight to regional passenger pilots')
add(PAY,'id',sc(id_vals(232140),rF),'E','finapay:id-grad airlpil:id-est-0 fr-payy',period='month',per=13,basis='base',note='No published pay could be read.',method='estimate for passenger pilots times the French ratio of freight to regional passenger pilots')
add(PAY,'sa',sc(sv,220560/12/float(sv[2] if not isinstance(sv[2],tuple) else sv[2][0])),'E','ae-pay scipay:sa-g8',period='month',per=12,note='No published pay could be read.',method='basic pay of a freight pilot in the United Arab Emirates, converted, at five years; the other points by the steps of grade 8 of the civil service')
PAY+=[('us','0',60000,100000,'year','',2026,'G','total','us-pay','University for flying; at ten years the national median in courier and express companies.',''),
('us','2-3',100000,120000,'year','',2026,'E','total','us-pay','','between the ranges for entry and for the middle of the career'),
('us','5',120000,200000,'year','',2026,'G','total','us-pay','',''),
('us','10',334930,334930,'year','',2025,'O','total','bls:airline-and-commercial-pilots','',''),
('uk','0',34721,34721,'year','',2023,'G','base','uk-wa','Vacancies of two freight airlines; at ten years an experienced airline pilot.',''),
('uk','2-3',56360,56360,'year','',2026,'E','base','uk-wa uk-one','','half-way between the two vacancies'),
('uk','5',78000,78000,'year','',2026,'G','base','uk-one','',''),
('uk','10',150000,150000,'year','',2026,'G','base','uk-cap','','')]
EST={'es':('@m: x 17,094/22,768.20','FR-ASL-19'),'pt':('@m: x 64,325/73,801','PT-RYR-23'),
'in':('@m: x 64,325/73,801','FR-ASL-19'),'id':('@m: x 64,325/73,801','FP-ID-JT'),
'sa':('@m: 216,000 x 3.75/3.6725 = 220,560','AE-ETIHAD-F'),'us':('@m','US-CAU-CARGO'),'uk':('@m','UK-ONE-FO')}
MEASURE="""Pay before tax, counted from the first post as co-pilot of a freight airline. France and the Netherlands show the scale of one airline each, the French one from 2019. The British cells come from vacancies and from the national career guide. Allowances for nights away are not included. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='cargo pilots'; SHORT='pilots'
PEOPLE=('28/70/49, 54/88/73, 24/67/45, 28/69/48, 12/46/27',(110,11,105,12),'the same licences as passenger pilots; night work in a small crew with little contact with customers; caution and self-control rated highest')
FLOW=([('a',0,0,'Commercial\\\\ licence'),('b',1,0,'Instructor or pilot\\\\ of small aircraft'),('c',2,0,'Co-pilot of a\\\\ freight airline'),('d',3,0,'Captain')],[('a','b'),('b','c'),('c','d')],'us-route, uk-wa, in-duty','The usual way in. Some freight airlines hire holders of a new licence directly.')
RW=('4.3cm','4.6cm')
ROUTE=[
('fr','\\loc{pilote de ligne, fret}','about two years','airline licence theory, aircraft type course','fr-pay, airlpil:fr-course'),
('nl','\\loc{vrachtvlieger}','none found','commercial licence and type course','nl-pay'),
('es','\\loc{piloto de carga}','none found','commercial licence','airlpil:es-level'),
('pt','\\loc{piloto de carga}','none found','commercial licence','pt-base'),
('br','\\loc{piloto de avião cargueiro}','approved theory course and flying','first-class medical certificate','airlpil:br-lic'),
('in','first officer, freighter','500 flight hours for the senior post','airline licence, 25 years','in-bd'),
('id','\\loc{penerbang kargo}','diploma of 4 years or shorter course','school leavers','airlpil:id-school'),
('sa','cargo pilot','none found','none found on an official page','ae-pay'),
('us','cargo or freight pilot','licences step by step, then hours','school diploma','us-route'),
('uk','first officer, freighter','70 hours in command to \\num{1500} hours','commercial or airline licence','uk-wa, uk-one-req'),
]
PLACES=[
('fr','ASL Airlines France, freight and passengers','no figure found','fr-pay'),
('nl','KLM cargo pilots, Schiphol','no figure found','nl-pay'),
('es','freight airlines','no figure found','airlpil:es-level'),
('pt','freight airlines','no figure found','pt-base'),
('br','airlines of the sector agreement','no figure found','br-pay'),
('in','Blue Dart Aviation, Bengaluru and Chennai','from 500 hours and 25 years','in-bd'),
('id','aviation polytechnic, Curug','24 new diploma students (2025)','airlpil:id-school'),
('sa','freight airlines of the region','from \\num{2500} hours in the Emirates','ae-pay'),
('us','large parcel airlines and small regional carriers','airline certificate for large carriers','us-route'),
('uk','One Air; West Atlantic, East Midlands Airport','from 70 or \\num{1500} hours','uk-one-req, uk-wa'),
]
MAP=(['Co-pilot','Senior co-pilot','Captain','Training captain'],['Airline pilot','Flight\\\\ instructor','Flight\\\\ dispatcher','Safety\\\\ manager'],'in-duty, us-route, us-work','Common moves. Dashed: neighbouring jobs.')
BODY=r"""
# The job
Cargo pilots fly parcels, mail, medical supplies and machines between airports. They hold the same licences as the pilots of passenger aircraft and carry no passengers. [[us-what, uk-one-req]]
* Before the flight. The crew inspects the aircraft, studies weather and route, and calculates fuel. [[us-what]]
* Load. The pilots make sure that the freight is balanced and fastened. [[us-what]]
* In flight. One pilot flies; the other reads checklists, navigates and keeps the radio. [[in-duty, us-what]]
* After landing. Flight papers are completed and technical problems are reported. [[us-what, uk-wa3]]
P Night. Many shipping companies promise delivery by the next morning, so cargo pilots often fly at night. ASL Airlines in France counts each night hour as one and a half hours in the monthly account of activity. [[us-night, fr-night]]
P Aircraft. The range goes from the single-engine Cessna Caravan and the turboprop ATR 72 to the long-haul Boeing 777. Routes are regional, national or intercontinental. Some pilots are home every day, and others travel for several days. [[us-work]]
P Load and balance. Before departure the pilots check the distribution of the cargo and the amount of fuel against the limits for weight and balance. They also make sure that the freight is secured. The aircraft and its cargo stay their responsibility until the end of the flight. [[us-what, airlpil:us-task2, uk-wa3]]
P First officer. Blue Dart in India describes the post in detail. The first officer reads the checklists, keeps the radio watch, obtains the weather and reports every deviation from the route. When the commander becomes unfit, the first officer takes over. [[in-duty]]
P Different from the airline pilot. The airline pilot (\cref{ch:airline-pilot}) carries passengers and works with a cabin crew. The cargo pilot flies more at night and deals with loaders instead. [[us-night, us-what]]
P Different from the flight dispatcher. The dispatcher (\cref{ch:flight-dispatcher}) prepares the route and the fuel on the ground. The pilot reviews that plan, checks weather and load once more, and flies it. [[us-what, airlpil:us-task2]]
!people
# A working day
A night duty of two flights on a medium-sized freighter, from the duties listed by British, Indian and American sources. [[us-what, in-duty, uk-wa3]]
T 20.30. The two pilots meet in the crew room and read the weather and the flight plan. They order fuel for a detour round a storm. [[us-what]]
T 21.15. The co-pilot inspects the outside of the aircraft. Eleven containers are pushed in through the side door, and the captain compares the load sheet with the limits. [[us-what]]
T 22.05. Take-off. The co-pilot reads the checklist, reports positions and asks for the weather at the destination. [[in-duty]]
T 23.50. Landing at the sorting hub. The containers go to the belts, and the crew rests in a quiet room for three hours. [[us-night]]
T 3.20. A new load arrives late. The balance has changed, and the pilots calculate the take-off speeds again. [[us-what]]
T 5.45. Approach to the home base in fog, by instruments. The co-pilot calls out the heights. [[in-duty]]
T 6.20. The captain writes a report about a door sensor. Both pilots drive home and sleep during the day. [[uk-wa3]]
# Routes in
The way starts at a flight school, as for every professional pilot. The usual sequence is private licence, instrument rating, commercial licence and rating for several engines. [[us-route]]
!flow
!route
P First hours. Many American cargo pilots worked first as flight instructors, for regional or charter companies, or in the armed forces. A university degree helps and is not always required. [[us-route]]
P Direct entry. West Atlantic in the United Kingdom took co-pilots without a type rating, with a commercial licence and at least 70 hours in command. The company paid the type course under a credit agreement of 24 months. [[uk-wa, uk-wa2]]
P Large aircraft. One Air asks for the full airline licence and at least \num{1500} flight hours, preferably on wide-body aircraft. Etihad wants \num{2500} hours for its Boeing 777 freighters. [[uk-one-req, ae-pay]]
P United States. A flying university lists the licences in this order: private licence, instrument rating, commercial licence, rating for several engines and, for airline freight, the airline transport certificate. Large carriers such as FedEx and UPS stand at the end of this way. [[us-route, us-what]]
P France. A co-pilot of ASL Airlines, which carries freight and passengers, needs the same course as other airline pilots. The national school teaches it in about 24 months. [[fr-pay, airlpil:fr-course]]
P India. Blue Dart hires senior first officers from 500 flight hours and 25 years of age, with the airline licence. They are prepared for the post of captain. [[in-bd, in-duty]]
# How selective it is, and where to study
There is no school for cargo pilots alone. Selection takes place at the flight school and again at the freight airline, which counts flight hours and types of aircraft. [[us-route, uk-one-req]]
P Hours. The demands rise with the size of the aircraft: 70 hours in command for a British turboprop or Boeing 737, 500 hours in India, \num{1500} for a long-haul freighter in Britain. [[uk-wa, in-bd, uk-one-req]]
P Limits of age. Etihad hires freight pilots below 50 years of age, with at least \num{1000} hours on any Boeing aircraft or a longer record on large ones. Blue Dart sets a minimum of 25 years. [[ae-pay2, in-bd]]
P Health and fitness. A class 1 medical certificate is always required. West Atlantic also asks its pilots to swim 25 metres and to leave the aircraft by an escape rope. [[uk-wa, uk-wa2]]
P Qualities. American specialists give attention to detail, caution and self-control the highest scores for all airline pilots. British freight airlines add teamwork and strict respect of procedures. [[us-style, uk-one-req, uk-wa3]]
!places
# Pay by experience
!pay
P Netherlands. The freight pilots of KLM have their own scale. A first officer begins at \eur{4109.77} a month and reaches \eur{10580.47} at step ten. A captain at the same step earns \eur{12243.22}, and \eur{15471.25} at step 16. The scale had risen by 14.7 per cent in March 2024. [[nl-pay, nl-top]]
P France. ASL Airlines paid co-pilots \eur{3695.15} a month in the first half-year and \eur{4948.08} after four years. The highest class of captains received \eur{9442.83} after 21 years. The figures date from 2019. [[fr-pay, fr-top]]
P United Kingdom. West Atlantic offered \gbp{34721} to beginners in 2023. One Air pays \gbp{78000} on the Boeing 777, and it pays more when a month exceeds 60 flight hours. [[uk-wa, uk-one, uk-one2]]
P United States. A flying university estimates \usd{60000} to \usd{100000} at the start and \usd{120000} to \usd{200000} later. The official median in courier and express companies was \usd{334930}, more than in passenger airlines. [[us-pay, bls:airline-and-commercial-pilots]]
P Gulf. Etihad offers a basic pay of \num{216000} dirhams a year for 175 working days. The Saudi estimate starts from this figure. [[ae-pay]]
P Brazil. The sector agreement protects freight and passenger pilots alike, with at least \brl{6069.34} a month for a co-pilot. [[br-pay]]
# Working conditions
* Rosters. One Air gives fixed blocks of 20 days of duty and ten free days, or 16 and eight. [[uk-one]]
* Limits. American supplemental carriers may plan eight flight hours in 24 without a rest. The month ends at 100 hours, the year at \num{1000}, and one day in seven is free. [[us-duty]]
* Night. Dutch cargo pilots may fly the night route from Nairobi with a single crew only five or six times a year. [[nl-night]]
* Leave. One Air grants 33 days a year and West Atlantic 28. [[uk-one, uk-wa2]]
* Meals. ASL Airlines serves a snack on every night duty. [[fr-night]]
* Away from home. One Air adds \gbp{108} for each 24 hours on duty away from the base. West Atlantic wants its pilots to live within 90 minutes of theirs. [[uk-one, uk-wa2]]
* Sitting. Three quarters of American airline pilots sit almost all the time. [[us-ctx]]
* Pressure. Seventy-two per cent of American airline pilots work under time pressure every day, and 77 per cent call an error extremely serious. [[us-ctx]]
# Where it leads
!map
P Captain. The senior first officer at Blue Dart is trained for command. British pilots usually become captains three to five years after the full licence. [[in-duty, uk-cap]]
P Senior first officer. At West Atlantic the title comes after two years of service, 500 hours in a crew of several pilots or the full licence, whichever is first. [[uk-sfo]]
P Larger aircraft. With enough hours, pilots of small freighters can apply to airlines with wide-body jets. Captains of large American freight airlines earn more than \usd{250000}. [[us-work, us-pay]]
P Passenger airlines. Freight airlines hire pilots from regional passenger companies. The licences are the same, so a change in the other direction needs only the type course of the new airline. [[us-route, uk-one-req, airlpil:in-stip]]
"""
RELATED=[('Airline pilot','airline-pilot','flies passengers on scheduled routes.'),
('Flight instructor','flight-instructor','teaches at a flight school, often the first post of a cargo pilot.'),
('Flight dispatcher','flight-dispatcher','plans the route and the fuel on the ground.'),
('Airport ground agent','airport-ground-agent','handles passengers, baggage and freight at the airport.'),
('Helicopter pilot','helicopter-pilot','carries people and loads without a runway.')]
