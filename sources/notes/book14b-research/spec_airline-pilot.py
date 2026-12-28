exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
SLUG='airline-pilot'; PRE='airlpil'; NO=13
NAME='airline pilot'; TITLE='Airline pilot'; CHART='an airline pilot'
CODES='ISCO-08 3153; O*NET-SOC 53-2011; SOC 2020 3511; CBO 2153-05'
IMG=('airline-pilot-cockpit','A captain and a co-pilot prepare the cockpit of an airliner before departure.',"""The cockpit of a parked airliner seen from behind the two seats, soft daylight through the windscreen, an airport apron out of focus outside. On the left a captain, a woman of about fifty of Indian appearance in a plain white shirt with a dark tie, reaches to the overhead panel. On the right a co-pilot, a man of about thirty of West African appearance in the same plain shirt, holds a printed checklist without readable text. Both wear light headsets and have ordinary natural faces, not any real person. The instrument screens show only soft abstract lines and no readable characters. No logo, no brand, no flag, no insignia, no stripes that identify an airline.""")
GLANCE=[('The job','Flies passengers on scheduled routes in a crew of two, as co-pilot first and as captain later. [[us-task, uk-prog]]'),
('Route in','Integrated course of about two years at a flight school, then the type course of an airline. [[fr-course, in-aa]]'),
('Licence','Required everywhere: a commercial licence at first, the airline transport licence to become captain. [[uk-prog, us-atp]]'),
('Pay',''),
('Hours','At most 900 flight hours a year in Europe and 60 hours of duty in seven days; nights away from home. [[eu-ftl, uk-place]]'),
('Status','Employee of an airline under a pilots\' agreement; seniority decides the level of pay. [[es-level, fr-pay]]')]
NOTES="""Pay counts from the first post as co-pilot after the airline's type course. Shared rows: `minw`, `teach:sa-prof-wage`, `teach:us-cps-prof`, `finapay:id-grad`, `scipay:sa-g8`, `bls:airline-pilots-hours`; helicopter rows `helipil:in-fresh`, `helipil:in-ahp`, `helipil:us-wage`.
The French scale is the one printed in an agreement of a regional airline of the Air France group, republished by Maitredata from the public base of company agreements; names of signatories are removed there.
Not read or not used: vacatureplaats.nl (closed by robots.txt); werkzoeken.nl, pilotsglobal.com (403); aviationcv.com (page empty without scripts); transavia.recruitee.com (vacancy gone); vacancy.klm.com (post filled), so no Dutch scale; news and blogs on pilots' pay in the Netherlands, India, Indonesia and Saudi Arabia; wageindicator (barred); payscale."""
SOURCES={
'US-ONET-532011':ON('53-2011','airline pilots, copilots and flight engineers'),
'US-CFR-61159':('Cornell Law School, Legal Information Institute, 14 CFR 61.159 and 61.153, airline transport pilot certificate','https://www.law.cornell.edu/cfr/text/14/61.159'),
'UK-NCS-AIR':('National Careers Service, Airline pilot','https://nationalcareers.service.gov.uk/job-profiles/airline-pilot'),
'UK-CAA-ATPL':('UK Civil Aviation Authority, Airline transport pilot licence for aeroplanes','https://www.caa.co.uk/commercial-industry/pilot-licences/aeroplanes/airline-transport-pilot-licence-for-aeroplanes/'),
'UK-ASHE-25R':('Office for National Statistics, ASHE 2025 revised, table 14, SOC 3511','data/derived/uk_ashe2025r_t14.csv'),
'EU-FTL-83':('legislation.gov.uk, Regulation (EU) No 83/2014, flight and duty time limitations','https://www.legislation.gov.uk/eur/2014/83/data.html'),
'FR-ENAC-EPLS':('ENAC, notice of the competition EPL/S, airline pilot, 2026','https://concours.enac.fr/concours/c13608/N_fr_NOTICE_EPLS_2026.pdf'),
'FR-HOP-25':('Maitredata, company agreement of HOP! for pilots, scale from 1 June 2024','https://www.maitredata.com/app/accords-entreprise/hop/323017'),
'ES-VUELING-IV':('Boletín Oficial del Estado, IV Convenio colectivo de Vueling Airlines y sus tripulantes pilotos, 2026','https://www.boe.es/eli/es/res/2026/02/25/(6)'),
'NL-KLM-CARGO':('AVV, agreement on the collective agreement for KLM cargo pilots 2024/2025','https://alternatiefvoorvakbond.nl/f/files/inline/documenten/cao-teksten/2024-05-01-cao-akkoord-cao-klm-cargo-vliegers-2024-2025-madjoe-akkoord.pdf'),
'PT-RYR-23':('Boletim do Trabalho e Emprego / Madeira, company agreement between Ryanair and SPAC, pilots, 2023','https://www.madeira.gov.pt//Portals/22/Documentos/AssuntosLaborais/AE%20-%20RYANAIR%20E%20O%20SPAC_2023.pdf'),
'BR-CCT-REG':('Sindicato Nacional dos Aeronautas, agreement for regular aviation 2025/2026','https://aeronautas.org.br/wp-content/uploads/2026/01/2025.12.30-CCT-25-26-AERONAUTAS-para-site-1.pdf'),
'BR-GOV-PCH':('gov.br, Obter licença de piloto comercial (avião, helicóptero, dirigível)','https://www.gov.br/pt-br/servicos/obter-licenca-para-exercer-a-atividade-de-piloto-comercial-aviao-pcm-helicoptero-pch-ou-dirigivel-pcd'),
'IN-AACPL':('Alliance Air Aviation Limited, advertisement for trainee first officers, 2 July 2026','https://plone.allianceair.in/allianceair/en/assets/careers/appliaction-advertisement-for-cpl-fresher-02-07-2026.pdf'),
'IN-IGRUA-ENT':('Indira Gandhi Rashtriya Uran Akademi, entrance 2026, advertisement','https://igrua.gov.in/sites/default/files/2026-02/Advertisement%20CPL.pdf'),
'ID-CURUG-ST':('Politeknik Penerbangan Indonesia Curug, statistics 2021--2025','https://ppicurug.ac.id/wp-content/uploads/2026/03/2021-2025-STATISTIK-PPI-CURUG.pdf'),
'FP-ID-JT':('Shared row finapay:id-grad, estimate for a graduate in Indonesia','sources/ledger/study-9b-pay.md'),
'SA-NLO-26':('National Labor Observatory, Saudi Arabia, wages of Saudi employees, first quarter of 2026 (key of the row teach:sa-prof-wage)','https://nlo.gov.sa/'),
}
ROWS=[
('us-task','United States, tasks: guide flights by instruments in poor visibility; pilot aeroplanes by flight plans and procedures; work as a team at take-off and landing; report emergencies; inspect the aircraft with a checklist; contact control towers; follow planned routes with autopilot and flight computers','text','text','US-ONET-532011'),
('us-task2','United States, further tasks: check passengers, cargo and fuel for weight and balance; confer with flight dispatchers and forecasters; brief the crew; record flight times and fuel in log books; make announcements; instruct other pilots','text','text','US-ONET-532011'),
('us-ctx','United States, survey of airline pilots: an error would be extremely serious 77 %; time pressure every day 72 %; very high responsibility for the safety of others 63 %; sitting almost all the time 74 %; a week of less than 40 hours 57 %; highly automated work 67 %','77; 72; 63; 74; 57; 67','%','US-ONET-532011'),
('us-style','United States, work styles rated highest: attention to detail, caution and self-control, each 100 of 100; dependability and stress tolerance 98','100; 98','score','US-ONET-532011'),
('us-wage','United States, all airline pilots, May 2025: 10th percentile 106,710; 25th 182,280; median 232,140; 75th 384,440; 90th 463,830','106710; 182280; 232140; 384440; 463830','USD a year','US-ONET-532011'),
('us-atp','United States, airline transport certificate: 23 years of age, at least 1,500 hours of total time as a pilot','23; 1500','years; hours','US-CFR-61159'),
('uk-day','United Kingdom, daily tasks with a co-pilot: fly the plane and communicate with air traffic control; work out the route from weather reports; flight plan and pre-flight checks; speak with cabin crew and passengers; procedures that reduce noise; reports','text','text','UK-NCS-AIR'),
('uk-pay','United Kingdom, airline pilot, starter; experienced','47000; 150000','GBP a year','UK-NCS-AIR'),
('uk-prog','United Kingdom, start as co-pilot; full airline licence from 1,500 flying hours; captain usually three to five years later; later training instructor or operations manager','1500; 3; 5','hours; years','UK-NCS-AIR'),
('uk-route','United Kingdom, routes: a degree with an approved flight school (students fund the flight training), the training programme of an airline, a private flying school (at least 18 months of full-time study) or experience in the armed forces','18','months','UK-NCS-AIR'),
('uk-entry','United Kingdom, usual entry: 4 or 5 GCSEs with English and maths, 2 or 3 A levels for a degree; background checks; tests of fitness, hearing and sight','4; 5; 2; 3','GCSEs; A levels','UK-NCS-AIR'),
('uk-place','United Kingdom, the work may be cramped and physically demanding, with nights away from home; pay varies with the size of the airline, rank, experience and bonuses','text','text','UK-NCS-AIR'),
('uk-brief','United Kingdom, British Airways crew: the crew meets about an hour before the flight to discuss times, fuel, weights and weather; captains practise the management of a flight, of the crew and of the passengers and emergencies in the simulator every six months','1; 6','hour; months','UK-NCS-AIR'),
('uk-ashe','United Kingdom, aircraft pilots and air traffic controllers, full-time, 2025: median yearly pay','86083','GBP a year','UK-ASHE-25R'),
('uk-atpl','United Kingdom, airline licence: 21 years of age, class 1 medical certificate, 1,500 hours of flight in aeroplanes, up to 100 of them in a simulator','21; 1500; 100','years; hours','UK-CAA-ATPL'),
('eu-ftl','European rules: at most 60 hours of duty in 7 days, 100 flight hours in 28 days, 900 in a calendar year and 1,000 in 12 months','60; 100; 900; 1000','hours','EU-FTL-83'),
('eu-rest','European rules: rest before a duty that starts at home at least as long as the duty before, and at least 12 hours; a longer rest of at least 36 hours recurs','12; 36','hours','EU-FTL-83'),
('fr-epl','France, national school (ENAC), competition EPL/S 2026: probably 14 places; more than 16 and less than 23 years old; one year of scientific study validated (60 credits)','14; 16; 23; 60','places; years; credits','FR-ENAC-EPLS'),
('fr-course','France, ENAC: integrated course of about 24 months; tuition 1,500 euros a year, flying paid by the school, housing and meals by the student','24; 1500','months; EUR a year','FR-ENAC-EPLS'),
('fr-tests','France, ENAC selection: written papers in mathematics, physics and English; aptitude and coordination tests; group exercises and interviews with psychologists; oral English; class 1 medical examination; three attempts at the oral stage at most','3','attempts','FR-ENAC-EPLS'),
('fr-cand','France, ENAC, competition EPL/S 2025: registered 1,537; passed the written stage 131','1537; 131','candidates','FR-ENAC-EPLS'),
('fr-pay','France, regional airline, guaranteed monthly pay on jets by years of seniority: co-pilot 4,945 at the start, 5,224 after 2, 5,371 after 3, 5,677 after 5, 6,992 after 10; captain 9,501 after 10','4945; 5224; 5371; 5677; 6992; 9501','EUR a month','FR-HOP-25'),
('fr-13','France, the same airline: a yearly bonus of one twelfth of the pay, not paid in the first 24 months','24','months','FR-HOP-25'),
('fr-payy','France, computed, a year: 4,945 x 12 = 59,340; 5,224 and 5,371 x 13 = 67,912 and 69,823; 5,677 x 13 = 73,801; 6,992 and 9,501 x 13 = 90,896 and 123,513','59340; 67912; 69823; 73801; 90896; 123513','EUR a year','FR-HOP-25'),
('es-pay','Spain, Vueling, fixed yearly pay: co-pilot level 6 17,897.67; level 5 37,731.75; level 4 52,355.56; level 3 58,757.73; level 1B 82,210.47; captain level 4 98,292.24, level 1C 164,596.32','17897.67; 37731.75; 52355.56; 58757.73; 82210.47; 98292.24; 164596.32','EUR a year','ES-VUELING-IV'),
('es-var','Spain, Vueling, for each flight hour: co-pilot 10.74, captain 38.18; allowance for a day abroad 115.67','10.74; 38.18; 115.67','EUR','ES-VUELING-IV'),
('es-leave','Spain, Vueling: 30 calendar days of leave a year; at most six days of flying in a row; fixed pattern of five days of work and four free days on request','30; 6; 5; 4','days','ES-VUELING-IV'),
('es-level','Spain, Vueling, time in each co-pilot level: two years or 1,600 hours at level 6, three years or 3,800 hours at level 5, three years at each level above; pilots must also pass all checks','2; 1600; 3; 3800','years; hours','ES-VUELING-IV'),
('pt-pay','Portugal, Ryanair, yearly base pay from April 2024: second officer (below 500 hours) 36,000; junior first officer (500 to 1,500 hours) 48,000; first officer 50,000 to 51,500; captain 91,500 at the start, 96,500 in year 2, 105,500 in year 8','36000; 48000; 50000; 51500; 91500; 96500; 105500','EUR a year','PT-RYR-23'),
('pt-var','Portugal, Ryanair, allowance a scheduled flight hour in 2025: second officer 10.75, first officer 19.07, captain 33.50 to 37.58; yearly allowance 5,500 or 6,000','10.75; 19.07; 33.50; 37.58; 5500; 6000','EUR','PT-RYR-23'),
('pt-roster','Portugal, Ryanair: five days of duty, then four days off; 850 flight hours a year for each pilot in the plan of the company','5; 4; 850','days; hours','PT-RYR-23'),
('pt-train','Portugal, Ryanair, yearly allowance for training functions: line training captain 14,000; examiner 6,500; type instructor 5,000','14000; 6500; 5000','EUR a year','PT-RYR-23'),
('br-pay','Brazil, regular aviation 2025/2026, lowest monthly pay (salary and flight compensation): co-pilot 6,069.34; captain 11,643.24, on turboprops and jets','6069.34; 11643.24','BRL a month','BR-CCT-REG'),
('br-lic','Brazil, commercial licence: approved theory course, theory examination of the aviation agency, first-class medical certificate, proficiency test','text','text','BR-GOV-PCH'),
('in-aa','India, Alliance Air, 2026: 10 posts of trainee first officer for holders of a commercial licence with instrument rating, radio licence, English at least level 4 and a flying record free of accidents; school leaving certificate with physics and mathematics; 18 to 45 years','10; 18; 45','posts; years','IN-AACPL'),
('in-stip','India, Alliance Air: stipend of 25,000 a month in training; the trainee pays the course on the aircraft type and signs a bond of five years; afterwards the pay of a first officer','25000; 5','INR a month; years','IN-AACPL'),
('in-igrua','India, state flying academy (IGRUA), entrance 2026: 125 seats; fee 5.5 million rupees; computer test, interview, aptitude and psychometric test','125; 5500000','seats; INR','IN-IGRUA-ENT'),
('id-school','Indonesia, state aviation polytechnic at Curug: pilot programme of diploma IV and shorter course without diploma; 24 new diploma students in 2025','24','students','ID-CURUG-ST'),
]
HOP=[59340,(67912,69823),73801,(90896,123513)]
rI=232140/123220
PAY=[]
add(PAY,'fr',HOP,'A','fr-pay fr-13 fr-payy',year=2025,note='Regional airline on jets; at ten years from co-pilot to captain.')
add(PAY,'nl',[53263,(81392,90275),105461,(137123,158672)],'E','cargpil:nl-pay cargpil:nl-payy',year=2024,note='No Dutch scale for passenger pilots could be read.',method='published scale of the freight pilots of KLM, taken for passenger pilots')
add(PAY,'es',['17897.67','37731.75','52355.56',('58757.73','98292.24')],'A','es-pay es-level',note='Fixed pay of one airline by levels; flight hours come on top. At ten years from co-pilot to captain.')
add(PAY,'pt',[36000,(48000,50000),51500,(51500,96500)],'A','pt-pay',basis='base',note='Base pay of one airline by flight hours; at ten years from first officer to captain.')
add(PAY,'br',['6069.34','6069.34','6069.34',('6069.34','11643.24')],'A','br-pay',period='month',per=13,year=2025,basis='base',note='Lowest pay in regular aviation; at ten years from co-pilot to captain.')
add(PAY,'in',[int(round(x*rI,-3)) for x in (150000,229000,308000,387500)],'E','helipil:in-fresh helipil:in-ahp helipil:in-lev us-wage helipil:us-wage',period='month',per=12,note='No published pay after the training stipend could be read.',method='pay of a state helicopter company times the American ratio of airline pilots to other commercial pilots')
add(PAY,'id',id_vals(232140),'E','finapay:id-grad us-wage teach:us-cps-prof',period='month',per=13,basis='base',note='No published pay could be read.',method='pay of a graduate in a bank times the American ratio of airline pilots to professionals')
add(PAY,'sa',sa_vals(232140),'E','teach:sa-prof-wage teach:us-cps-prof us-wage scipay:sa-g8',period='month',per=12,note='No published pay could be read.',method='average pay of Saudi professionals times the American ratio of airline pilots to professionals')
PAY+=[('us','0',106710,106710,'year','',2025,'E','total','us-wage','National wages of all airline pilots, May 2025.','lowest tenth ends'),
('us','2-3',182280,182280,'year','',2025,'E','total','us-wage','','lowest quarter ends'),
('us','5',232140,232140,'year','',2025,'O','total','us-wage','',''),
('us','10',384440,384440,'year','',2025,'E','total','us-wage','','highest quarter begins'),
('uk','0',47000,47000,'year','',2026,'G','base','uk-pay','National career guide; at five years the median of pilots and air traffic controllers.',''),
('uk','2-3',66540,66540,'year','',2026,'E','base','uk-pay uk-ashe','','half-way from the starter pay to the national median'),
('uk','5',86083,86083,'year','',2025,'O','total','uk-ashe','',''),
('uk','10',150000,150000,'year','',2026,'G','base','uk-pay','','')]
EST={'nl':('@m','NL-KLM-CARGO'),
'in':('@m: helipil rows x 232,140/123,220','US-ONET-532011'),
'id':('@m: finapay:id-grad x 232,140/(1,567 x 52)','FP-ID-JT'),
'sa':('@m: 10,600 x 232,140/(1,567 x 52) at five years, the other points by the steps of grade 8 of the civil service','SA-NLO-26'),
'us':('@m','US-ONET-532011'),'uk':('@m','UK-NCS-AIR')}
MEASURE="""Pay before tax, counted from the first post as co-pilot after the course on the aircraft type. France, Spain and Portugal show one airline each, without the allowances for flight hours. Brazil gives the lowest pay of the sector agreement. Where captain is possible within ten years, the last column goes from co-pilot to captain. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='airline pilots'; SHORT='pilots'
PEOPLE=('30/72/51, 56/89/75, 34/76/57, 32/72/53, 11/43/25',(112,11,108,12),'selection by mathematics, physics, English and coordination; teamwork in a crew of two; caution and self-control rated highest')
FLOW=([('a',0,0,'School diploma\\\\ with sciences'),('b',1,0,'Integrated course,\\\\ about two years'),('c',2,0,'Course on the type\\\\ of the airline'),('d',3,0,'Co-pilot, then\\\\ captain')],[('a','b'),('b','c'),('c','d')],'fr-epl, fr-course, in-stip, uk-prog','The usual way in. The full airline licence follows after \\num{1500} flight hours.')
RW=('4.3cm','4.6cm')
ROUTE=[
('fr','\\loc{pilote de ligne}','about 24 months','16 to 23 years, one year of scientific study','fr-epl, fr-course'),
('nl','\\loc{verkeersvlieger}','none found','21 years for the airline licence','uk-atpl'),
('es','\\loc{piloto de líneas aéreas}','none found','21 years for the airline licence','uk-atpl'),
('pt','\\loc{piloto de linha aérea}','none found','21 years for the airline licence','uk-atpl'),
('br','\\loc{piloto comercial de avião}','approved theory course and flying','first-class medical certificate, two examinations','br-lic'),
('in','commercial pilot licence','course at an academy, then the airline\'s course','school certificate with physics and mathematics','in-aa, in-igrua'),
('id','\\loc{penerbang}','diploma of 4 years or shorter course','school leavers','id-school'),
('sa','airline pilot','none found','none found on an official page','sa-est-0'),
('us','airline transport pilot','\\num{1500} hours of flight','23 years','us-atp'),
('uk','airline transport pilot licence','at least 18 months, then \\num{1500} hours','4 or 5 GCSEs; often A levels','uk-route, uk-entry, uk-atpl'),
]
PLACES=[
('fr','national school of civil aviation (ENAC), Toulouse','14 places for students of sciences (2026)','fr-epl'),
('nl','approved flight schools','no figure found','eu-ftl'),
('es','approved flight schools; airlines','no figure found','es-level'),
('pt','approved flight schools; airlines','no figure found','pt-pay'),
('br','schools certified by the aviation agency','no figure found','br-lic'),
('in','state flying academy IGRUA; Alliance Air','125 seats; 10 trainee posts (2026)','in-igrua, in-aa'),
('id','aviation polytechnic, Curug','24 new diploma students (2025)','id-school'),
('sa','flight schools and airline programmes','no figure found','sa-est-0'),
('us','flight schools, colleges and the armed forces','no figure found','us-atp'),
('uk','airlines, flight schools and universities','no figure found','uk-route'),
]
MAP=(['Co-pilot','Senior co-pilot','Captain','Training captain\\\\ or chief pilot'],['Cargo pilot','Flight\\\\ instructor','Operations\\\\ manager','Helicopter\\\\ pilot'],'uk-prog, es-level, us-task2','Common moves. Dashed: neighbouring jobs.')
BODY=r"""
# The job
Airline pilots fly passengers and freight on scheduled routes, always as a crew of at least two. The captain is responsible for the flight, and the co-pilot shares the flying, the radio and the checks. [[us-task, uk-prog, uk-day]]
* Before the flight. The crew studies weather, route, fuel and weight, and inspects the aircraft with a checklist. [[us-task, us-task2, uk-brief]]
* Take-off and landing. Both pilots work closely together, and one of them flies while the other watches the instruments and speaks. [[us-task]]
* Cruise. The autopilot and the flight computers follow the planned route, and the pilots check fuel, engines and weather. [[us-task, us-ctx]]
* Communication. Controllers, cabin crew and passengers are informed by radio and loudspeaker. [[uk-day, us-task2]]
* After the flight. Times, fuel and defects are recorded in the log. [[us-task2, uk-day]]
P Co-pilot and captain. Airline pilots start as co-pilots. The captain directs the crew, briefs them on their duties and carries the responsibility for the flight. A British co-pilot can hold the full licence from \num{1500} hours and usually becomes captain three to five years later. [[us-task2, uk-prog]]
P One type of aircraft. A pilot flies the type on which the airline has trained them. Alliance Air in India, for instance, makes new pilots pay for the course on its turboprop. [[in-stip]]
P Simulator. Captains of British Airways practise emergencies in the simulator every six months. They also learn there to manage a flight, the cabin crew and the passengers. On real flights every malfunction is handled and reported by the crew. [[uk-brief, us-task]]
P Different from the cabin crew. Flight attendants (\cref{ch:cabin-crew}) look after the passengers and their safety behind the cockpit door. The pilots are responsible for the aircraft and its route. [[us-task, uk-day]]
P Different from the flight dispatcher. The dispatcher (\cref{ch:flight-dispatcher}) prepares the route and the fuel on the ground. The pilot accepts the plan, changes it when needed and flies it. [[us-task2]]
!people
# A working day
An early duty of four short flights, from the tasks listed by the British and American sources. [[uk-day, uk-brief, us-task]]
T 5.15. The two pilots and the cabin crew meet an hour before departure. They discuss flight times, weather, fuel and a passenger who needs assistance. [[uk-brief]]
T 5.40. The co-pilot walks round the aircraft with a torch and looks at tyres, engines and doors. The captain enters the route in the flight computer and checks the weights. [[us-task, us-task2]]
T 6.15. Take-off, flown by the co-pilot. The captain works the radio with the tower and then with the area centre. [[us-task, uk-day]]
T 7.30. Landing in rain, by instruments until the runway lights appear. Passengers leave, the aircraft is refuelled, and both pilots prepare the return within 35 minutes. [[us-task]]
T 9.50. Before the third flight a warning light stays on. The captain calls the technicians, delays the departure and informs the passengers. [[us-task, us-task2]]
T 11.30. A thunderstorm lies on the route. The crew asks the controller for a detour and calculates the extra fuel. [[uk-day, us-task2]]
T 13.40. Last landing at the home base. Flight times, fuel and the warning light are entered in the log, and the rest of at least twelve hours begins. [[us-task2, eu-rest]]
# Routes in
Most airline pilots learn at a flight school and are hired as co-pilots with a commercial licence. The airline then trains them on its own type of aircraft. [[uk-route, in-aa, in-stip]]
!flow
!route
P France. The national school in Toulouse trains pilots for about 24 months. The flying is paid by the school, and students pay \eur{1500} of fees a year and their own housing and meals. [[fr-course]]
P United Kingdom. There are four ways: a degree with an approved school, an airline's own programme, a private school or a military career. A private course lasts at least 18 months full time, and university students fund the flight training themselves. [[uk-route]]
P India. The state flying academy asks for 5.5 million rupees. Alliance Air hires licensed pilots, pays them a stipend of \inr{25000} a month during its course and binds them for five years. [[in-igrua, in-stip]]
P Full licence. The airline transport licence needs \num{1500} flight hours. The minimum age is 21 in the United Kingdom and 23 in the United States. [[uk-atpl, us-atp]]
P United States. Airlines usually ask for a bachelor's degree, a commercial licence and flying experience, civil or military. The federal rules add \num{1500} hours before the airline certificate. [[bls:airline-and-commercial-pilots, us-atp]]
P Health. A class 1 medical certificate is required before the first commercial flight. The examination tests fitness, hearing and sight. [[uk-atpl, uk-entry]]
# How selective it is, and where to study
The free or cheap places are few and chosen by competition. Paid schools add the cost of the course. [[fr-epl, in-igrua, in-aa]]
P France. The school announced about 14 places in 2026 for science students between 16 and 23 years old. In 2025, \num{1537} candidates had registered, and 131 of them passed the written papers in mathematics, physics and English. Tests of coordination, group exercises, interviews, oral English and a medical examination follow. [[fr-epl, fr-tests, fr-cand]]
P India. The state academy offered 125 seats in 2026. A computer test is followed by an interview and an aptitude test, and no category of candidates is exempted from the last one. [[in-igrua]]
P First post. Airlines test licensed pilots again. Alliance Air asked for a commercial licence, an instrument rating, a radio licence, English at level four and a record without accidents. Ten posts were open to candidates between 18 and 45 years old. [[in-aa]]
P Qualities. American specialists rate attention to detail, caution and self-control highest, each with 100 points of 100. Dependability and tolerance of stress follow with 98. [[us-style]]
!places
# Pay by experience
!pay
P France. A regional airline guarantees a new co-pilot on jets \eur{4945} a month and one with ten years \eur{6992}. A captain of the same seniority receives \eur{9501}. A thirteenth payment starts after two years. [[fr-pay, fr-13]]
P Spain. Vueling pays by levels. A beginner has \eur{17897.67} of fixed pay for the first two years or \num{1600} hours, and \eur{10.74} for each hour of flight. The highest captain level brings \eur{164596.32}. [[es-pay, es-var, es-level]]
P Portugal. Ryanair pays \eur{36000} below 500 flight hours and \eur{48000} from there. Captains start at \eur{91500}. Each scheduled flight hour adds \eur{10.75} to \eur{37.58}. [[pt-pay, pt-var]]
P United States. The median of all airline pilots was \usd{232140} in May 2025. One in ten earned more than \usd{463830}. [[us-wage]]
P United Kingdom. The careers service gives \gbp{47000} for a starter and \gbp{150000} for an experienced pilot. The amount depends on the airline, the rank and the hours flown. [[uk-pay, uk-place]]
P Brazil. The agreement sets \brl{6069.34} a month as the lowest pay of a co-pilot and \brl{11643.24} for a captain. [[br-pay]]
# Working conditions
* Limits. European pilots fly at most 100 hours in 28 days and 900 in a calendar year. Duty on the ground and in the air ends at 60 hours in seven days. [[eu-ftl]]
* Rest. Before a duty from home the rest is at least twelve hours. A longer rest of 36 hours or more returns regularly. [[eu-rest]]
* Rosters. Ryanair's pilots in Portugal work five days and are then free for four. American pilots fly about 75 hours a month and work about 150 more on the ground. [[pt-roster, bls:airline-pilots-hours]]
* Leave. Vueling grants 30 calendar days a year and plans at most six days of flying in a row. [[es-leave]]
* Nights away. Longer routes end in a hotel, and Spanish pilots receive \eur{115.67} for a day abroad. [[uk-place, es-var]]
* Responsibility. More than three quarters of the American pilots, 77 per cent, call an error extremely serious. Time pressure is daily for 72 per cent. [[us-ctx]]
* Place. The cockpit is cramped, and 74 per cent sit almost all the time. Two thirds describe the work as highly automated. [[us-ctx, uk-place]]
# Where it leads
!map
P Captain. A co-pilot needs enough flight hours and the full licence. The British careers service counts three to five years after the full licence. At Vueling the captain starts at a level with \eur{98292.24} of fixed pay, more than the highest co-pilot. [[uk-prog, es-pay]]
P Training other pilots. Experienced pilots instruct others and evaluate their skills. Ryanair adds up to \eur{14000} a year for a single one of these functions. [[us-task2, pt-train]]
P On the ground. With experience a pilot can become an operations manager or an instructor at a flight school. [[uk-prog]]
P Other flying. Freight companies pay American pilots more than the average airline: the median was \usd{334930} in courier and express companies and \usd{293240} in scheduled air transport. [[bls:airline-and-commercial-pilots]]
"""
RELATED=[('Cargo pilot','cargo-pilot','flies freight, often at night and without passengers.'),
('Helicopter pilot','helicopter-pilot','flies to places without a runway.'),
('Flight instructor','flight-instructor','teaches future pilots at a flight school.'),
('Cabin crew','cabin-crew','looks after the passengers and their safety on board.'),
('Flight dispatcher','flight-dispatcher','plans the route and the fuel on the ground.'),
('Air traffic controller','air-traffic-controller','keeps aircraft at safe distances.')]
