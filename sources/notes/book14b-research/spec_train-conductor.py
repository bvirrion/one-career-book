exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/rail.py').read())
SLUG='train-conductor'; PRE='traicon'; NO=23; STINT=3
NAME='train conductor'; TITLE='Train conductor'; CHART='a train conductor'
CODES='ISCO-08 5112; O*NET-SOC 53-4031; SOC 2020 6214'
IMG=('train-conductor-tickets','A train conductor checks a ticket in a regional train.',"""Inside a modern regional train on a bright afternoon. A train conductor, a man of about fifty of South Asian appearance in a plain dark green uniform jacket without any badge and a plain cap, stands in the aisle and checks a paper ticket with a small hand-held scanner whose screen faces away. A seated woman of about thirty of East African appearance with a small rucksack on her lap looks up at him. Behind them two teenagers talk and an older man reads. Plain blue seats, large windows with green fields and a river. Soft daylight, natural colours. Ordinary natural faces, not any real person. No readable text, no signs, no screens facing the viewer, no logo, no brand, no flag, no railway company livery.""")
GLANCE=[('The job','Looks after passengers, tickets and safe departures on board a train. [[uk-tasks, nl-learn, pt-tasks]]'),
('Route in','School diploma, then paid training by the railway company. [[nl-int, fr-entry, uk-entry]]'),
('Licence','No state licence in Europe for this job alone; United States: certificate from the railroad. [[us-cert, fr-oath]]'),
('Pay',''),
('Hours','Shifts, early and late, weekends, sometimes a night away. [[uk-tasks2, fr-hours]]'),
('Status','Employee of a railway company. [[fr-num, nl-int, pt-career]]')]
NOTES="""Pay counts from the first day of training. French class 1 is below the legal minimum of 2026 and was raised to it. American conductors include freight trains and yards. Rows used by the other rail careers: traicon:fr-scale, traicon:br-aso, traicon:in-l5."""
SOURCES={k:RS[k] for k in 'UK-NCS-COND NL-NS-CAO NL-NS-INT NL-NS-COND NL-NS-PAR ES-RENFE-23 ES-RENFE-EX PT-CP-24 PT-CP-CAR PT-CP-SEL FR-JUR-FER FR-CGT-TRAI FR-FT-COND BR-CBTU-26 BR-TRT3 IN-ECOR-26 IN-7CPC-NII SA-SRP ID-PPI US-ONET-534031 US-CFR-242 US-CFR-2427 US-CFR-242P SA-NLO-26'.split()}
SOURCES['UK-ASHE-25']=('Office for National Statistics, Annual Survey of Hours and Earnings 2025, table 14 (shared table)','data/derived/uk_ashe2025r_t14.csv')
ROWS=[
('fr-tasks','France: the agent walks through the whole train, checks tickets, answers questions on times and connections, reports faults and damage, watches the safety rules and the timetable; works on trains and platforms','text','text','FR-FT-COND'),
('fr-oath','France: the agent is sworn in, so that reports of offences are valid; at least 20 years old','20','years','FR-FT-COND'),
('fr-num','France: about 10,000 train conductors at the national railway','10000','conductors','FR-FT-COND'),
('fr-hours','France: shifted or irregular hours by roster, on Saturdays, Sundays and holidays, late or early; mostly standing; the shift may end far from home','text','text','FR-FT-COND'),
('fr-entry','France: vocational certificate accepted, but mostly holders of the upper secondary diploma who speak English; paid internal training of 4 months with theory and practice on trains, then an evaluation','4','months','FR-FT-COND'),
('fr-event','France: the agent must act when a traveller falls ill, is attacked or has an accident; can ask a doctor on board or call the emergency services; settles conflicts alone but in contact with the operations centre','text','text','FR-FT-COND'),
('fr-next','France: after some years a conductor may lead a team or change inside the company to driver or trainer','text','text','FR-FT-COND'),
('fr-scale','France, minimum pay of the railway branch, 2026, a year, at entry and after 3, 6 and 9 years: class 1 22,641; class 2 23,133, 23,480, 23,832, 24,190; class 4 26,566, 26,964, 27,369, 27,779','22641; 23133; 23480; 23832; 24190; 26566; 26964; 27369; 27779','EUR a year','FR-JUR-FER'),
('fr-class','France: all new staff are in class 1 until their first training is validated; the post of conductor can be class 2 on suburban trains and class 4 on high-speed trains','1; 2; 4','classes','FR-CGT-TRAI'),
('nl-learn','Netherlands: the conductor answers questions, helps with another route when traffic is disturbed, reacts to incidents, makes announcements and lets the train leave safely and on time','text','text','NL-NS-COND'),
('nl-int','Netherlands, paid internal training: 16 weeks, contract of 36 hours from the first day; level 3 of vocational education expected; theory tests and a practical examination at the end','16; 36; 3','weeks; hours a week; level','NL-NS-INT'),
('nl-int2','Netherlands, internal training: departure, service, types of tickets, supervision and control of one\'s own thoughts; first aid is practised in a copy of a train; a coach goes along on the trains','text','text','NL-NS-INT'),
('nl-voc','Netherlands: vocational course of level 3 (supervision and safety) at three colleges, 2.5 years, with placement on trains; a job is guaranteed after the course','3; 2.5; 3','level; years; colleges','NL-NS-PAR'),
('nl-voc2','Netherlands, vocational course: subjects include law, social skills, self-defence, lifesaving, English; legal course fee 1,357 a year','1357','EUR a year','NL-NS-PAR'),
('nl-grade','Netherlands: conductors start in pay group 54, move to group 55 after 3 years with English and to group 56 after 3 more years with a second foreign language','54; 55; 56; 3','groups; years','NL-NS-CAO'),
('nl-scale','Netherlands, pay a month for 36 hours from 1 March 2026: group 54 step 7 2,725.56, step 9 2,920.68; group 55 step 10 3,088.44, step 12 3,261.96; group 56 step 17 3,778.56','2725.56; 2920.68; 3088.44; 3261.96; 3778.56','EUR a month','NL-NS-CAO'),
('nl-extra','Netherlands: holiday pay of 8 per cent and a December payment of 3 per cent come on top','8; 3','%','NL-NS-CAO'),
('es-fix','Spain, commercial staff of the national railway, 2023, fixed pay a year: entry grade level 2 19,427.64; operator level 2 22,568.88 and level 1 23,730.60; specialised operator level 1 25,860.60','19427.64; 22568.88; 23730.60; 25860.60','EUR a year','ES-RENFE-23'),
('es-sup','Spain, same staff, 2023, on medium-distance trains, supplement of the post and variable pay a year: entry level 2 1,910.76 and 4,646.28; operator level 2 2,032.56 and 5,808.12; operator level 1 2,323.20 and 4,646.28; specialised level 1 3,166.56 and 5,808.12','1910.76; 4646.28; 2032.56; 5808.12; 2323.20; 3166.56','EUR a year','ES-RENFE-23'),
('es-lead','Spain: supervisors of train staff had a fixed pay of 36,859.56 a year in 2023','36859.56','EUR a year','ES-RENFE-23'),
('es-exam','Spain, 2026: written tests for entry-grade commercial operators held the same day in Madrid, Barcelona, León and Seville; about three hours','4; 3','cities; hours','ES-RENFE-EX'),
('pt-tasks','Portugal, duties: help customers, check and sell tickets on trains and platforms, report faults of the train, support the driver in brake tests, safety duties also after an accident','text','text','PT-CP-24'),
('pt-tasks2','Portugal, duties: guide shunting, and now and then set points, couple or uncouple vehicles of regional trains; fill in the forms of the service','text','text','PT-CP-24'),
('pt-career','Portugal: the career starts as operator of tickets and sales; later posts are team leader, inspector of the commercial service and commercial technician','text','text','PT-CP-CAR'),
('pt-scale','Portugal, pay a month, 14 payments, 2024: 948.50 in the first two years, 959.70 in the next two, 972.89 for three years, 995.45 for three years, 1,018.01 from the eleventh year','948.50; 959.70; 972.89; 995.45; 1018.01','EUR a month','PT-CP-24'),
('pt-select','Portugal: review of the application, telephone talk, psychological and knowledge tests, interview, medical examination','text','text','PT-CP-SEL'),
('pt-away','Portugal: a daily travel allowance is paid when the rest period is taken away from the home depot','text','text','PT-CP-24'),
('nl-driver','Netherlands: the internal training of drivers takes about 12 months','12','months','NL-NS-INT'),
('id-ppi','Indonesia: the railway polytechnic in Madiun has four diploma programmes of three years: track and buildings, electrical, mechanical, and transport management','4; 3','programmes; years','ID-PPI'),
('pt-train','Portugal, duties: conductors help to train other workers in the matters they know','text','text','PT-CP-24'),
('br-aso','Brazil, urban train company of the state: train agents, drivers, shunters and traffic control staff are all operational assistants since the plan of 2010; levels 106 to 123, 124 to 135 and 136 to 143','106; 123; 124; 135; 136; 143','levels','BR-TRT3'),
('br-scale','Brazil, same company, pay a month from May 2026: level 106 2,553.85; level 107 2,614.85; level 108 2,677.66; level 111 2,877.20','2553.85; 2614.85; 2677.66; 2877.20','BRL a month','BR-CBTU-26'),
('in-need','India, East Coast Railway, 2026: goods train manager at pay level 5; degree of any subject; medical class A-2; category of safety posts; computer-based test; notice for staff already in service, age 18 to 42; 284 posts','5; 18; 42; 284','level; years; posts','IN-ECOR-26'),
('in-l5','India, public pay matrix, level 5, basic pay a month: cells 1 29,200; 3 and 4 31,000 and 31,900; 6 33,900; 11 39,200','29200; 31000; 31900; 33900; 39200','INR a month','IN-7CPC-NII'),
('sa-train','Saudi Arabia, railway academy: diploma in station operation and management, for services to passengers and freight in stations and trains','text','text','SA-SRP'),
('us-def','United States: the conductor is the crew member in charge of the train or yard crew; a passenger conductor also has training for emergencies','text','text','US-CFR-2427'),
('us-tasks','United States, tasks: receive instructions of dispatchers on route, timetable and cargo; signal the engineer to start, stop or change speed; confer with the engineer on routes and defects; have defective cars removed','text','text','US-ONET-534031'),
('us-tasks2','United States, tasks: inspect cars during the run, keep the records of the contents and destination of each car, write reports of accidents, stops and delays, record tickets and times','text','text','US-ONET-534031'),
('us-onet','United States, survey of conductors and yardmasters: a mistake extremely serious 88 %; talks face to face every day 93 %; dangerous equipment every day 83 %','88; 93; 83','%','US-ONET-534031'),
('us-onet2','United States, survey: contaminants such as dust or gases every day 83 %; protective equipment every day 68 %; more than 40 hours in a typical week 67 %','83; 68; 67','%','US-ONET-534031'),
('us-wage','United States, railroad conductors and yardmasters, May 2025: 10th percentile 58,740; 25th 65,610; median 78,000; 75th 83,820','58740; 65610; 78000; 83820','USD a year','US-ONET-534031'),
('us-cert','United States: a railroad must train, test and certify a conductor; the training has class and on-the-job parts, and a test on the line where the person will work','text','text','US-CFR-242'),
('us-period','United States: a certificate is valid for at most 36 months, then the person is tested again','36','months','US-CFR-242P'),
('uk-tasks','United Kingdom: check equipment, doors and controls, collect fares, check tickets, make announcements, see that people get on and off safely, deal with delays and emergencies, record incidents and faults','text','text','UK-NCS-COND'),
('uk-tasks2','United Kingdom: 36 to 45 hours a week in shifts, evenings, weekends and holidays; crowded, partly outdoors; uniform','36; 45','hours a week','UK-NCS-COND'),
('uk-pay','United Kingdom, guide: 25,000 a year for beginners, 37,000 with experience','25000; 37000','GBP a year','UK-NCS-COND'),
('uk-entry','United Kingdom: no set qualification; good English and mathematics; tests in mathematics, communication and customer service; apprenticeships of level 2; many come from station posts','2','level','UK-NCS-COND'),
('uk-health','United Kingdom: conductors must pass medical checks and a screening for drugs and alcohol','text','text','UK-NCS-COND'),
('uk-next','United Kingdom: next steps are senior conductor, train manager, driver training or a post in a rail operations office','text','text','UK-NCS-COND'),
('uk-ashe','United Kingdom, rail travel assistants, full-time, 2025: 10th percentile 31,332.40; 25th 38,363.10; median 46,685.70','31332.40; 38363.10; 46685.70','GBP a year','UK-ASHE-25'),
]
PAY=[]
add(PAY,'fr',[22768,(23133,26566),(23480,26964),(24190,27779)],'A','fr-scale fr-class',basis='base',note='Minimum pay of the railway branch: class 1 in training, raised to the legal minimum, then class 2 to class 4 by type of train.')
add(PAY,'nl',['2725.56',('2920.68','3088.44'),'3261.96','3778.56'],'A','nl-scale nl-grade',period='month',per=12,basis='base',note='Agreement of the national railway, one step a year from the step for adults; holiday pay not included.')
PAY+=[('es','0',25985,25985,'year','',2023,'A','total','es-fix es-sup','Agreement of the national railway, medium-distance trains, variable pay included; later grades placed by us.',''),
('es','2-3',25985,25985,'year','',2023,'E','total','es-fix es-sup','','entry grade kept'),
('es','5',30410,30700,'year','',2023,'E','total','es-fix es-sup','','commercial operator, levels 2 and 1, assumed'),
('es','10',34835,34835,'year','',2023,'E','total','es-fix es-sup','','specialised operator of level 1 assumed')]
add(PAY,'pt',['948.50','959.70','972.89','995.45'],'A','pt-scale',period='month',per=14,year=2024,basis='base',note='Company agreement of the national railway, steps by years of service.')
PAY+=[('br','0','2553.85','2553.85','month','12',2026,'S','base','br-aso br-scale','Pay table of a state company of urban trains, first level; later levels placed by us.',''),
('br','2-3','2614.85','2614.85','month','12',2026,'E','base','br-aso br-scale','','one level every two years assumed'),
('br','5','2677.66','2677.66','month','12',2026,'E','base','br-aso br-scale','','one level every two years assumed'),
('br','10','2877.20','2877.20','month','12',2026,'E','base','br-aso br-scale','','one level every two years assumed')]
add(PAY,'in',[29200,(31000,31900),33900,39200],'S','in-need in-l5',period='month',per=12,basis='base',note='Goods train manager, level 5 of the public pay table; allowances left out.')
idsa(PAY,78000,'railroad conductors')
add(PAY,'us',[58740,65610,78000,83820],'O','us-wage',year=2025,note='Conductors and yardmasters, freight included.')
PAY+=[('uk','0',25000,25000,'year','',2026,'G','total','uk-pay','National guide for beginners and with experience; between them national figures for rail travel assistants.',''),
('uk','2-3',31332,31332,'year','',2025,'E','total','uk-ashe','','lowest tenth of rail travel assistants'),
('uk','5',37000,37000,'year','',2026,'G','total','uk-pay','',''),
('uk','10',46686,46686,'year','',2025,'E','total','uk-ashe','','median of rail travel assistants')]
EST={'es':('@m: fixed pay, supplement of the post and variable pay added','ES-RENFE-23'),'br':('@m','BR-CBTU-26'),
'us':('@m','US-ONET-534031'),'uk':('@m','UK-ASHE-25'),**idsa_est(78000,'US-ONET-534031')}
MEASURE="""Pay before tax, counted from the first day of training. France, the Netherlands, Portugal, Brazil and India show the base pay; money for nights, Sundays and nights away comes on top. The Spanish cells include the variable pay. India shows the conductor of goods trains. The American figures include freight trains and yards, and we placed the national percentiles on the years. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='train conductors'; SHORT='conductors'
PEOPLE=('22/60/40, 40/78/60, 40/82/64, 34/76/56, 20/62/40',(98,13,100,12),'talking with strangers all day; staying calm with angry or sick passengers; irregular shifts and standing in a moving train')
FLOW=([('a',0,0,'School\\\\ diploma'),('b',1,0,'Tests, interview,\\\\ medical check'),('c',2,0,'Training by\\\\ the railway'),('d',3,0,'Own trains'),('e',0,-1.7,'Station\\\\ staff')],[('a','b'),('b','c'),('c','d'),('e','b')],'uk-entry, pt-select, nl-int, fr-entry','From school or the station to the first own trains.')
RW=('4.4cm','4.8cm')
ROUTE=[
('fr','\\loc{contrôleur, agent de service commercial}','4 months, paid','upper secondary diploma preferred; English; 20 years','fr-entry, fr-oath'),
('nl','\\loc{hoofdconducteur}','16 weeks in the company, or 2.5 years at a college','level 3 of thinking and working, or lower secondary diploma','nl-int, nl-voc'),
('es','\\loc{operador comercial}','public selection, then training','written tests on rules and knowledge of trains','es-exam'),
('pt','\\loc{operador de revisão e venda}','internal training','tests, interview and medical examination','pt-select'),
('br','\\loc{agente de trem}','no figure found','public competition of the company','br-aso'),
('in','goods train manager','no figure found','degree; computer-based test; medical class A-2','in-need'),
('id','\\loc{kondektur}','no figure found','diploma in railway transport management exists','id-ppi'),
('sa','train services staff','diploma of the railway academy','no figure found','sa-train'),
('us','railroad conductor','training by the railroad, certificate for 36 months','class, practice and a test on the line','us-cert, us-period'),
('uk','train conductor, guard','apprenticeship of level 2 or company training','no set qualification; tests','uk-entry'),
]
PLACES=[
('fr','national railway company, posts by region','about \\num{10000} conductors','fr-num'),
('nl','MBO Amersfoort, Nova College, Koning Willem I College; NS Leercentrum','no figure found','nl-voc, nl-int'),
('es','Renfe, examination in four cities','same day, about 3 hours','es-exam'),
('pt','CP, Comboios de Portugal','no figure found','pt-select, pt-career'),
('br','state companies of urban trains','no figure found','br-aso'),
('in','zones of Indian Railways, for example East Coast Railway','\\num{284} posts in 2026','in-need'),
('id','Politeknik Perkeretaapian Indonesia, Madiun','4 diploma programmes of 3 years','id-ppi'),
('sa','Saudi Railway Academy, Buraidah','one diploma for station and train services','sa-train'),
('us','each railroad trains its own conductors','test on the line of work','us-cert'),
('uk','train operating companies','no figure found','uk-entry'),
]
MAP=(['Conductor\\\\ in training','Conductor','Senior conductor,\\\\ long-distance trains','Team leader or\\\\ inspector'],['Train\\\\ driver','Trainer of\\\\ conductors','Rail operations\\\\ office','Station\\\\ management'],'uk-next, fr-next, pt-career, es-lead','Common moves. Dashed: other work on the railway.')
MAPFROM=2
BODY=r"""
# The job
A train conductor looks after the people on a train. The conductor checks tickets, answers questions and makes sure that the train can leave safely. [[uk-tasks, nl-learn]]
* Departure. Before the train starts, the conductor checks doors and controls and watches the platform. The signal to leave comes when everyone is on board. [[uk-tasks, nl-learn]]
* Tickets. The conductor walks through all the cars, checks tickets and passes and sells tickets to people without one. [[fr-tasks, pt-tasks]]
* Information. Travellers ask about times, platforms and connections. When a train is late, the conductor explains another route. [[nl-learn, uk-tasks]]
* Safety. A conductor helps when someone falls ill or behaves badly. After an accident the conductor has fixed duties. [[fr-event, pt-tasks]]
* Reports. Faults, damage, delays and incidents are written down and passed on. [[uk-tasks, fr-tasks]]
P Two very different jobs. In Europe the conductor mainly works with passengers. In the United States conductors also run freight trains. They keep the list of cars and their loads and are in charge of the crew. [[us-def, us-tasks2]]
P Goods trains in India. The conductor of a goods train is called a goods train manager. The post belongs to the safety category. It needs a degree and a medical test of class A-2. [[in-need]]
P Law on board. French conductors are sworn in. After that they may write official reports about people who travel without a ticket. They must be at least 20 years old. [[fr-oath]]
P Help for the driver. In Portugal the conductor supports the driver in brake tests. Now and then conductors guide shunting, set points by hand or couple the vehicles of regional trains. [[pt-tasks, pt-tasks2]]
P The other people. Drivers run the train, dispatchers give the route, and station staff help on the platform. In the United States conductor and engineer discuss the route and any defect before they go on. [[us-tasks, uk-entry]]
P Different from the train driver. The driver sits in the cab and controls the speed. The conductor walks through the cars, checks tickets and settles conflicts. Under American rules the conductor is in charge of the crew, and signals the engineer to start, stop or change speed. Conductors learn their work in 16 weeks in the Netherlands; drivers need about twelve months. [[us-tasks, us-def, fr-tasks, nl-int, nl-driver]]
P Different from cabin crew. Cabin crew (\cref{ch:cabin-crew}) serve one group of travellers from take-off to landing. A conductor checks and sells tickets on the way, sees people on and off at each stop, and helps to brake-test or shunt the train. [[uk-tasks, pt-tasks, pt-tasks2]]
!people
# A working day
A late shift on regional trains, from the tasks in British, French, Dutch and Portuguese documents. [[uk-tasks, fr-tasks, nl-learn, pt-tasks]]
T 13.10. The shift starts at the depot. The conductor reads the notes on works and late trains and takes the ticket device. [[fr-hours, uk-tasks]]
T 13.40. At the platform the conductor walks along the train and checks doors and announcements. The driver and the conductor test the brakes. [[uk-tasks, pt-tasks]]
T 13.58. The doors close, and the conductor gives the sign to leave. The first ticket round begins. [[nl-learn, fr-tasks]]
T 15.20. A traveller has no ticket and no money. The conductor stays polite, takes the details and writes a report. [[fr-oath, fr-event]]
T 16.45. The train stops outside a station. The conductor asks the driver for the reason and tells the passengers over the loudspeaker. [[nl-learn, us-tasks]]
T 17.30. Break in the staff room of the terminal station. A broken door is noted for the workshop. [[fr-tasks, uk-tasks]]
T 18.10. The evening trains are full. A man feels sick, and the conductor asks for a doctor and calls the next station. [[fr-event]]
T 21.40. The last train arrives. The conductor walks through the empty cars, hands in the money and the forms, and goes home. [[pt-tasks2, uk-tasks]]
# Routes in
The company teaches the job in paid training of 16 weeks in the Netherlands and four months in France. Applicants bring a school diploma, English and good results in tests of service and mathematics. [[fr-entry, nl-int, uk-entry]]
!flow
!route
P France. The national railway takes people with a vocational certificate, but mostly holders of the upper secondary diploma. English is expected. The paid course lasts four months and ends with an evaluation. [[fr-entry]]
P Netherlands. Adults join the company at once with a contract of 36 hours. In 16 weeks they learn departure, tickets, service and first aid. They pass theory tests, and an examiner watches them at work at the end. [[nl-int, nl-int2]]
P Netherlands, for school leavers. Three colleges offer a course of two and a half years in supervision and safety. Law, English, self-defence and lifesaving are subjects. The placement takes place on trains. [[nl-voc, nl-voc2]]
P United Kingdom. There is no set qualification. Companies test mathematics, communication and service. People who already work at a station can move up through training. [[uk-entry]]
P United States. The railroad trains the conductor in class and on the job. A test on the line where the person will work follows. The certificate must be renewed after at most three years. [[us-cert, us-period]]
P Portugal. The railway hires operators of tickets and sales directly. In the first two years they are on the lowest step of the scale. They learn ticket control, sales, safety duties and the help they give to the driver. [[pt-career, pt-scale, pt-tasks]]
P Saudi Arabia. The railway academy in Buraidah runs a diploma course for station work. It prepares people for services to passengers and freight in stations and on trains. [[sa-train]]
P Languages. Dutch conductors need English for the second pay group and another foreign language for the third. The training for both is part of the career path. [[nl-grade]]
# How selective it is, and where to study
Railways in Portugal, India and the United Kingdom test applicants and send them to a doctor. British companies test mathematics, communication and service, and Portuguese ones add psychological tests. [[uk-entry, uk-health, pt-select, in-need]]
P Spain. Renfe holds written tests on one day in four cities. One paper tests knowledge and the other reasoning, and the session lasts about three hours. [[es-exam]]
P Portugal. After a telephone talk, applicants take psychological and knowledge tests. An interview and a medical examination follow. [[pt-select]]
P United Kingdom. Conductors must pass medical checks and a screening for drugs and alcohol. Experience in a shop, a hotel or another service helps. [[uk-health, uk-entry]]
P India. The test of the East Coast Railway in 2026 was open to its own staff between 18 and 42 years. A degree in any subject was needed. [[in-need]]
P A job after the course. The Dutch railway promises a job to those who finish the college course. The legal fee is \eur{1357} a year. [[nl-voc, nl-voc2]]
!places
# Pay by experience
!pay
P France. The agreement of the branch sets minimum amounts. New staff are in the first class until they pass their training. Later the class depends on the train: suburban trains are lower than high-speed trains. [[fr-class, fr-scale]]
P Netherlands. A conductor starts at \eur{2726} a month for 36 hours and reaches \eur{3262} after five years. Holiday pay of 8 per cent and a December payment of 3 per cent come on top. [[nl-scale, nl-grade, nl-extra]]
P Portugal. Base pay rises slowly, from \eur{949} a month in 2024 to \eur{1018} in the eleventh year. It is paid 14 times a year. [[pt-scale]]
P United States. The median of conductors and yardmasters was \usd{78000} in 2025. A quarter earned less than \usd{65610}. [[us-wage]]
P United Kingdom. The national guide gives \gbp{25000} for beginners and \gbp{37000} with experience. Full-time rail travel assistants had a median of \gbp{46686} in 2025, with extra pay for shifts and hours. [[uk-pay, uk-ashe]]
P Spain. The first grade had a fixed pay of \eur{19428} a year in 2023. The supplement of the post added \eur{1911} on medium-distance trains, and the variable pay \eur{4646}. A specialised operator had a fixed pay of \eur{25861}. [[es-fix, es-sup]]
P India and Brazil. A goods train manager starts at level 5 of the Indian pay table, with a base of \inr{29200} a month. In Brazil the state company of urban trains starts its operational assistants at \brl{2554} a month. Train agents and drivers belong to the same career there. [[in-need, in-l5, br-aso, br-scale]]
# Working conditions
* Hours. Rosters include early mornings, late evenings, Sundays and holidays. A British conductor works 36 to 45 hours a week. [[fr-hours, uk-tasks2]]
* Away from home. The last train of a French shift often ends far from home. The Portuguese agreement pays a daily allowance when the rest is taken away from the home depot. [[fr-hours, pt-away]]
* On the feet. French conductors stand for most of the shift. British ones work in crowded trains and partly outdoors on platforms, in a uniform. [[fr-hours, uk-tasks2]]
* Conflict. Travellers without a ticket and crowded trains lead to arguments. Dutch training includes self-defence and control of one's own reactions. [[fr-event, nl-voc2, nl-int2]]
* Danger on the tracks. Four out of five American conductors work near dangerous equipment every day. Two thirds wear protective equipment daily. [[us-onet, us-onet2]]
* Weight of mistakes. Nine out of ten American conductors say that a mistake could be extremely serious. Two thirds work more than 40 hours in a typical week. [[us-onet, us-onet2]]
# Where it leads
!map
P On board. With years of service conductors move to long-distance trains and higher grades. In Britain the next titles are senior conductor and train manager. [[uk-next, fr-class]]
P Team leader and inspector. In Portugal a team leader directs other conductors, and an inspector checks service and money. Spanish supervisors of train staff had a fixed pay of \eur{36860} in 2023. [[pt-career, es-lead]]
P To the cab. French and British guides both name the change to driver. The conductor then starts a new training. [[fr-next, uk-next]]
P To the office. Experienced conductors train new colleagues or work in a rail operations office. In Portugal conductors already help to train colleagues while they work on trains. [[uk-next, fr-next, pt-train]]
"""
RELATED=[('Train driver','train-driver','drives the train.'),
('Tram and metro driver','tram-and-metro-driver','drives on the network of one city.'),
('Cabin crew','cabin-crew','looks after passengers in an aircraft.'),
('Airport ground agent','airport-ground-agent','checks tickets and helps travellers at the airport.'),
('Bus and coach driver','Book 2','drives passengers on the road.'),
('Railway track worker','Book 1','keeps the track safe.')]
