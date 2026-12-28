exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/rail.py').read())
SLUG='tram-and-metro-driver'; PRE='tramdri'; NO=28; STINT=3
NAME='tram and metro driver'; TITLE='Tram and metro driver'; CHART='a tram and metro driver'
CODES='ISCO-08 8331; O*NET-SOC 53-4041; SOC 2020 8231; CBO 7826-05'
IMG=('tram-and-metro-driver-street','A tram driver waits at a stop in a city street.',"""A city street in light rain in the late afternoon. A plain modern tram in a single pale green colour stands at a stop, seen from the front quarter. Through the large front window the tram driver is clearly visible: a man of about fifty of North African appearance with a short grey beard, in a plain dark jumper over a light shirt without any badge, both hands on the simple controls, looking into the side mirror. A cyclist with a helmet and a woman with a pushchair wait at a crossing in front of the tram. Wet paving stones, trees without leaves, overhead wires, brick houses. Soft grey light with warm lamps. Ordinary natural faces, not any real person. No readable text, no line number, no destination sign, no logo, no advertising, no flag, no city or company livery.""")
GLANCE=[('The job','Drives trams in the street or metro trains in tunnels on fixed lines. [[uk-tasks, pt-ml, nl-ret]]'),
('Route in','Selection tests, then paid training of 1 to 4 months in the company. [[fr-way, nl-train, nl-metro, us-la]]'),
('Licence','Required: the authorisation of the operator for its network. [[fr-auth, nl-train]]'),
('Pay',''),
('Hours','Changing shifts between 4 a.m. and 2 a.m., with weekends and holidays. [[nl-hours, nl-metro2]]'),
('Status','Employee of a city transport company. [[fr-job, nl-pay, es-select]]')]
NOTES="""Neighbours: train driver (national railway, state licence; traidri) and bus and coach driver (Book 2).
UK: notices of First Tram (Croydon), KeolisAmey Metrolink and West Midlands Metro were closed or gone when opened (404, 410), findajob.dwp.gov.uk gave an error page; the figures shown for them in a search engine were not used. bart.gov refuses curl (403). France: offers of France Travail closed; UTPF agreement of 18 February 2026 behind a login, not read. Brazil: Trensurb's plan prints no amounts; MetrôRio and Metrô-DF publish none; salario.com.br barred. Indonesia: jakartamrt.co.id and lrtjakarta.co.id show no notice; the press gives figures, not used. Rate per year in the US: 2,080 hours."""
SOURCES={k:RS[k] for k in 'UK-NCS-TRAM FR-UTPF-23 FR-CIDJ-TRAM FR-RS1200 NL-GVB-JOB NL-GVB-CAO NL-RET-M NL-RET-T ES-MMAD PT-ML-26 PT-VP-26 BR-METSP BR-TRENS IN-GMRC-26 US-LAM-26 US-SF-9163 US-ONET-534041 SA-NLO-26'.split()}
ROWS=[
('uk-tasks','United Kingdom: checks the controls at the start of a shift, follows a timetable along set routes, picks up passengers at stops, keeps in radio contact with the control room, makes announcements, reports failures of signals or equipment','text','text','UK-NCS-TRAM'),
('uk-need','United Kingdom: usually over 21 with a clean driving licence; some school certificates; experience with buses, coaches or trains useful, not essential; screening for drugs and alcohol','21','years','UK-NCS-TRAM'),
('uk-way','United Kingdom: apprenticeship of level 2 in about one year, or start as conductor or passenger assistant; 39 to 42 hours a week','2; 1; 39; 42','level; year; hours','UK-NCS-TRAM'),
('uk-next','United Kingdom: with experience depot manager, route manager, driving trainer or revenue protection','text','text','UK-NCS-TRAM'),
('uk-pay','United Kingdom, national guide: 24,000 a year for beginners, 32,000 with experience; legal minimum for a full-time year 24,780','24000; 32000; 24780','GBP a year','UK-NCS-TRAM'),
('fr-job','France: drives a tram by signals and driving rules, opens and closes the doors, checks brakes and dashboard before the service, informs passengers in an incident, fills in the logbook and writes reports; more than thirty towns have a tram','30','towns','FR-CIDJ-TRAM'),
('fr-way','France: with or without a diploma; car or motorcycle licence; psychological and reaction tests, interview; training by the operator, one month at the Paris operator; people who drive rarely should do some days every two or three months','1; 2; 3','months','FR-CIDJ-TRAM'),
('fr-next','France: a tram driver may become a controller of the line or learn to drive the bus or the metro as well','text','text','FR-CIDJ-TRAM'),
('fr-auth','France: every person with a safety task on a tram, metro or funicular, drivers above all, needs an authorisation; its content is in the safety rules of the operator, approved by the prefect','text','text','FR-RS1200'),
('fr-pay','France, average pay a month of bus and tram drivers in 2023 with bonuses, outside Paris: 2,398 in the first year, 2,809 after 1 to 4 years, 2,980 after 5 to 14, 3,207 after 15 to 24, 3,485 after 25','2398; 2809; 2980; 3207; 3485','EUR a month','FR-UTPF-23'),
('fr-range','France, same report: the averages of the companies go from 1,884 to 2,996 in the first year and from 2,137 to 3,615 after 5 to 14 years; drivers are 65.9 % of all staff','1884; 2996; 2137; 3615; 65.9','EUR a month; %','FR-UTPF-23'),
('nl-need','Netherlands, Amsterdam: age 18, height 1.65 to 2 m, very good sight of colours and signals, good Dutch, good knowledge of the city, certificate of good conduct; no driving licence needed','18; 1.65; 2','years; m','NL-GVB-JOB'),
('nl-select','Netherlands, Amsterdam: selection day with an interview and a knowledge test, then a driving test beside an instructor','text','text','NL-GVB-JOB'),
('nl-train','Netherlands, Amsterdam: 9 weeks of full-time paid training: theory, simulator, types of tram, track and points, behaviour in accidents, traffic rules and tunnels; theory and practical examination','9','weeks','NL-GVB-JOB'),
('nl-hours','Netherlands, Amsterdam: duties between 4.45 and 1.45 o\'clock, at most 8 hours 45 minutes; working days known four weeks ahead, the exact duty four days ahead; a fixed line possible after 18 months','4.45; 1.45; 8.75; 4; 18','hours; weeks; months','NL-GVB-JOB'),
('nl-city','Netherlands, Amsterdam: cyclists cross suddenly, stops are crowded, a car may block the track; often a conductor is on board; control room, planners and team managers support the driver','text','text','NL-GVB-JOB'),
('nl-pay','Netherlands, Amsterdam, 2026: 2,731 a month for 36 hours at the start, up to 3,817; on average 350 to 650 a month more for irregular hours; 8 % holiday pay and a thirteenth month','2731; 3817; 350; 650; 8','EUR a month; %','NL-GVB-JOB'),
('nl-steps','Netherlands, Amsterdam, agreement: scale 5 rises one step every year, from 2,373 at step 0 to 3,467 at step 11 (April 2025), on average 99 a year; five years later scale 6','2373; 3467; 99; 5; 6; 11','EUR a month; steps','NL-GVB-CAO'),
('nl-metro','Netherlands, Rotterdam: metro drivers learn for about 4 months with theory, simulator and rides beside an experienced driver, with pay from the first day','4','months','NL-RET-M'),
('nl-metro2','Netherlands, Rotterdam: the metro driver watches signals, platforms, passengers and timetable from the cab and talks with the traffic control; late duties end about 2 o\'clock at night','2','o\'clock','NL-RET-M'),
('nl-ret','Netherlands, Rotterdam: tram drivers drive through busy streets, past events and shopping areas, answer questions of passengers every day and calm people when it is crowded','text','text','NL-RET-T'),
('es-select','Spain, Madrid metro: age 18, upper secondary diploma; preselection by the employment office, aptitude test, medical examination and course of the company','18','years','ES-MMAD'),
('es-pay','Spain, Madrid metro, 2025: driver, level 9, 39,027.11 base pay a year and 2,286.83 agreement bonus, together 41,313.94; seniority, night and shift pay come on top','39027.11; 2286.83; 41313.94; 9','EUR a year; level','ES-MMAD'),
('es-hours','Spain, Madrid metro: working day of 8 hours for drivers from January 2027, the last 30 minutes paid away from the workplace; extra pay for a start at 5.30','8; 30; 5.30','hours; minutes','ES-MMAD'),
('pt-ml','Portugal, Lisbon metro: prepares, inspects and tests the train, sets number and destination, commands the doors and watches passengers get on and off, finds the cause of an alarm, leads the evacuation in a serious breakdown','text','text','PT-ML-26'),
('pt-ml2','Portugal, Lisbon metro: at most three hours of driving without a break; a separate post drives trains without passengers in yards and workshops','3','hours','PT-ML-26'),
('pt-vp','Portugal, Porto metro: prepares the vehicle with a checklist, sets routes from the cab, repairs simple faults with the control centre, couples vehicles, rides with learners as a guide','text','text','PT-VP-26'),
('pt-hours','Portugal, Porto metro: a day of at most nine hours with the break, and on average at most 7 hours 30 minutes of driving; at most four hours without a break; 12 hours of rest','9; 7.5; 4; 12','hours','PT-VP-26'),
('pt-pay','Portugal, Porto metro, base pay a month 2026: 580 in the training month; level 1 1,362.89; level 2 1,478.05 after 8 months; level 3 1,535.12; level 4 1,595.29; level 5 1,660.65','580; 1362.89; 1478.05; 8; 1535.12; 1595.29; 1660.65','EUR a month; months','PT-VP-26'),
('pt-step','Portugal, Porto metro: the next level comes after three to five years, by the marks of the yearly assessment','3; 5','years','PT-VP-26'),
('br-pay','Brazil, São Paulo metro: lowest wage of the category 3,098.08 a month, agreement 2025-2027','3098.08','BRL a month','BR-METSP'),
('br-need','Brazil, Porto Alegre: secondary school, 24 months in the company in station or security control, internal course; driving, announcements, faults reported to the control centre','24','months','BR-TRENS'),
('in-need','India, Gujarat, 2026: 89 posts of station controller and train operator; engineering diploma, age 18 to 28, medical class A-1, sight of 6/6 without glasses','89; 18; 28','posts; years','IN-GMRC-26'),
('in-test','India, Gujarat: 120 questions in 120 minutes on technical knowledge, Gujarati, reasoning, mathematics and English; then a psychological test','120; 120','questions; minutes','IN-GMRC-26'),
('in-job','India, Gujarat: the work changes between trains, stations, depot and control centre; 8 to 12 hours a day in shifts; surety of 250,000 and three years of service','8; 12; 250000; 3','hours; INR; years','IN-GMRC-26'),
('in-pay','India, Gujarat: 18,000 a month in training, then 20,000 until the end of the first two years; then a contract of five years in the scale 33,000 to 100,000','18000; 20000; 2; 5; 33000; 100000','INR a month; years','IN-GMRC-26'),
('us-la','United States, Los Angeles: train operators need the licence for buses with passengers, a good driving record and normal colour vision; physical test and medical; training of 14 to 16 weeks','14; 16','weeks','US-LAM-26'),
('us-pay','United States, Los Angeles, from July 2026: 28.81 an hour at the start, 42.57 after five years in full time; the same for bus and train; computed for 2,080 hours 59,925 and 88,546 a year','28.81; 42.57; 5; 2080; 59925; 88546','USD an hour; years; hours; USD a year','US-LAM-26'),
('us-sf','United States, San Francisco: at least 21 years, school diploma, one year of work with customers, three years with a driving licence; drives buses, cable cars, streetcars and light rail','21; 1; 3','years','US-SF-9163'),
('us-wage','United States, subway and streetcar operators, May 2025: 10th percentile 55,180; 25th 61,980; median 86,380; 75th 90,140','55180; 61980; 86380; 90140','USD a year','US-ONET-534041'),
('us-onet','United States, survey: closed vehicle every day 100 %; hands on the controls nearly all the time 97 %; the same movements again and again 69 %; sitting 60 %','100; 97; 69; 60','%','US-ONET-534041'),
('us-onet2','United States, survey: more than 40 hours a week 76 %; angry or rude people every day 60 %; exact work extremely important 61 %','76; 60; 61; 40','%; hours','US-ONET-534041'),
]
PAY=[]
add(PAY,'fr',[2398,2809,2980,2980],'G','fr-pay',period='month',per=12,year=2023,note='Averages of the employers\' association for bus and tram drivers with bonuses, without the Paris operator.')
PAY+=[('nl','0',2731,2731,'month','12',2026,'A','base','nl-pay','Amsterdam transport company, 36 hours; thirteenth month, holiday pay and pay for irregular hours left out.',''),
('nl','2-3',2929,3028,'month','12',2026,'E','base','nl-pay nl-steps','','start pay plus the average yearly step of the agreement, 99 euros'),
('nl','5',3226,3226,'month','12',2026,'E','base','nl-pay nl-steps','','start pay plus the average yearly step of the agreement, 99 euros'),
('nl','10',3721,3721,'month','12',2026,'E','base','nl-pay nl-steps','','start pay plus the average yearly step of the agreement, 99 euros')]
add(PAY,'es',[41314]*4,'A','es-pay',year=2025,note='Madrid metro, level 9 with the agreement bonus; pay for seniority, nights and shifts left out.')
add(PAY,'pt',['1362.89','1478.05','1535.12',('1595.29','1660.65')],'A','pt-pay pt-step',period='month',per=14,basis='base',year=2026,note='Porto metro, levels 1 to 5.')
add(PAY,'br',['3098.08']*4,'A','br-pay',period='month',per=12,basis='base',year=2025,note='Lowest wage of all staff of the São Paulo metro; no scale for train operators was found.')
PAY+=[('in','0',18000,20000,'month','12',2026,'S','base','in-pay','Gujarat metro, station controller and train operator; allowances left out.',''),
('in','2-3',33000,33000,'month','12',2026,'S','base','in-pay','',''),
('in','5',36060,36060,'month','12',2026,'E','base','in-pay','','start of the scale plus 3 per cent a year'),
('in','10',41800,41800,'month','12',2026,'E','base','in-pay','','start of the scale plus 3 per cent a year')]
idsa(PAY,86380,'subway and streetcar operators')
PAY+=[('us','0',59925,59925,'year','',2026,'S','base','us-pay','Los Angeles, full time; overtime left out.',''),
('us','2-3',74235,74235,'year','',2026,'E','base','us-pay','','middle between the start and the rate after five years'),
('us','5',88546,88546,'year','',2026,'S','base','us-pay','',''),
('us','10',88546,88546,'year','',2026,'S','base','us-pay','',''),
('uk','0',24780,24780,'year','',2026,'G','total','uk-pay','National guide; the beginner raised to the legal minimum.',''),
('uk','2-3',27200,27200,'year','',2026,'E','total','uk-pay','','a third of the way from beginner to experienced pay in the guide'),
('uk','5',28400,28400,'year','',2026,'E','total','uk-pay','','middle of the range in the guide'),
('uk','10',32000,32000,'year','',2026,'G','total','uk-pay','','')]
EST={'nl':('@m','NL-GVB-CAO'),'in':('@m: 33,000 x 1.03 to the power 3 and 8','IN-GMRC-26'),'us':('@m: 2,080 hours x 35.69','US-LAM-26'),'uk':('@m','UK-NCS-TRAM'),**idsa_est(86380,'US-ONET-534041')}
MEASURE="""Pay before tax, counted from the first day of paid training or of the first post. Dutch, Spanish, Portuguese and American rows show one city each, and other cities pay differently. The French averages include bus drivers, because the report counts both together. The Brazilian amount is the lowest wage of the São Paulo metro for any job. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='tram and metro drivers'; SHORT='tram drivers'
PEOPLE=('18/52/35, 44/80/62, 22/64/42, 30/70/50, 14/52/32',(97,13,96,12),'attention in dense traffic or dark tunnels; patience with passengers; shifts that start before dawn or end after midnight')
FLOW=([('a',0,0,'Application,\\\\ interview'),('b',1,0,'Aptitude and\\\\ medical tests'),('c',2,0,'Paid course,\\\\ simulator'),('d',3,0,'Examination,\\\\ authorisation')],[('a','b'),('b','c'),('c','d')],'nl-select, es-select, nl-train, fr-auth','From the application to the first service alone.')
RW=('4.4cm','4.8cm')
ROUTE=[
('fr','\\loc{conducteur de tramway, de métro}','about 1 month or more','no diploma; car licence; tests','fr-way'),
('nl','\\loc{trambestuurder, metrobestuurder}','9 weeks for trams, 4 months for the metro','18 years; colour vision','nl-need, nl-train, nl-metro'),
('es','\\loc{maquinista de metro}','course of the company','upper secondary diploma; 18 years','es-select'),
('pt','\\loc{maquinista}','1 month with training pay','no figure found','pt-pay'),
('br','\\loc{operador de trem}','internal course','secondary school; 24 months in the company','br-need'),
('in','train operator','part of the first 2 years','engineering diploma; 18 to 28 years; test','in-need, in-pay'),
('id','\\loc{masinis}','course, state test','upper secondary school; 160 cm','traidri:id-need'),
('sa','train driver','diploma of the railway academy','no figure found','traidri:sa-train'),
('us','train operator','14 to 16 weeks','bus licence; colour vision; good record','us-la'),
('uk','tram driver','about 1 year as an apprentice','over 21 with a driving licence','uk-need, uk-way'),
]
PLACES=[
('fr','city networks; the Paris operator','tests and interview','fr-way'),
('nl','GVB Amsterdam, RET Rotterdam','selection day with a driving test','nl-select, nl-metro'),
('es','Metro de Madrid','aptitude test, medical, course','es-select'),
('pt','ViaPorto, Metropolitano de Lisboa','next pay level after 3 to 5 years','pt-step'),
('br','Trensurb, Metrô de São Paulo','posts for staff in service','br-need'),
('in','Gujarat Metro Rail Corporation','\\num{89} posts in 2026','in-need'),
('id','accredited training bodies','state test','traidri:id-need'),
('sa','Saudi Railway Academy, Buraidah','diploma in train driving','traidri:sa-train'),
('us','LA Metro; Muni in San Francisco','physical test and medical','us-la, us-sf'),
('uk','tram companies','some school certificates','uk-need, uk-way'),
]
MAP=(['Conductor or\\\\ bus driver','Tram and\\\\ metro driver','Driving\\\\ trainer','Depot or\\\\ line manager'],['Line\\\\ controller','Service or\\\\ ticket team','Yard\\\\ driver','Train\\\\ driver'],'uk-way, uk-next, fr-next, pt-ml2','Common moves. Dashed: other work with trains and passengers.')
MAPFROM=1
BODY=r"""
# The job
A tram and metro driver carries passengers across a city on rails. Trams share the street with cars and cyclists. Metro trains run on their own track, often in tunnels. [[nl-city, nl-metro2, pt-ml]]
* Before the start. The driver tests brakes, doors, lights and controls and fills in a checklist. [[fr-job, uk-tasks, pt-vp]]
* On the line. The driver keeps the timetable, obeys the signals and stops at every station. [[uk-tasks, nl-metro2]]
* Doors. The driver opens and closes them and watches people get on and off. [[fr-job, pt-ml]]
* Contact. A radio links the cab with the control room. [[uk-tasks, nl-metro2]]
* Information. Announcements tell passengers about delays and changes. [[uk-tasks, fr-job]]
* After the trip. Faults and incidents go into the logbook or a report. [[fr-job, uk-tasks]]
P The street. In Amsterdam cyclists cross without warning, stops are full, and a car may stand on the track. The tram driver has to see this early. Passengers ask questions at the stops, and in Rotterdam the driver also calms people when it is crowded. [[nl-city, nl-ret]]
P The tunnel. The metro driver sits alone in the cab and watches signals, platforms and the clock. In Lisbon the driver sets the number and the destination of the train. If an alarm sounds, the driver looks for the cause and resets it. [[nl-metro2, pt-ml]]
P Behind the driver. The control room follows all trams and trains and sends help. Planners write the duties, and team managers look after the staff. In Amsterdam a conductor often rides along and helps the passengers. [[nl-city]]
P A breakdown. Drivers in Porto repair simple faults themselves while the control centre advises them by radio. They can set the points from the cab and couple two vehicles. After a serious breakdown in Lisbon the driver leads the passengers out of the train. [[pt-vp, pt-ml]]
P Different from the train driver. A train driver (\cref{ch:train-driver}) works on the national railway, holds a state licence and may cover more than a hundred kilometres of line a day. Tram and metro drivers stay in one city network. They learn in weeks or months, and the operator itself gives the authorisation. [[traidri:es-lic, traidri:fr-check, nl-train, fr-auth]]
P Different from the bus driver (Book 2). In Amsterdam a bus driver needs a car licence before the training starts. Future tram and metro drivers need no driving licence at all. Los Angeles, however, asks its train operators for the licence for buses. [[nl-need, us-la]]
P More than one role. In Gujarat the same person drives trains, controls a station and works in the depot or the control centre, as the company needs. Drivers in San Francisco may be trained for buses, streetcars, cable cars or light rail. [[in-job, us-sf]]
!people
# A working day
An early duty on a tram line in a large city, from Dutch, French, British and Portuguese documents. [[nl-hours, fr-job, uk-tasks, pt-hours]]
T 5.10. The driver signs in at the depot, collects the duty sheet and reads the notices about road works. [[pt-vp, nl-hours]]
T 5.25. Check of brakes, doors, lights and bell. One lamp is dark, and a technician changes it. [[fr-job, pt-vp]]
T 5.50. First trip. Cleaners and hospital staff get on at the outer stops. [[uk-tasks]]
T 7.45. School time. At a crossing two cyclists ride out in front of the tram, and the driver brakes hard and rings the bell. [[nl-city]]
T 9.20. Break of 55 minutes at the terminus with other drivers. [[pt-hours, nl-city]]
T 10.30. A delivery van stands on the track. The control room sends help, and the driver tells the passengers why the tram is waiting. [[nl-city, uk-tasks]]
T 12.15. A visitor asks for the way to the museum. The driver answers at the stop and closes the doors. [[nl-ret]]
T 13.20. End of the duty. The driver writes a short report about the van and hands over the tram. [[fr-job, uk-tasks]]
# Routes in
Companies train their drivers themselves and pay them during the course. School certificates count less than tests of attention, sight and behaviour. [[nl-train, nl-metro, fr-way, es-select]]
!flow
!route
P France. Some companies ask for no diploma. Applicants need a car or motorcycle licence and take psychological and reaction tests. The authorisation is valid for the network of the operator, whose safety rules are approved by the state. [[fr-way, fr-auth]]
P Netherlands. The Amsterdam course lasts nine weeks. It covers theory, simulator, types of tram, track and points, accidents and tunnels. Metro drivers in Rotterdam learn for about four months. [[nl-train, nl-metro]]
P United States. Los Angeles trains train operators for 14 to 16 weeks. San Francisco asks for a school diploma, a minimum age of 21 and a year of work with customers. [[us-la, us-sf]]
P United Kingdom. An apprenticeship takes about a year. Applicants are usually over 21 and hold a driving licence. Experience with a bus, a coach or a train helps but is not needed. Some drivers first work as conductors or passenger assistants and move up inside the company. [[uk-way, uk-need]]
P India and Brazil. The Gujarat metro takes engineering diploma holders from 18 to 28 years. In Porto Alegre train operators are chosen from staff with 24 months in the stations or in security. [[in-need, br-need]]
P Indonesia and Saudi Arabia. Indonesian drivers need the crew certificate of the ministry, which ends with a state test. The Saudi Railway Academy offers a diploma in train driving. [[traidri:id-need, traidri:sa-train]]
# How selective it is, and where to study
Few companies ask for long studies, but eyes, health and reactions must be good. [[nl-need, us-la, in-need, fr-way]]
P Selection in Amsterdam. Applicants know the streets and tram lines of the city. They have an interview and a knowledge test on one day. Then they drive a tram beside an instructor. [[nl-need, nl-select]]
P Selection in Madrid. The employment office makes a first choice among applicants with an upper secondary diploma. An aptitude test, a medical examination and the course of the metro follow. [[es-select]]
P Test in Gujarat. A paper of 120 questions covers technical knowledge, the Gujarati language, reasoning, mathematics and English. A psychological test comes next. There were 89 posts in 2026. [[in-test, in-need]]
P Staying in practice. French advice for people who drive only now and then is to take some days of driving every two or three months. The authorisation covers a stated safety task. Whoever changes to another task or network is trained for it. [[fr-way, fr-auth]]
P Body and eyes. Amsterdam sets a height from 1.65 to 2 metres. Gujarat asks for full sight without glasses. British companies test for drugs and alcohol. [[nl-need, in-need, uk-need]]
!places
# Pay by experience
!pay
P France. The employers' association reports averages for bus and tram drivers outside Paris in 2023. They rise from \eur{2398} a month in the first year to \eur{3485} after 25 years. In the first year the companies' averages go from \eur{1884} to \eur{2996}. [[fr-pay, fr-range]]
P Netherlands. Amsterdam starts at \eur{2731} for 36 hours and goes up to \eur{3817}. Work in the evening and at weekends adds \eur{350} to \eur{650} a month on average. [[nl-pay]]
P Spain. A metro driver in Madrid has \eur{39027} of base pay a year and a bonus of \eur{2287}. The base pay is the same from the first year. [[es-pay]]
P United States. Los Angeles pays \usd{28.81} an hour at the start and \usd{42.57} after five years. Bus and train operators have the same rates. [[us-pay]]
P India. The Gujarat metro pays \inr{18000} a month in training and \inr{20000} afterwards. After two years a scale from \inr{33000} to \inr{100000} applies. [[in-pay]]
P Portugal. In Porto the training month is paid with \eur{580}. A higher level follows after eight months, and later levels take three to five years each. [[pt-pay, pt-step]]
# Working conditions
* Early and late. Duties in Amsterdam lie between 4.45 and 1.45. The working days are known four weeks ahead. [[nl-hours]]
* Breaks. Drivers in Lisbon drive for at most three hours at a time. In Porto the average is at most seven and a half hours of driving a day. [[pt-ml2, pt-hours]]
* Rest. Porto gives 12 hours of rest between two duties. A driver there may drive at most four hours without a break. [[pt-hours]]
* The cab. In an American survey 97 per cent of the drivers have their hands on the controls nearly all the time. For 69 per cent the same movements return again and again. [[us-onet]]
* Difficult people. In the same survey 60 per cent meet angry or rude people every day. [[us-onet2]]
* Madrid from 2027. The working day of metro drivers has eight hours. The last half hour is paid but need not be spent at work. A start at 5.30 brings extra pay. [[es-hours]]
* A bond. Drivers in Gujarat promise three years of service and stand surety for \inr{250000}. Their days last 8 to 12 hours. [[in-job]]
# Where it leads
!map
P Inside the cab. In Amsterdam drivers can ask for a fixed line after 18 months. Porto drivers ride with learners as guides, and British ones can become trainers. [[nl-hours, pt-vp, uk-next]]
P To the control room. In France a tram driver can become a controller, who watches the whole line and keeps the distances between the trams. Others learn to drive the bus or the metro too. [[fr-next]]
P Management. Depot manager and route manager are the next steps named in the United Kingdom. Ticket control is another field. [[uk-next]]
P National railway. Train drivers need a separate licence with its own training. In Spain this training has at least 425 hours, and the certificate for lines and vehicles needs further hours. [[traidri:es-lic, traidri:es-hours]]
"""
RELATED=[('Railway traffic controller','railway-traffic-controller','regulates the trains of a whole region.'),
('Train driver','train-driver','drives on the national railway.'),
('Train conductor','train-conductor','looks after passengers and doors on a train.'),
('Railway signaller','railway-signaller','sets signals and points.'),
('Bus and coach driver','Book 2','drives passengers on the road.')]
