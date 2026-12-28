exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/rail.py').read())
SLUG='railway-traffic-controller'; PRE='railcon'; NO=29; STINT=3
NAME='railway traffic controller'; TITLE='Railway traffic controller'; CHART='a railway traffic controller'
CODES='ISCO-08 4323; SOC 2020 8234; O*NET-SOC 43-5032'
IMG=('railway-traffic-controller-room','A railway traffic controller in a control centre at night.',"""A large quiet railway control room at night with dimmed warm light. In the foreground a railway traffic controller, a woman of about forty-five of South Asian appearance with black hair tied back, in a plain dark green cardigan, stands at a curved desk, holds a telephone handset to her ear and points with a pencil at a long paper graph of crossing diagonal lines spread on the desk. Behind her two colleagues, an older man and a young man, sit at other desks. The far wall shows only soft blurred coloured lines without any letters or numbers. A mug, a reading lamp and a plain folder on the desk. Calm, concentrated mood. Ordinary natural faces, not any real person. No readable text, no numbers, no logo, no brand, no flag, no railway company livery.""")
GLANCE=[('The job','Keeps the trains of a whole region or line moving from a control centre. [[pt-tasks, us-tasks, id-tasks]]'),
('Route in','Experience in signalling, stations or train driving, then a course; some direct entry. [[id-need, br-need, us-need]]'),
('Licence','Required in several countries: a state certificate or an examination of the railway. [[id-need, us-train, railsig:es-lic]]'),
('Pay',''),
('Hours','Shifts at all hours, nights, weekends and holidays. [[us-hours, nl-work]]'),
('Status','Employee of the company that runs the tracks. [[pt-tasks, nl-scale, us-tasks]]')]
NOTES="""Neighbour: railway signaller (sets routes and signals of one station or area). In the Netherlands the regional and national control centre is placed here (verkeersleider CMBO, treinverkeersleider logistiek), the treinverkeersleider veiligheid with the signaller. In Portugal the operador de comando ferroviário in the operational control centres. In India the section controller: the notices of the recruitment boards and of Eastern Railway did not answer (curl and WebFetch), so the pay level is assumed.
US: the notices of Union Pacific and Norfolk Southern are filled or empty; figures shown by a search engine were not used. bls.gov refuses curl; no national figure exists for train dispatchers alone. UK: the notice for a train running controller shows no salary. ES: bands of 2021 for supervisors, the newest table found with this post."""
SOURCES={k:RS[k] for k in 'FR-JUR-FER FR-CGT-CIRC FR-SNCF-18 FR-SNCF-RES NL-PR-CAO NL-PR-LOG ES-ADIF-21 ES-ADIF-23 PT-IP-24 PT-VP-26 BR-CBTU-26 BR-TRT3 BR-TRENS ID-PM5 SA-NLO-26 US-ARRC-26 US-ONET-534031 UK-NR-TRC'.split()}
SOURCES['UK-ASHE-25']=('Office for National Statistics, Annual Survey of Hours and Earnings 2025, table 14 (shared table)','data/derived/uk_ashe2025r_t14.csv')
ROWS=[
('fr-tasks','France, 2018: responsible for the safety operations at the departure and running of trains; regulates the traffic, treats incidents, is in touch with train companies and with maintenance staff on the tracks, may lead a team of signallers','text','text','FR-SNCF-RES'),
('fr-need','France, 2018: diploma of two or three years after school in a technical, scientific or general field; experience as a team leader welcome; training of 15 months in the company, in a centre and in a traffic unit','2; 3; 15','years; months','FR-SNCF-RES'),
('fr-hours','France, 2018: work in two or three shifts, also at weekends and on holidays; constant contact with the centre that regulates the traffic','2; 3','shifts','FR-SNCF-RES'),
('fr-class','France, project of the employers for the branch in 2019: traffic technicians, who also supervise other signal boxes, in class 4 to class 5','4; 5','classes','FR-CGT-CIRC'),
('fr-scale','France, minimum pay of the railway branch, 2026, a year, at entry and after 3, 6 and 9 years: class 4 26,566, 26,964, 27,369, 27,779; class 5 28,954, 29,388, 29,829, 30,277','26566; 26964; 27369; 27779; 28954; 29388; 29829; 30277','EUR a year','FR-JUR-FER'),
('nl-work','Netherlands: 5,500 trains a day on 7,000 km of track; about 22,000 reports and 4,654 serious incidents a year; work day and night; regional and national controllers make a new timetable at once when something fails','5500; 7000; 22000; 4654','trains; km; reports a year','NL-PR-LOG'),
('nl-field','Netherlands: planners prepare the timetable of next year, controllers carry it out and step in; the emergency desk takes the reports; defective trains, people or animals on the track','text','text','NL-PR-LOG'),
('nl-scale','Netherlands, scales a month for 36 hours from 1 March 2026: controller of the central control room in scale 7, 4,120.96 to 5,671.17; duty officer of a control post in scale 8, 4,467.79 to 6,258.23','7; 4120.96; 5671.17; 8; 4467.79; 6258.23; 36','EUR a month','NL-PR-CAO'),
('nl-log','Netherlands: controllers for the timetable are in scale 6 (level B) or scale 7 (level A); duty officers for logistics in scale 9','6; 7; 9','scales','NL-PR-CAO'),
('es-post','Spain: the infrastructure company has traffic supervisors for the control post, for high-speed lines, for regulation, for lines and for stations; the trial period of a supervisor is four months; trainers in traffic safety need five years of experience','4; 5','months; years','ES-ADIF-23'),
('es-band','Spain, 2021, pay bands of middle managers a year, fixed part and variable part: level 3 32,370.60 to 40,136.52 and 1,149.36 to 2,682.00; level 2 33,430.56 to 40,388.88 and 1,915.68 to 3,448.32; level 1 33,430.56 to 40,979.64 and 2,682.00 to 5,823.72','32370.60; 40136.52; 1149.36; 2682.00; 33430.56; 40388.88; 1915.68; 3448.32; 40979.64; 5823.72','EUR a year','ES-ADIF-21'),
('es-extra','Spain, 2021: middle managers in traffic get 229.50 a month on top; computed with the lowest fixed and variable part 36,274 a year at level 3, 38,100 at level 2 and 38,867 at level 1; highest at level 1 49,557','229.50; 36274; 38100; 38867; 49557','EUR a month; EUR a year','ES-ADIF-21'),
('pt-tasks','Portugal, duties of the railway command operator: runs the traffic from a control desk by the data of the systems, regulates the trains on the line sections of the desk, enters all traffic data so that they appear on the train graph','text','text','PT-IP-24'),
('pt-tasks2','Portugal, duties: speed limits and conditions of the line, announcements for the public by sound and screen, plan of the platforms, causes of delays with the person responsible, records of incidents, inquiries after accidents, teaching','text','text','PT-IP-24'),
('pt-super','Portugal, the supervisor: coordinates the control centre, plans extra trains and work on the track, closes tracks and switches off the power line, restores the normal service after an incident, reports on punctuality','text','text','PT-IP-24'),
('pt-pay','Portugal, base pay a month in 14 payments, rules for 2025: operator from 1,180.00, that is 1,075.00 plus 105.00, with 2.15 per cent more a year on the first amount; computed 1,226.72 after two years, 1,250.84 after three, 1,300.65 after five, 1,434.89 after ten','1180.00; 1075.00; 105.00; 2.15; 1226.72; 1250.84; 1300.65; 1434.89','EUR a month; %','PT-IP-24'),
('pt-pay2','Portugal: supervisor 1,425.00 to 2,300.00, with 105.00 more from 2025; 4.41 for every working day','1425.00; 2300.00; 105.00; 4.41','EUR','PT-IP-24'),
('pt-age','Portugal: at 61 the staff of the control centres may ask for other work, and the company must find it within 12 months','61; 12','years; months','PT-IP-24'),
('pt-metro','Portugal, Porto metro, the controller: opens and closes the lines, watches early and late vehicles and alarms, corrects the distances, sends help, calls fire service and police, may drive a vehicle; 1,643.02 a month at level 1','1643.02; 1','EUR a month; level','PT-VP-26'),
('br-tasks','Brazil, Porto Alegre: runs the central systems for power, traffic, stations and communication, plans the use of the trains, allows access to the tracks, balances traffic and maintenance','text','text','BR-TRENS'),
('br-need','Brazil, Porto Alegre: secondary school, 36 months in train driving in the company, internal course','36','months','BR-TRENS'),
('br-class','Brazil, urban train company of the state: traffic control staff belong to the operational assistants, whose career has levels 106 to 123, then 124 to 135, then 136 to 143','106; 123; 124; 135; 136; 143','levels','BR-TRT3'),
('br-pay','Brazil, same company, pay a month from May 2026: level 124 3,970.81; level 125 4,073.07; level 126 4,178.28; level 129 4,512.66; a supervisor of the control centre gets 831.47 more','3970.81; 4073.07; 4178.28; 4512.66; 831.47','BRL a month','BR-CBTU-26'),
('id-tasks','Indonesia: the controller follows the trains of several stations, moves crossings and overtakings to another station, gives the order to the station officers and talks with the train crews','text','text','ID-PM5'),
('id-need','Indonesia: five years as traffic officer of a station and the course for controllers','5','years','ID-PM5'),
('id-auto','Indonesia, automatic lines: direct entry with secondary school, 160 cm, no colour blindness, course and test; must know automatic operation, protection and supervision and plan the traffic in emergencies','160','cm','ID-PM5'),
('us-tasks','United States, Alaska: plans where trains meet and pass, gives binding orders and track permits to trains and maintenance staff, calculates running times, directs crews and track machines','text','text','US-ARRC-26'),
('us-tasks2','United States, Alaska: assigns crews by their remaining working time, writes train logs and delay reports, handles emergencies','text','text','US-ARRC-26'),
('us-need','United States, Alaska: four years of work that show independence and problem solving, computer skills, test of sight and hearing; school diploma asked in the form; knowledge of the operating rules; sound decisions, deadlines, stress, clear writing and speech','4','years','US-ARRC-26'),
('us-train','United States, Alaska: training on the job beside experienced dispatchers, then a written and an oral examination before a panel on skill, knowledge and rules; experienced dispatchers may skip parts','2','examinations','US-ARRC-26'),
('us-hours','United States, Alaska: office open day and night, all holidays; mostly sitting, often alone, long periods of attention with intense stress; 15 hours of rest between shifts of less than 9 hours; places by seniority, changing with the season; staff in reserve without fixed days off','15; 9','hours','US-ARRC-26'),
('us-pay','United States, Alaska: train dispatcher student 41.98 an hour; computed for 2,080 hours 87,318 a year','41.98; 2080; 87318','USD an hour; hours; USD a year','US-ARRC-26'),
('us-wage','United States, railroad conductors and yardmasters, May 2025: median 78,000; 90th percentile 109,770','78000; 109770','USD a year','US-ONET-534031'),
('uk-tasks','United Kingdom, train running controller: manages the trains against the plan of the day in normal and disrupted service, with targets for punctuality; plans for recovery of the service; influences others and works under pressure','text','text','UK-NR-TRC'),
('uk-need','United Kingdom: experience in a control room or in operations, knowledge of the lines and of the train companies, special control software; no salary shown','text','text','UK-NR-TRC'),
('uk-pay','United Kingdom, rail transport operatives, full-time, 2025: 25th percentile 42,426.80; 40th 49,594.50; median 54,738.60; 60th 61,851.40','42426.80; 49594.50; 54738.60; 61851.40; 42427; 49595; 54739; 61851','GBP a year','UK-ASHE-25'),
]
PAY=[('fr','0',26566,26566,'year','',2026,'A','base','fr-scale fr-class','Minimum pay of the railway branch, traffic technician, class 4 to class 5 by a project of 2019.',''),
('fr','2-3',26964,26964,'year','',2026,'A','base','fr-scale fr-class','',''),
('fr','5',26964,29388,'year','',2026,'A','base','fr-scale fr-class','',''),
('fr','10',27779,30277,'year','',2026,'A','base','fr-scale fr-class','',''),
('nl','0',4121,4121,'month','12',2026,'A','base','nl-scale','Agreement of the infrastructure company, scale 7; allowances and choice budget left out.',''),
('nl','2-3',4372,4503,'month','12',2026,'E','base','nl-scale','','start of scale 7 with 3 per cent more a year'),
('nl','5',4777,4777,'month','12',2026,'E','base','nl-scale','','start of scale 7 with 3 per cent more a year'),
('nl','10',5538,5538,'month','12',2026,'E','base','nl-scale','','start of scale 7 with 3 per cent more a year'),
('es','0',36274,36274,'year','',2021,'A','total','es-band es-extra es-post','Agreement of the infrastructure company, pay bands of traffic supervisors with their lowest amounts, 2021.',''),
('es','2-3',36274,38100,'year','',2021,'E','total','es-band es-extra','','level 3 to level 2 of the bands assumed'),
('es','5',38100,38100,'year','',2021,'E','total','es-band es-extra','','lowest amount of level 2 assumed'),
('es','10',38867,49557,'year','',2021,'E','total','es-band es-extra','','level 1 of the bands assumed')]
add(PAY,'pt',['1180.00',('1226.72','1250.84'),'1300.65','1434.89'],'A','pt-pay',period='month',per=14,year=2025,basis='base',note='Agreement of the infrastructure company, railway command operator, with the yearly rise.')
MB='second part of the career, from level 124, one level every two years assumed'
PAY+=[('br','0','3970.81','3970.81','month','12',2026,'E','base','br-class br-pay','Pay table of a state company of urban trains; the levels are placed by us, because controllers have worked in the company before.',MB),
('br','2-3','4073.07','4073.07','month','12',2026,'E','base','br-class br-pay','',MB),
('br','5','4178.28','4178.28','month','12',2026,'E','base','br-class br-pay','',MB),
('br','10','4512.66','4512.66','month','12',2026,'E','base','br-class br-pay','',MB)]
add(PAY,'in',[35400,(37600,38700),41100,47600],'E','scipay:in-l6',period='month',per=12,basis='base',note='Section controller; the notices of the railways could not be opened.',method='level 6 of the public pay table assumed, as for a station master, one step a year; allowances left out')
idsa(PAY,78000,'railroad conductors and yardmasters')
PAY+=[('us','0',87318,87318,'year','',2026,'S','base','us-pay','Public railway of Alaska: dispatcher in training; no pay after the examination was published.',''),
('us','2-3',87318,87318,'year','',2026,'E','base','us-pay','','pay of the training post kept'),
('us','5',98544,98544,'year','',2026,'E','base','us-pay us-wage','','middle between the training post and the highest tenth of yardmasters and conductors'),
('us','10',109770,109770,'year','',2025,'E','total','us-wage','','highest tenth of yardmasters and conductors')]
add(PAY,'uk',[42427,49595,54739,61851],'O','uk-pay',year=2025,note='Rail transport operatives, the group of signallers and controllers.')
EST={'nl':('@m','NL-PR-CAO'),'es':('@m','ES-ADIF-21'),'br':('@m','BR-CBTU-26'),'in':('@m','ID-PM5'),'us':('@m','US-ARRC-26'),'uk':('@m','UK-ASHE-25'),**idsa_est(78000,'US-ONET-534031')}
MEASURE="""Pay before tax, counted from the first post in a control centre. Several years in signalling, stations or train driving usually come before it. France shows minimum amounts. The Netherlands, Portugal, Brazil and India show base pay, and money for nights and Sundays comes on top. Spain adds the lowest bonus and dates from 2021. The American row starts with one public railway. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='railway traffic controllers'; SHORT='controllers'
PEOPLE=('18/54/35, 56/88/74, 24/64/44, 24/62/42, 11/46/27',(106,12,102,12),'an overview of many trains at once; quick decisions with others waiting; clear orders by telephone and radio; shift work')
FLOW=([('a',0,0,'Signaller, driver or\\\\ station officer'),('b',1,0,'Selection inside\\\\ the railway'),('c',2,0,'Course and work\\\\ beside a controller'),('d',3,0,'Examination,\\\\ own desk')],[('a','b'),('b','c'),('c','d')],'id-need, br-need, us-train','From the line to the control centre.')
RW=('4.6cm','4.8cm')
ROUTE=[
('fr','\\loc{responsable circulation}','15 months, paid','two or three years of study after school','fr-need'),
('nl','\\loc{verkeersleider}','no figure found','no figure found','nl-field, nl-log'),
('es','\\loc{supervisor de circulación}','trial period of 4 months','state approval as traffic officer','es-post, railsig:es-lic'),
('pt','\\loc{operador de comando ferroviário}','no figure found','staff competition or transfer','pt-way'),
('br','\\loc{controle operacional}','internal course','secondary school; 36 months in train driving','br-need'),
('in','section controller','no figure found','computer-based tests of the railways','railsig:in-test'),
('id','\\loc{pengendali perjalanan kereta api}','course after 5 years','certificate as traffic officer','id-need'),
('sa','traffic controller','diploma in station operation','no figure found','railsig:sa-train'),
('us','train dispatcher','training on the job','4 years of work; sight and hearing','us-need, us-train'),
('uk','train running controller','no figure found','experience in operations or control','uk-need'),
]
PLACES=[
('fr','SNCF Réseau, training centres','diploma of two or three years after school','fr-need'),
('nl','ProRail, regional posts and national centre','permanent contract after the course','nl-perm'),
('es','Adif, control posts','posts for staff with experience','es-post'),
('pt','Infraestruturas de Portugal, control centres','competition inside the company','pt-way'),
('br','Trensurb, Porto Alegre','posts for train drivers of the company','br-need'),
('in','zones of Indian Railways','tests on a computer','railsig:in-test'),
('id','accredited training bodies','five years of experience','id-need'),
('sa','Saudi Railway Academy, Buraidah','diploma in station operation','railsig:sa-train'),
('us','Alaska Railroad and other railways','written and oral examination','us-train'),
('uk','Network Rail, regional control rooms','posts for people with experience','uk-need'),
]
ROWS+=[('pt-way','Portugal: staff come to the control centres by a competition for the post or by a move inside the company','text','text','PT-IP-24'),
('nl-perm','Netherlands: who finishes a course of the infrastructure company receives a permanent contract at once; choice budget of 13.61 per cent of pay','13.61','%','NL-PR-LOG')]
MAP=(['Signaller, station\\\\ officer, driver','Traffic\\\\ controller','Supervisor of the\\\\ control centre','Duty officer,\\\\ traffic manager'],['Timetable\\\\ planner','Trainer in\\\\ traffic safety','Incident\\\\ manager','Metro or tram\\\\ controller'],'id-need, pt-super, nl-log, nl-field, es-post, pt-metro','Common moves. Dashed: other work with trains and timetables.')
MAPFROM=1
BODY=r"""
# The job
A railway traffic controller looks after the trains of a whole line or region. The work is done in a control centre, far from most of the trains. [[pt-tasks, id-tasks, us-tasks]]
* Following. Screens and a graph of the day show where each train is and how late it runs. [[pt-tasks, id-tasks]]
* Deciding. On a line with one track the controller decides where two trains meet and which one waits. [[us-tasks, id-tasks]]
* Ordering. Station officers, drivers and track workers receive clear orders. [[id-tasks, us-tasks]]
* Informing. Loudspeakers and screens in the stations show changes. [[pt-tasks2]]
* Recording. Every delay is entered with its cause and the person or company responsible. [[pt-tasks2, us-tasks2]]
* Protecting. Workers get a time and a section of track that no train may enter. [[us-tasks, pt-super]]
P A normal hour. The plan of the day says when each train passes. The controller compares it with the real times and calculates how long a train still needs. A small delay can be corrected at the next crossing. [[us-tasks, uk-tasks, id-tasks]]
P When something fails. A defective train or an animal on the track can stop a whole line. The controller holds other trains, moves crossings to another station and makes a new timetable with colleagues. Help from maintenance teams and emergency services is called. [[nl-field, nl-work, id-tasks, fr-tasks]]
P Learning from incidents. The Portuguese operator records accidents and incidents, names their causes and may propose a solution. Operators also take part in technical inquiries and teach new staff. [[pt-tasks2]]
P The people on the trains. Crews may work only for a certain time. In Alaska the controller, who is called a train dispatcher there, checks the remaining time of each crew and sends another crew when needed. [[us-tasks2]]
P Power and trains. In the control centre of Porto Alegre the same staff run electricity, traffic, stations and communication. They decide how many trains go out and how many stay in the workshop. [[br-tasks]]
P Different from the signaller. A signaller (\cref{ch:railway-signaller}) sets points and signals and protects one station or area. The controller sees many stations at once and decides the order of the trains. In Indonesia the controller gives the order, and the traffic officer of the station carries it out. [[railsig:uk-nr, id-tasks]]
P Where both jobs meet. On some lines points and signals are worked from the control desk itself. The Portuguese operator therefore regulates the trains and also works the line. The Dutch agreement separates controllers for safety from controllers for the timetable. [[pt-tasks, railsig:nl-func]]
!people
# A working day
A late shift in a regional control centre, from Portuguese, Dutch, British and American documents. [[pt-tasks, nl-work, uk-tasks, us-tasks]]
T 13.45. The controller takes over the desk. A colleague explains two speed limits and a track that is closed for work until four o'clock. [[pt-tasks2, us-tasks]]
T 14.30. A goods train runs twelve minutes late. The controller lets a passenger train overtake it at the next station. [[us-tasks, id-tasks]]
T 15.50. The track workers report that they are finished. The section is opened again. [[us-tasks, pt-super]]
T 16.40. A door fault stops a full commuter train. Three trains behind it have to wait. [[nl-field, uk-tasks]]
T 16.50. Telephone call with the train company. The passengers change to the next train, and the screens in the stations show the new platform. [[pt-tasks2, uk-tasks]]
T 18.10. The trains are close to the plan again. The controller writes down the cause of each delay. [[pt-tasks2]]
T 20.30. One driver will soon reach the end of the permitted hours. The controller arranges a relief at a station on the way. [[us-tasks2]]
T 21.45. Handover to the night shift, which has several goods trains and a maintenance team on its list. [[railsig:nl-day, railsig:nl-day2]]
# Routes in
Most routes start inside the railway. People come from signalling, stations or train driving. Direct entry exists for people with work experience or a diploma after school. [[id-need, br-need, us-need, fr-need]]
!flow
!route
P Indonesia. A controller needs five years as traffic officer of a station and a further course. For automatic lines people may enter with a secondary school diploma, a course and a test. They learn how automatic driving, protection and supervision work. [[id-need, id-auto]]
P Brazil. In Porto Alegre applicants have driven trains of the company for 36 months. An internal course comes next. [[br-need]]
P United States. The railway in Alaska asks for four years of work with responsibility and for good sight and hearing. Learners sit beside experienced dispatchers. A written and an oral examination end the training. [[us-need, us-train]]
P France. A leaflet of the national infrastructure company from 2018 asks for two or three years of study after school. The training lasts 15 months in a centre and in a traffic unit. [[fr-need]]
P Portugal and Spain. Staff of the Portuguese infrastructure company reach the control centre by a competition or a transfer. In Spain the state approval as traffic officer allows a person to direct trains. The infrastructure company there has supervisors for control posts, high-speed lines, lines and stations. [[pt-way, railsig:es-lic, es-post]]
# How selective it is, and where to study
Railways look for sound decisions under pressure and for clear speech. Most of the posts found go to people with experience in operations. [[us-need, uk-tasks, uk-need, br-need, id-need]]
P Proof of experience. The British notice wants people who know a control room, the lines and the train companies. They also use special software that follows trains and records delays. [[uk-need]]
P Leading a team. The French leaflet welcomes experience in leading a team, because the person in charge may lead several signallers. Contact with train companies and with maintenance staff on the tracks is part of the work. [[fr-need, fr-tasks]]
P Trial and safety. A supervisor in Spain has a trial period of four months. Trainers in traffic safety need at least five years of experience. [[es-post]]
P Examination. Learners in Alaska answer questions on the operating rules in writing and before a panel. The panel judges skill, knowledge and the use of the rules. Sight and hearing are tested before the contract, and experienced dispatchers may skip parts of the training. [[us-train, us-need]]
P Abilities. The notice from Alaska asks for sound decisions, clear writing and clear speech. Applicants must keep deadlines and work under stress. The British notice adds teamwork and the ability to influence others. [[us-need, uk-tasks]]
P Health. Indonesia sets a height of 160 centimetres for automatic lines and excludes colour blindness. [[id-auto]]
P After the course. The Dutch company gives a permanent contract to everyone who finishes its training. [[nl-perm]]
!places
# Pay by experience
!pay
P Portugal. The operator starts at \eur{1180} a month in 14 payments, and the base rises by 2.15 per cent a year. Supervisors receive more, with a scale from \eur{1425} to \eur{2300} before the rise of 2025. [[pt-pay, pt-pay2]]
P Netherlands. A controller of the central control room is in scale 7, from \eur{4121} to \eur{5671} a month. A duty officer of a control post is one scale higher. [[nl-scale]]
P Spain. The bands of 2021 start with \eur{32371} of fixed pay a year. A variable part and \eur{229.50} a month for traffic staff are added. [[es-band, es-extra]]
P United States. The railway in Alaska pays \usd{41.98} an hour already during the training. This is \usd{87318} for a full year without overtime. [[us-pay]]
P France. The class of a traffic technician has a minimum of \eur{26566} a year at entry. Class 5 starts at \eur{28954}. [[fr-class, fr-scale]]
P Brazil. Traffic control staff of the state company belong to the same career as drivers and train agents, with levels from 106 to 143. A supervisor of the control centre gets \brl{831} a month on top. [[br-class, br-pay]]
P City networks. A controller of the Porto metro starts at \eur{1643} a month, above the drivers of the same company. [[pt-metro, tramdri:pt-pay]]
# Working conditions
* All hours. The office in Alaska is staffed day and night and on every holiday. [[us-hours]]
* Quiet and stress. The work is mostly done sitting and often alone. Attention is needed for long periods, and an emergency brings intense stress. [[us-hours]]
* Rest. After a shift of less than nine hours 15 hours of rest follow in Alaska. Places go by seniority and change with the season, and some staff have no fixed days off. [[us-hours]]
* Size of the network. In the Netherlands \num{5500} trains a day run on \num{7000} kilometres of track, and the centres are staffed day and night. [[nl-work]]
* Volume. The Dutch centres deal with about \num{22000} reports a year, and \num{4654} of the cases are serious. [[nl-work]]
* Weekends in France. The staff work in two or three shifts, also on Saturdays, Sundays and holidays, in constant contact with other posts. [[fr-hours]]
* Later years. Staff of the Portuguese control centres may ask for other work at the age of 61. The company then has 12 months to find it. [[pt-age]]
# Where it leads
!map
P Supervisor. The supervisor coordinates the control centre, plans extra trains and closes tracks for work. The supervisor also has the power line switched off and brings the service back to normal after an incident. Reports on punctuality are part of the job. [[pt-super]]
P Duty officer. In the Netherlands duty officers lead a post or take charge of logistics. Their scales are 8 and 9. [[nl-scale, nl-log]]
P Planning and training. Timetable planners prepare the trains of the next year. Trainers teach the safety rules of rail traffic. [[nl-field, es-post]]
P City networks. Metro and tram companies have control rooms of their own. In Porto the controller watches the distances between vehicles, calls help and may drive a vehicle. [[pt-metro]]
"""
RELATED=[('Railway signaller','railway-signaller','sets signals and points of one area.'),
('Train driver','train-driver','drives the trains.'),
('Tram and metro driver','tram-and-metro-driver','drives on the city network.'),
('Air traffic controller','air-traffic-controller','guides aircraft by radio.')]
