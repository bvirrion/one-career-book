exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/rail.py').read())
SLUG='train-driver'; PRE='traidri'; NO=24; STINT=3
NAME='train driver'; TITLE='Train driver'; CHART='a train driver'
CODES='ISCO-08 8311; O*NET-SOC 53-4011; SOC 2020 8231'
IMG=('train-driver-cab','A train driver in the cab of a passenger train.',"""Inside the cab of a modern electric passenger train at sunrise, seen from behind and slightly to the side. A train driver, a woman of about thirty-five of Northern European appearance with short red hair, in a plain grey uniform shirt without any badge, sits in the driver's seat with her left hand on the speed lever and looks ahead through the large windscreen. Outside two parallel tracks run through flat fields with light mist, with overhead wires and one signal mast in the distance. The control desk has plain buttons and levers; the displays are dark and show nothing readable. A high-visibility vest hangs on a hook. Warm low light, calm mood. Ordinary natural face, not any real person. No readable text, no numbers, no logo, no brand, no flag, no railway company livery.""")
GLANCE=[('The job','Drives passenger or goods trains by signals and timetable. [[uk-tasks, fr-line, pt-tasks]]'),
('Route in','School diploma, tests and a medical, then paid training of one to two years. [[nl-train, uk-entry, fr-entry]]'),
('Licence','Required: a driver licence or state certificate, and approval for each line and type of train. [[es-lic, us-cert, id-need]]'),
('Pay',''),
('Hours','Shifts around the clock, weekends, some nights away. [[fr-hours, uk-hours]]'),
('Status','Employee of a passenger or freight railway. [[pt-tasks, uk-next, fr-line]]')]
NOTES="""Pay counts from the first day of training. French class 1 raised to the legal minimum. India after ten years: level 6 assumed; the notices of the recruitment boards (rrbcdg.gov.in) and the pay paper of the Southern Railway did not answer. Rows used by other rail careers: traidri:es-hours, traidri:in-alp."""
SOURCES={k:RS[k] for k in 'UK-NCS-DRIV NL-NS-CAO NL-NS-INT NL-NS-DRIV NL-NS-PAR ES-RENFE-23 ES-FOM PT-CP-24 PT-CP-CAR FR-JUR-FER FR-CGT-TRAC FR-FT-DRIV BR-CBTU-26 BR-TRENS IN-ECOR-26 IN-7CPC-NII ID-PM4 SA-SRP US-ONET-534011 US-CFR-240 US-CFR-240V SA-NLO-26'.split()}
SOURCES['UK-ASHE-25']=('Office for National Statistics, Annual Survey of Hours and Earnings 2025, table 14 (shared table)','data/derived/uk_ashe2025r_t14.csv')
ROWS=[
('fr-start','France: about 1 hour 30 before departure the driver collects the data of the train (type, load, number of cars) and of the line, with timetable, incidents and changes','1.5','hours','FR-FT-DRIV'),
('fr-line','France: alone in the cab the driver controls the speed and watches the signals; in a technical failure gives a radio alert, informs the travellers and makes the first repairs; keeps a logbook and writes reports; passengers or goods','text','text','FR-FT-DRIV'),
('fr-check','France: the driver checks the control devices before the trip; more than a hundred kilometres of line a day','100','km','FR-FT-DRIV'),
('fr-shunt','France: drivers of shunting and local lines move empty or goods trains in stations, yards and depots of a limited area and put trains together','text','text','FR-FT-DRIV'),
('fr-hours','France: hours vary by roster, with nights, Saturdays, Sundays and holidays and rest away from home; medical check once a year','1','check a year','FR-FT-DRIV'),
('fr-entry','France: vocational certificate or upper secondary diploma, all subjects; training paid by the employer, 4 to 12 months; the selection is described as strict','4; 12','months','FR-FT-DRIV'),
('fr-class','France: people in driver training are hired in class 1 and get the class of their job once they can hold the post; shunting and local drivers class 3, line drivers class 4','1; 3; 4','classes','FR-CGT-TRAC'),
('fr-scale','France, minimum pay of the railway branch, 2026, a year, at entry and after 3, 6 and 9 years: class 1 22,641; class 3 24,839, 25,212, 25,590, 25,974; class 4 26,566, 26,964, 27,369, 27,779','22641; 24839; 25212; 25590; 25974; 26566; 26964; 27369; 27779','EUR a year','FR-JUR-FER'),
('nl-train','Netherlands, paid internal training: about 12 months; safe driving, signals, rules and safety systems; national examination, then types of trains and lines, 55 days with a mentor and a practical examination','12; 55','months; days','NL-NS-INT'),
('nl-train2','Netherlands: contract of 36 hours from the first day; level 3 of vocational education expected; practice in a simulator; the state permit alone does not allow driving for the company','36; 3','hours a week; level','NL-NS-INT'),
('nl-voc','Netherlands: vocational course of level 3, two years, at four colleges; one week of placement a month in the first year, more in the second','3; 2; 4; 1','level; years; colleges; week','NL-NS-DRIV'),
('nl-need','Netherlands, vocational course: age 16 and a half, height 1.60 to 1.96 m for safety reasons, good hearing and colour vision; simulator and safety talk are subjects','16.5; 1.60; 1.96','years; m','NL-NS-PAR'),
('nl-grade','Netherlands: drivers start in pay group 54, move to 55 after 1.5 years when fully qualified, to 56 after 2.5 more years and to 57 after 5 more years; yearly refresher course required','54; 55; 56; 57; 1.5; 2.5; 5','groups; years','NL-NS-CAO'),
('nl-scale','Netherlands, pay a month for 36 hours from 1 March 2026: group 54 step 7 2,725.56; group 55 step 9 2,981.52, step 10 3,088.44; group 56 step 12 3,353.76; group 57 step 17 3,890.88','2725.56; 2981.52; 3088.44; 3353.76; 3890.88','EUR a month','NL-NS-CAO'),
('nl-night','Netherlands: a night shift may contain at most 8.5 hours of work without overtime','8.5','hours','NL-NS-CAO'),
('es-lic','Spain: a driver needs a licence of the state and a certificate for the lines and vehicles; upper secondary diploma or vocational technician; certificate of physical and mental fitness','text','text','ES-FOM'),
('es-hours','Spain: at least 425 hours for the licence, 120 of them practical and 56 driving; at least 725 hours for the certificate of category B, 380 of them practical and 160 driving','425; 120; 56; 725; 380; 160','hours','ES-FOM'),
('es-step','Spain, national railway: from entry driver to driver after 2 years, to principal driver after 2 more, to chief driver after 3 more','2; 2; 3','years','ES-RENFE-23'),
('es-pay','Spain, national railway, 2023, fixed pay and driving supplement a year: entry driver 20,406.60 and 1,194.96; driver 26,751.96 and 2,389.80; principal driver 31,105.20 and 5,974.68; chief driver 38,391.48 and 8,364.60','20406.60; 1194.96; 26751.96; 2389.80; 31105.20; 5974.68; 38391.48; 8364.60','EUR a year','ES-RENFE-23'),
('es-teach','Spain: instructor drivers are chosen among principal and chief drivers with a licence and a certificate of category B','text','text','ES-RENFE-23'),
('pt-tasks','Portugal, duties: prepare and test the locomotive, drive passenger or goods trains, pass on information, report dangers, move and put together trains, check brakes, find and remove faults','text','text','PT-CP-24'),
('pt-age','Portugal: minimum age 18 for drivers and 20 for technical drivers, who may also drive in the European network and instruct learners','18; 20','years','PT-CP-24'),
('pt-scale','Portugal, pay a month, 14 payments, 2024: 1,096.98 in the first year, 1,115.03 for two years, 1,143.24 for two years, 1,177.07 for three years, 1,216.55 for the next four','1096.98; 1115.03; 1143.24; 1177.07; 1216.55','EUR a month','PT-CP-24'),
('pt-career','Portugal: the career goes from driver to technical driver, traction assistant, traction inspector and chief traction inspector; inspectors supervise the drivers and check the quality of driving','text','text','PT-CP-CAR'),
('br-scale','Brazil, urban train company of the state, pay a month from May 2026: level 106 2,553.85; level 107 2,614.85; level 108 2,677.66; level 111 2,877.20','2553.85; 2614.85; 2677.66; 2877.20','BRL a month','BR-CBTU-26'),
('br-need','Brazil, Porto Alegre urban train: secondary school, 24 months in station or security control of the company and an internal course','24','months','BR-TRENS'),
('br-tasks','Brazil, same company: drive by technical instructions and rosters, report faults of train and track to the control centre, bring the train back to working order, move trains in yards, make announcements','text','text','BR-TRENS'),
('in-alp','India, East Coast Railway, 2026: assistant loco pilot, pay level 2; school leaving certificate with trade certificate, apprenticeship or engineering diploma; medical class A-1; 1,046 posts for staff in service','2; 1046','level; posts','IN-ECOR-26'),
('in-test','India, same notice: computer-based test of 100 questions in 120 minutes on mathematics, reasoning, basic science and the trade, then a computer-based aptitude test','100; 120','questions; minutes','IN-ECOR-26'),
('id-need','Indonesia: crew certificate valid for four years; at least 160 cm tall, not colour-blind, healthy, upper secondary school, training course and state test','160; 4','cm; years','ID-PM4'),
('id-role','Indonesia: the driver runs the train and is the leader of the journey; an assistant driver helps','text','text','ID-PM4'),
('id-steps','Indonesia: second-level certificate after one year or 2,000 hours at the first level; third level after four more years or 8,000 hours','1; 2000; 4; 8000','years; hours','ID-PM4'),
('sa-train','Saudi Arabia, railway academy: diploma in train driving, for driving trains and railway vehicles','text','text','SA-SRP'),
('us-tasks','United States, tasks: read signals, orders and rules, watch gauges for speed, battery and air pressure, watch the track for obstacles, confer with the conductor and the traffic control centre by radio','text','text','US-ONET-534011'),
('us-tasks2','United States, tasks: inspect locomotives before and after runs, answer emergencies and breakdowns by the safety rules, check brake tests at yards, report accidents, signal faults and delays','text','text','US-ONET-534011'),
('us-onet','United States, survey of locomotive engineers: protective equipment every day 98 %; very high responsibility for the safety of others 79 %; a mistake extremely serious 78 %','98; 79; 78','%','US-ONET-534011'),
('us-onet2','United States, survey: distracting noise every day 77 %; outdoors in all weather every day 64 %; decisions that affect others every day 80 %','77; 64; 80','%','US-ONET-534011'),
('us-wage','United States, locomotive engineers, May 2025: 10th percentile 60,680; 25th 75,190; median 81,410; 75th 93,260','60680; 75190; 81410; 93260','USD a year','US-ONET-534011'),
('us-cert','United States: a railroad must train and test its engineers in class, in driving skill and on the features of the line, under a qualified instructor; continuing education is required','text','text','US-CFR-240'),
('us-train','United States: initial training covers personal safety, operating rules, mechanical condition of equipment, train handling, the features of the line and federal safety rules; the instructor sits in the same control compartment whenever possible','text','text','US-CFR-240'),
('us-eyes','United States: visual acuity of 20/40, a field of vision of 70 degrees in each eye, colour vision for signals, and a hearing limit','70','degrees','US-CFR-240V'),
('uk-tasks','United Kingdom: check controls before and after trips, follow the schedule, signals and speed limits, speak with control centres and signallers, make announcements, record faults and delays','text','text','UK-NCS-DRIV'),
('uk-hours','United Kingdom: 36 to 42 hours a week, evenings, weekends and holidays, shifts; noise; nights away possible','36; 42','hours a week','UK-NCS-DRIV'),
('uk-pay','United Kingdom, guide: 28,000 a year for beginners, 69,000 with experience','28000; 69000','GBP a year','UK-NCS-DRIV'),
('uk-entry','United Kingdom: good school certificates in English and mathematics, age 18, assessments, medical and interviews; training or apprenticeship of level 3 for 1 to 2 years; home within 45 minutes to 1 hour of the depot','18; 3; 1; 2; 45; 1','years; level; minutes; hour','UK-NCS-DRIV'),
('uk-start','United Kingdom: many start as passenger assistant, conductor or revenue officer and apply for a trainee post later; also the way into the underground in London','text','text','UK-NCS-DRIV'),
('uk-next','United Kingdom: passenger, freight or engineering trains; later instructor in class, simulator and cab; supervisor of drivers; operations management','text','text','UK-NCS-DRIV'),
('uk-ashe','United Kingdom, train and tram drivers, full-time, 2025: 10th percentile 49,258.70; 25th 66,676.10; median 76,348.50','49258.70; 66676.10; 76348.50','GBP a year','UK-ASHE-25'),
]
PAY=[]
add(PAY,'fr',[22768,(24839,26566),(25212,26964),(25974,27779)],'A','fr-scale fr-class',basis='base',note='Minimum pay of the railway branch: class 1 in training, raised to the legal minimum, then class 3 (shunting, local lines) to class 4 (lines).')
add(PAY,'nl',['2725.56',('2981.52','3088.44'),'3353.76','3890.88'],'A','nl-scale nl-grade',period='month',per=12,basis='base',note='Agreement of the national railway, one step a year from the step for adults; holiday pay not included.')
add(PAY,'es',[21602,29142,37080,46756],'A','es-pay es-step',year=2023,basis='base',note='Agreement of the national railway: entry driver, driver, principal driver, chief driver, with the driving supplement; variable pay not included.')
add(PAY,'pt',['1096.98',('1115.03','1143.24'),'1177.07','1216.55'],'A','pt-scale',period='month',per=14,year=2024,basis='base',note='Company agreement of the national railway, steps by years of service.')
PAY+=[('br','0','2553.85','2553.85','month','12',2026,'S','base','traicon:br-aso br-scale','Pay table of a state company of urban trains, first level; later levels placed by us.',''),
('br','2-3','2614.85','2614.85','month','12',2026,'E','base','traicon:br-aso br-scale','','one level every two years assumed'),
('br','5','2677.66','2677.66','month','12',2026,'E','base','traicon:br-aso br-scale','','one level every two years assumed'),
('br','10','2877.20','2877.20','month','12',2026,'E','base','traicon:br-aso br-scale','','one level every two years assumed'),
('in','0',19900,19900,'month','12',2026,'S','base','in-alp scipay:in-l2','Assistant loco pilot, level 2 of the public pay table; allowances left out.',''),
('in','2-3',21100,21700,'month','12',2026,'S','base','in-alp scipay:in-l2','',''),
('in','5',23100,23100,'month','12',2026,'S','base','in-alp scipay:in-l2','',''),
('in','10',35400,35400,'month','12',2026,'E','base','scipay:in-l6','','loco pilot at the level of a station master (level 6) assumed')]
idsa(PAY,81410,'locomotive engineers')
add(PAY,'us',[60680,75190,81410,93260],'O','us-wage',year=2025,note='Locomotive engineers, passenger and freight.')
PAY+=[('uk','0',28000,28000,'year','',2026,'G','total','uk-pay','National guide for beginners and with experience; between them national figures for train and tram drivers.',''),
('uk','2-3',49259,49259,'year','',2025,'E','total','uk-ashe','','lowest tenth of train and tram drivers'),
('uk','5',66676,66676,'year','',2025,'E','total','uk-ashe','','lowest quarter of train and tram drivers'),
('uk','10',69000,69000,'year','',2026,'G','total','uk-pay','','')]
EST={'br':('@m','BR-CBTU-26'),'in':('@m: first cell of level 6','IN-ECOR-26'),
'us':('@m','US-ONET-534011'),'uk':('@m','UK-ASHE-25'),**idsa_est(81410,'US-ONET-534011')}
MEASURE="""Pay before tax, counted from the first day of training. France shows the minimum pay of the railway branch; money for nights, Sundays and driving comes on top, and no figure for the national railway could be read. The Netherlands, Spain, Portugal, Brazil and India show the base pay of an agreement or a public table. We placed the American and British national percentiles on the years. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='train drivers'; SHORT='drivers'
PEOPLE=('20/58/38, 52/86/70, 18/58/36, 26/66/46, 12/48/29',(102,12,98,12),'long attention to signals while alone; strict rules and fast reaction in an emergency; early, late and night shifts')
FLOW=([('a',0,0,'School\\\\ diploma'),('b',1,0,'Tests, interview,\\\\ medical'),('c',2,0,'Licence course,\\\\ simulator'),('d',3,0,'Lines and trains\\\\ with a mentor'),('e',0,-1.7,'Conductor or\\\\ station staff')],[('a','b'),('b','c'),('c','d'),('e','b')],'nl-train, uk-entry, uk-start, es-lic','From school or another railway job to the cab.')
RW=('4.4cm','4.8cm')
ROUTE=[
('fr','\\loc{conducteur de train}','4 to 12 months, paid','vocational certificate or upper secondary diploma','fr-entry'),
('nl','\\loc{machinist}','12 months in the company, or 2 years at a college','level 3 of working and thinking; colour vision','nl-train, nl-voc, nl-need'),
('es','\\loc{maquinista}','at least 425 and 725 hours','upper secondary diploma or technician','es-lic, es-hours'),
('pt','\\loc{maquinista}','company training and certificate','18 years; tests and medical','pt-age, traicon:pt-select'),
('br','\\loc{maquinista, operador de trem}','internal course','secondary school; 24 months in the company','br-need'),
('in','assistant loco pilot','no figure found','trade certificate or diploma; test; medical class A-1','in-alp, in-test'),
('id','\\loc{masinis}','course, state test; 3 levels','upper secondary school; 160 cm; colour vision','id-need, id-steps'),
('sa','train driver','diploma of the railway academy','no figure found','sa-train'),
('us','locomotive engineer','class, practice and line training','vision and hearing tests','us-cert, us-eyes'),
('uk','train driver','1 to 2 years','school certificates; 18 years; assessments','uk-entry'),
]
PLACES=[
('fr','SNCF Voyageurs depots in all regions; freight companies','no figure found','fr-line'),
('nl','ROC Amsterdam, STC Rotterdam, ROC Twente, Koning Willem I College','no figure found','nl-voc'),
('es','approved training centres; Renfe','no figure found','es-lic'),
('pt','CP, Comboios de Portugal','no figure found','pt-career'),
('br','state companies such as Trensurb, Porto Alegre','posts for staff in service','br-need'),
('in','East Coast Railway, notice of 2026','\\num{1046} posts for staff in service','in-alp'),
('id','accredited training bodies','state test','id-need'),
('sa','Saudi Railway Academy, Buraidah','one diploma for train driving','sa-train'),
('us','each railroad trains its own engineers','tests by the railroad','us-cert'),
('uk','train operating companies','assessments, medical and interviews','uk-entry'),
]
MAP=(['Trainee\\\\ driver','Driver on\\\\ own lines','Principal\\\\ driver','Chief driver or\\\\ driver manager'],['Instructor,\\\\ simulator','Traction\\\\ inspector','Operations\\\\ management','High-speed or\\\\ freight trains'],'es-step, uk-next, pt-career, es-teach','Common moves. Dashed: other work with trains and drivers.')
MAPFROM=2
BODY=r"""
# The job
A train driver takes passengers or goods from one place to another by rail. The driver controls speed and brakes and obeys the signals beside the track. [[uk-tasks, fr-line]]
* Preparation. The driver collects the data of the train and the line: load, number of cars, timetable, works and faults. [[fr-start]]
* Checks. Controls, brakes and safety devices are tested before the trip. The locomotive is inspected again afterwards. [[fr-check, pt-tasks, us-tasks2]]
* Driving. The eyes move between signals, track and gauges. Speed follows the limits of the line. [[us-tasks, uk-tasks]]
* Talking. The radio connects the cab with signallers, the control centre and the conductor. [[uk-tasks, us-tasks]]
* Faults. When something breaks, the driver gives the alert, informs the travellers and tries a first repair. [[fr-line, pt-tasks]]
P Alone in front. A French driver works alone in the cab and covers more than a hundred kilometres of line a day. In Indonesia an assistant may ride along, but the driver leads the journey. [[fr-line, fr-check, id-role]]
P Lines and types. The state licence is only the first paper. In Spain a second certificate names the lines and the vehicles. In the Netherlands drivers also learn each type of train of the company and each line they will use. [[es-lic, nl-train, nl-train2]]
P Passengers and goods. Some drivers carry travellers, others goods or trains for track works. Drivers of shunting and local lines move empty cars in yards and put trains together. [[uk-next, fr-shunt, pt-tasks]]
P The other people. Signallers set the route, the control centre changes the plan, and conductors look after the travellers. In Brazil the driver reports every fault of train or track to the control centre. [[uk-tasks, us-tasks, br-tasks]]
P Different from the conductor. The train conductor (\cref{ch:train-conductor}) works among the passengers and gives the sign to leave. The driver prepares the machine, reads the signals and answers for the speed. Dutch drivers train for twelve months, conductors for 16 weeks. [[us-tasks, nl-train, traicon:nl-int, traicon:nl-learn]]
P Different from tram and metro drivers. Tram and metro drivers (\cref{ch:tram-and-metro-driver}) stay on the network of one town. Train drivers share long lines with other trains, some of them in other countries, and need a state licence for this. [[pt-age, es-lic, uk-next]]
!people
# A working day
An early shift of a driver of regional passenger trains, from the tasks in French, British, Portuguese and American documents. [[fr-start, uk-tasks, pt-tasks, us-tasks]]
T 4.15. At the depot the driver reads the sheets for the train and the line. Works slow the traffic near the second station. [[fr-start]]
T 4.40. The train stands in the yard. The driver starts the systems, checks the cab and tests the brakes. [[fr-check, pt-tasks]]
T 5.45. The signal turns green, and the conductor gives the sign. The first train of the day leaves with a few travellers. [[uk-tasks, us-tasks]]
T 6.30. The driver slows down for the works. Workers in orange stand beside the track. [[fr-start, us-tasks]]
T 7.20. The signal ahead stays red. The driver calls the signaller, waits and tells the passengers why. [[uk-tasks]]
T 8.30. Break at the terminal station. Then the driver changes the cab and takes the train back. [[uk-tasks]]
T 10.10. A door reports a fault. The driver goes back, closes it by hand and writes the report. [[fr-line, pt-tasks]]
T 12.20. The train is in the depot again. The driver inspects it, signs the logbook and goes home. [[us-tasks2, fr-line]]
# Routes in
A school diploma or a trade certificate is enough to apply. The railway pays for the training, and the trainee is an employee from the first day in France and the Netherlands. [[fr-entry, nl-train2, in-alp]]
!flow
!route
P France. The course lasts four to twelve months, depending on the post. All subjects of the vocational certificate or the upper secondary diploma are accepted. The employer pays for everything. [[fr-entry]]
P Netherlands. The internal training takes about twelve months. It ends with a national examination, 55 days beside a mentor and a practical test on the company's trains. [[nl-train]]
P Netherlands, for school leavers. Four colleges teach a course of two years. In the first year students spend one week a month on trains, in the second year more. [[nl-voc]]
P Spain. The licence needs at least 425 hours of lessons, and the certificate for lines and vehicles at least 725. Practice includes 56 and 160 hours of real driving. [[es-hours]]
P Indonesia. A crew certificate is valid for four years and has three levels. The second needs one year or \num{2000} hours of work, the third four more years or \num{8000} hours. [[id-need, id-steps]]
P Brazil. The urban train of Porto Alegre takes drivers from its own staff. They have finished secondary school, worked 24 months in station or security control and passed an internal course. [[br-need]]
P United States. Each railroad trains its engineers in class and in the cab. Lessons cover safety, rules, the state of the equipment, train handling and the features of the line. An instructor sits in the same cab whenever possible. [[us-cert, us-train]]
P Saudi Arabia. The railway academy in Buraidah offers a diploma in train driving. It leads to work on trains and other railway vehicles. [[sa-train]]
P United Kingdom. Trainees come from outside or from other railway jobs. Training takes one to two years and may be an apprenticeship. The home must be within about an hour of the depot. [[uk-entry, uk-start]]
# How selective it is, and where to study
Applicants need good sight, colour vision and hearing in the United States, the Netherlands and Indonesia. French guidance calls the selection strict, and British companies hold several assessments and interviews. [[fr-entry, us-eyes, nl-need, id-need, uk-entry]]
P Health. American rules ask for sharp sight, a wide field of vision, hearing within a limit and the ability to tell the colours of signals. In France a doctor checks drivers every year. [[us-eyes, fr-hours]]
P Body size. The Dutch college course takes students between 1.60 and 1.96 metres, because of the cab. Indonesia sets a minimum of 160 centimetres. [[nl-need, id-need]]
P India. The notice of 2026 of the East Coast Railway offered \num{1046} posts of assistant loco pilot to its staff. The test had 100 questions in 120 minutes, and an aptitude test on a computer followed. [[in-alp, in-test]]
P United Kingdom. Candidates pass several assessments, medical checks and interviews. Good school certificates in English and mathematics are usual. [[uk-entry]]
P Portugal. Drivers may start at 18. Those who drive across the border in the European network must be at least 20. [[pt-age]]
!places
# Pay by experience
!pay
P Spain. The agreement of the national railway has four grades. A driver passes from the first to the second after two years, to the third after four and to the last after seven. In 2023 the fixed pay was \eur{20407} in the first grade and \eur{38391} in the last. The driving supplement added \eur{1195} and \eur{8365}. [[es-step, es-pay]]
P Netherlands. A trainee starts at \eur{2726} a month for 36 hours. A driver with ten years receives \eur{3891}. Each step up needs a yearly refresher course. [[nl-scale, nl-grade]]
P United Kingdom. The guide gives \gbp{28000} for beginners and \gbp{69000} with experience. The median of full-time train and tram drivers was \gbp{76349} in 2025. [[uk-pay, uk-ashe]]
P United States. Half of the locomotive engineers earned more than \usd{81410} in 2025, and a quarter more than \usd{93260}. [[us-wage]]
P Portugal. Base pay started at \eur{1097} a month in 2024, paid 14 times. It reaches \eur{1217} after eight years. [[pt-scale]]
P India. An assistant loco pilot starts on the second level of the public pay table with \inr{19900} a month. The table shows this basic pay without allowances. [[in-alp, scipay:in-l2]]
P France and Brazil. The French branch pays at least \eur{26566} a year to a line driver and \eur{24839} to a driver of shunting and local trains. In Brazil the lowest level of operational staff at the state company of urban trains receives \brl{2554} a month. [[fr-scale, fr-class, br-scale]]
# Working conditions
* Shifts. Trains run early, late and at night, on Sundays and holidays. French drivers sometimes rest away from home. [[fr-hours, uk-hours]]
* Night limit. The Dutch agreement allows at most eight and a half hours of work in a night shift. [[nl-night]]
* Alone and awake. For hours the driver sits, watches and reacts. Mistakes weigh heavily: 78 per cent of American engineers call the possible result extremely serious. [[fr-line, us-onet]]
* Noise and weather. Three quarters of them work in distracting noise every day. Two thirds are outdoors in all weathers daily, for example during inspections in the yard. [[us-onet2, us-tasks2]]
* Responsibility. Eight out of ten say that they carry very high responsibility for the safety of others. Nearly all wear protective equipment every day. [[us-onet]]
* Regular tests. Rules, health and driving are checked again and again. American railroads must provide continuing education, and Indonesian certificates end after four years. [[us-cert, id-need, nl-grade]]
# Where it leads
!map
P Longer lines and other trains. Experience opens high-speed lines, freight and trips into other countries. In Portugal technical drivers of at least 20 years may drive in the European network. [[uk-next, pt-age]]
P Teaching. Instructors explain rules in class, show controls in a simulator and ride along with learners. In Spain they are chosen among the principal and chief drivers. [[uk-next, es-teach]]
P Supervising. A traction inspector checks the quality of driving and guides the drivers of a depot. In Britain a manager follows the performance of drivers and makes sure that trains and crews are in the right place. [[pt-career, uk-next]]
P Planning. Some drivers move to operations management and prepare changes of the rail network. [[uk-next]]
"""
RELATED=[('Tram and metro driver','tram-and-metro-driver','drives on the network of one city.'),
('Railway signaller','railway-signaller','sets points and signals.'),
('Railway traffic controller','railway-traffic-controller','regulates the trains of a whole region.'),
('Train conductor','train-conductor','looks after the passengers on board.'),
('Bus and coach driver','Book 2','drives passengers on the road.'),
('Rolling stock technician','Book 2','repairs locomotives and cars.'),
('Airline pilot','airline-pilot','flies passengers with the same kind of strict checks.')]
