exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/rail.py').read())
SLUG='railway-signaller'; PRE='railsig'; NO=25; STINT=3
NAME='railway signaller'; TITLE='Railway signaller'; CHART='a railway signaller'
CODES='ISCO-08 8312; O*NET-SOC 53-4022; SOC 2020 8234'
IMG=('railway-signaller-box','A railway signaller sets a route in a traditional signal box.',"""Inside a small traditional signal box beside a railway line on a cloudy morning. A railway signaller, a man of about forty-five of Caribbean appearance with short grey-black hair, in a plain dark jumper over a light shirt, stands at a row of tall polished metal levers and pulls one of them with both hands, a cloth around the handle. Large windows on three sides show two tracks, a level crossing with closed barriers and wet green fields. A plain desk with a telephone handset and a closed notebook stands behind him. Quiet concentration, soft natural light. Ordinary natural face, not any real person. No readable text, no numbers on the levers, no signs, no screens, no logo, no flag, no railway company livery.""")
GLANCE=[('The job','Sets signals and points so that trains pass one station or area safely. [[uk-nr, fr-tasks, pt-tasks]]'),
('Route in','School certificate, tests and a medical, then paid training of some months. [[uk-train, nl-train, uk-need]]'),
('Licence','Required: approval for safety work, given after an examination. [[es-lic, id-need, nl-train]]'),
('Pay',''),
('Hours','Fixed shifts day and night, weekends and holidays. [[uk-shift, fr-hours]]'),
('Status','Employee of the company that runs the tracks. [[uk-nr, nl-day, pt-tasks]]')]
NOTES="""Neighbour: railway traffic controller (runs trains over many stations from a control centre). Dutch treinverkeersleider placed here (safety of one area), the national control centre with the traffic controller. The French leaflet of 2019 describes a project of classes. American figures: brake, signal and switch operators (53-4022). careers.networkrail.co.uk refused (certificate). Rows used by the traffic controller: railsig:nl-scale, railsig:es-base, railsig:pt-extra, railsig:id-need."""
SOURCES={k:RS[k] for k in 'UK-NCS-SIGN UK-NR-SIG UK-NR-TR UK-NR-REC NL-PR-JOB NL-PR-CAO ES-ADIF-CC ES-ADIF-21 ES-FOM PT-IP-24 FR-ML-AIG FR-SNCF-18 FR-CGT-CIRC FR-CGT-TRAI FR-JUR-FER BR-CBTU-26 IN-ECOR-26 ID-PM5 SA-SRP US-ONET-534022 SA-NLO-26'.split()}
SOURCES['UK-ASHE-25']=('Office for National Statistics, Annual Survey of Hours and Earnings 2025, table 14 (shared table)','data/derived/uk_ashe2025r_t14.csv')
ROWS=[
('fr-tasks','France: sets the routes, works the signals and points, secures the trains, the passengers and the staff who work on the track, and keeps the trains on time','text','text','FR-ML-AIG'),
('fr-hours','France: works in a signal box, close to drivers and leaders of track works; hours follow the trains, in two or three shifts, nights, weekends and holidays','text','text','FR-ML-AIG'),
('fr-lead','France: the head of a signal box leads a team of signallers, handles incidents and gives maintenance teams the permit to work on the track','text','text','FR-ML-AIG'),
('fr-need','France: beginners accepted and trained on hiring; driving licence wanted for most posts','text','text','FR-ML-AIG'),
('fr-need2','France, 2018: upper secondary diploma up to two years of higher education, all subjects; vocational certificate with five years of work for some posts; training in a centre and in a traffic unit','5; 2','years','FR-SNCF-18'),
('fr-link','France, 2018: the signal box is in constant contact with other boxes and with the control centre; 14,000 people in rail traffic; 30,000 km of lines','14000; 30000','people; km','FR-SNCF-18'),
('fr-class','France, project of the employers for the branch in 2019: traffic operators in class 2 to class 4, traffic technicians in class 4 to class 5; pay of the national railway then 1,766 to 2,637 a month for operators, start and end of career','2; 4; 5; 1766; 2637','classes; EUR a month','FR-CGT-CIRC'),
('fr-train','France: all new staff are in class 1 until their first training is validated','1','class','FR-CGT-TRAI'),
('fr-scale','France, minimum pay of the railway branch, 2026, a year, at entry and after 3 and 9 years: class 1 22,641; class 2 23,133, 23,480, 24,190; class 3 24,839, 25,212, 25,974; class 4 26,566, 26,964, 27,779','22641; 23133; 23480; 24190; 24839; 25212; 25974; 26566; 26964; 27779','EUR a year','FR-JUR-FER'),
('nl-day','Netherlands: watches the trains of one area on six screens in day, evening or night shift; most days run by the timetable; then a faulty point, a stranded train, or a person or animal on the track','6','screens','NL-PR-JOB'),
('nl-day2','Netherlands: works by strict procedures with colleagues at the post, incident teams, drivers, contractors and emergency services; at night goods trains and maintenance; hands the area over at the end of the shift','text','text','NL-PR-JOB'),
('nl-train','Netherlands: paid full-time training of 8 to 9 months in groups of six, theory, simulation and practice, three examinations','8; 9; 6; 3','months; people; examinations','NL-PR-JOB'),
('nl-select','Netherlands: online game, online assessment, information evening with a talk, assessment day, medical; vocational diploma of level 3 or upper secondary diploma, and recent learning','3','level','NL-PR-JOB'),
('nl-pay','Netherlands, 2026: start at 3,577 to 3,789 a month for 36 hours, rising to 5,074; extra for irregular hours and a budget of 13.61 per cent on top','3577; 3789; 5074; 13.61','EUR a month; %','NL-PR-JOB'),
('nl-scale','Netherlands, scales a month for 36 hours from 1 March 2026: scale 5 3,535.86 to 4,638.09; scale 6 3,819.82 to 5,073.59; scale 7 4,120.96 to 5,671.17; scale 8 4,467.79 to 6,258.23','3535.86; 4638.09; 3819.82; 5073.59; 4120.96; 5671.17; 4467.79; 6258.23','EUR a month','NL-PR-CAO'),
('nl-func','Netherlands: train traffic controllers for safety are in scale 6 (level B) and scale 7 (level A), those for logistics also in 6 and 7','6; 7','scales','NL-PR-CAO'),
('es-lic','Spain: the state approval as traffic officer allows a person to direct trains and shunting in one station or a group of stations; an assistant sets points and barriers on the officer\'s orders','text','text','ES-FOM'),
('es-need','Spain: age 18; upper secondary diploma or vocational technician, or four years as assistant; certificate of physical and mental fitness; theory and practical tests','18; 4','years','ES-FOM'),
('es-base','Spain, infrastructure company, 2023, entry grade: base pay 1,346.01 a month, two extra payments of 2,070.71, production bonus of 600 to 690 a month, objectives pay of 2,556.57 a year','1346.01; 2070.71; 600; 690; 2556.57','EUR','ES-ADIF-CC'),
('es-step','Spain: from the entry grade (pay level 4) to second grade (level 5) after two years, to first grade (level 6) after five more','2; 5; 4; 6','years; levels','ES-ADIF-CC'),
('es-shift','Spain: turns of 12 hours are possible at small stations; night hours are paid 0.85 more; after an accident staff may stay up to 24 hours before relief','12; 0.85; 24','hours; EUR an hour','ES-ADIF-CC'),
('es-21','Spain, infrastructure company, 2021, base pay a month and half-yearly extra payment: level 4 1,268.77 and 1,951.88; level 5 1,322.86 and 2,032.73; level 6 1,380.18 and 2,120.96','1268.77; 1951.88; 1322.86; 2032.73; 1380.18; 2120.96','EUR','ES-ADIF-21'),
('pt-tasks','Portugal, duties: command and control trains and shunting in a station, work electromechanical, electric or electronic signal posts, set routes, watch the station by camera and inform the public','text','text','PT-IP-24'),
('pt-tasks2','Portugal, duties: enter the traffic data in the information systems, find faults of the station and correct or report them; with the right qualification also a control desk for local traffic','text','text','PT-IP-24'),
('pt-scale','Portugal, traffic operator, base pay a month in 14 payments: 930.00 at the start, 1.50 per cent more each year, up to 1,315.00','930.00; 1.50; 1315.00','EUR a month; %','PT-IP-24'),
('pt-next','Portugal: next posts are traffic controller of a central signal post, then traffic inspector; the inspector checks punctuality, supervises works and takes part in accident inquiries','text','text','PT-IP-24'),
('br-scale','Brazil, urban train company of the state, pay a month from May 2026: level 106 2,553.85; level 107 2,614.85; level 109 2,742.26; level 112 2,947.60','2553.85; 2614.85; 2742.26; 2947.60','BRL a month','BR-CBTU-26'),
('in-need','India, East Coast Railway, 2026: station master, pay level 6; degree of any subject; medical class A-2 with normal colour vision and distance sight without glasses; safety category; 12 posts for staff in service','6; 12','level; posts','IN-ECOR-26'),
('in-test','India: computer-based test, then a computer-based aptitude test for eight times as many candidates as posts','8','candidates a post','IN-ECOR-26'),
('id-task','Indonesia: the traffic officer of a station gives and asks for the all-clear between stations, sets the route, gives the order to leave, reports the departure and resets the signals','text','text','ID-PM5'),
('id-need','Indonesia: secondary school, 160 cm, no colour blindness, employee of the infrastructure company, training and state test; certificate for four years','160; 4','cm; years','ID-PM5'),
('id-steps','Indonesia: certificate for one station, then for several stations after five years, then for a central post after five more years','5; 5','years','ID-PM5'),
('sa-train','Saudi Arabia, railway academy: diploma in station operation and management; another diploma covers signals and communication, for their maintenance','text','text','SA-SRP'),
('us-tasks','United States, tasks: read signals along the route, set track switches, signal locomotive engineers by hand, lantern or radio, couple cars and test brakes, by orders of the yardmaster','text','text','US-ONET-534022'),
('us-onet','United States, survey of brake, signal and switch operators: a mistake extremely serious 58 %, very serious 32 %; strict deadlines every day 73 %','58; 32; 73','%','US-ONET-534022'),
('us-wage','United States, brake, signal and switch operators, May 2025: 10th percentile 45,660; 25th 57,820; median 68,840; 75th 76,590','45660; 57820; 68840; 76590','USD a year','US-ONET-534022'),
('uk-tasks','United Kingdom: check incident reports at the handover, follow trains on computer systems, work a signal box or an electronic centre, talk with drivers, call maintenance teams, log incidents','text','text','UK-NCS-SIGN'),
('uk-nr','United Kingdom: control the safe movement of trains, talk with drivers, controllers and maintenance teams, arrange safe access to the track, react to faults and emergencies, keep logs; posts in grades 2 to 9','2; 9','grades','UK-NR-SIG'),
('uk-box','United Kingdom: lower grades work in small places with few routes, sometimes alone, with levers or panels; others work in large signalling centres','text','text','UK-NR-SIG'),
('uk-shift','United Kingdom: fixed shifts all day and all year, with evenings, nights, weekends and holidays; no part-time, no work from home; home within 50 minutes for the post in Yorkshire','50','minutes','UK-NR-SIG'),
('uk-pay','United Kingdom, posts in December 2026: trainee 36,196 a year; grade 4 42,598; grade 6 49,866; pay may rise after the first course and again when fully competent','36196; 42598; 49866','GBP a year','UK-NR-SIG'),
('uk-guide','United Kingdom, guide: 35,000 a year for beginners, 55,000 with experience; 42 to 46 hours a week','35000; 55000; 42; 46','GBP a year; hours a week','UK-NCS-SIGN'),
('uk-need','United Kingdom: age 18, no railway experience and no set qualification; medical in person with a drugs and alcohol test; nothing that may cause sudden loss of consciousness or balance','18','years','UK-NR-SIG'),
('uk-train','United Kingdom: two weeks of introduction and 11 weeks of class with tests, often away from home from Monday to Friday; then practice on site under supervision, up to 18 months for higher grades','2; 11; 18','weeks; months','UK-NR-TR'),
('uk-select','United Kingdom: a short reasoning test, then aptitude tests and questionnaires online, then a day with an interview and simulated signalling tasks','1','day','UK-NR-REC'),
('uk-next','United Kingdom: signalling supervisor, control room manager or, with more training, signalling designer','text','text','UK-NCS-SIGN'),
('uk-ashe','United Kingdom, rail transport operatives, full-time, 2025: 10th percentile 32,687.00; 25th 42,426.80; median 54,738.60','32687.00; 42426.80; 54738.60; 54738','GBP a year','UK-ASHE-25'),
]
PAY=[('fr','0',22768,22768,'year','',2026,'A','base','fr-scale fr-train','Minimum pay of the railway branch: class 1 in training, raised to the legal minimum; later points by the classes of a project of 2019.',''),
('fr','2-3',23133,24839,'year','',2026,'E','base','fr-scale fr-class','','class 2 to class 3 of the branch assumed'),
('fr','5',25212,25212,'year','',2026,'E','base','fr-scale fr-class','','class 3 after three years assumed'),
('fr','10',25974,27779,'year','',2026,'E','base','fr-scale fr-class','','class 3 to class 4 after nine years assumed'),
('nl','0',3577,3789,'month','12',2026,'A','base','nl-pay nl-scale','Pay of the infrastructure company by its agreement; scale 6 after the training; allowances and choice budget not included.',''),
('nl','2-3',3910,4020,'month','12',2026,'E','base','nl-pay nl-scale','','middle of the starting pay with 3 per cent more a year'),
('nl','5',4270,4270,'month','12',2026,'E','base','nl-pay nl-scale','','middle of the starting pay with 3 per cent more a year'),
('nl','10',4950,4950,'month','12',2026,'E','base','nl-pay nl-scale','','middle of the starting pay with 3 per cent more a year'),
('es','0',30050,31130,'year','',2023,'A','total','es-base','Agreement of the infrastructure company, entry grade, with production bonus and objectives pay.',''),
('es','2-3',30910,31990,'year','',2023,'E','total','es-base es-21 es-step','','entry grade plus the step to pay level 5 of 2021, raised to 2023'),
('es','5',30910,31990,'year','',2023,'E','total','es-base es-21 es-step','','entry grade plus the step to pay level 5 of 2021, raised to 2023'),
('es','10',31830,32910,'year','',2023,'E','total','es-base es-21 es-step','','entry grade plus the step to pay level 6 of 2021, raised to 2023')]
add(PAY,'pt',['930.00',('958.11','972.48'),'1001.87','1079.30'],'A','pt-scale',period='month',per=14,year=2024,basis='base',note='Agreement of the infrastructure company, traffic operator, with the yearly rise of 1.5 per cent.')
PAY+=[('br','0','2553.85','2553.85','month','12',2026,'S','base','traicon:br-aso br-scale','Pay table of a state company of urban trains, first level of operational staff; later levels placed by us.',''),
('br','2-3','2614.85','2614.85','month','12',2026,'E','base','traicon:br-aso br-scale','','three levels in five years, six in ten years assumed'),
('br','5','2742.26','2742.26','month','12',2026,'E','base','traicon:br-aso br-scale','','three levels in five years, six in ten years assumed'),
('br','10','2947.60','2947.60','month','12',2026,'E','base','traicon:br-aso br-scale','','three levels in five years, six in ten years assumed')]
add(PAY,'in',[35400,(37600,38700),41100,47600],'S','in-need scipay:in-l6',period='month',per=12,basis='base',note='Station master, level 6 of the public pay table, one step a year; allowances left out.')
idsa(PAY,68840,'brake, signal and switch operators')
add(PAY,'us',[45660,57820,68840,76590],'O','us-wage',year=2025,note='Brake, signal and switch operators, the nearest national group.')
PAY+=[('uk','0',36196,36196,'year','',2026,'S','total','uk-pay','Pay of the public owner of the tracks: trainee, then posts of grade 2 to grade 6; last point from the national guide.',''),
('uk','2-3',36196,42598,'year','',2026,'S','total','uk-pay','',''),
('uk','5',49866,49866,'year','',2026,'E','total','uk-pay','','post of grade 6 assumed'),
('uk','10',55000,55000,'year','',2026,'G','total','uk-guide','','')]
EST={'fr':('@m','FR-JUR-FER'),'nl':('@m: 3,683 x 1.03 a year','NL-PR-JOB'),'es':('@m','ES-ADIF-CC'),'br':('@m','BR-CBTU-26'),
'us':('@m','US-ONET-534022'),'uk':('@m','UK-NR-SIG'),**idsa_est(68840,'US-ONET-534022')}
MEASURE="""Pay before tax, counted from the first day of training. France shows minimum amounts of the railway branch. The Netherlands, Portugal, Brazil and India show base pay; money for nights and Sundays comes on top. Spain includes bonuses. India shows the station master, who sets the routes there. The American figures cover brake, signal and switch operators, and we placed the percentiles on the years. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='railway signallers'; SHORT='signallers'
PEOPLE=('18/56/36, 54/86/72, 18/56/36, 28/66/47, 12/48/29',(101,12,99,12),'long quiet hours with sudden incidents; exact rules and exact words; night shifts, sometimes alone')
FLOW=([('a',0,0,'School\\\\ certificate'),('b',1,0,'Online tests,\\\\ assessment day'),('c',2,0,'Medical and\\\\ course in class'),('d',3,0,'Practice at one\\\\ signalling post')],[('a','b'),('b','c'),('c','d')],'uk-select, uk-train, nl-train, nl-select','From school to the first own shift at a signalling post.')
RW=('4.4cm','4.8cm')
ROUTE=[
('fr','\\loc{aiguilleur du rail}','training in a centre and on site','upper secondary diploma, or certificate and 5 years','fr-need, fr-need2'),
('nl','\\loc{treinverkeersleider}','8 to 9 months, 3 examinations','level 3 diploma or upper secondary diploma','nl-train, nl-select'),
('es','\\loc{factor de circulación}','course and state approval','18 years; upper secondary diploma; fitness','es-need, es-lic'),
('pt','\\loc{operador de circulação}','training by the company','no figure found','pt-tasks'),
('br','\\loc{operador de tráfego}','internal course','public competition of the company','traicon:br-aso, traidri:br-need'),
('in','station master','no figure found','degree; two tests; medical class A-2','in-need, in-test'),
('id','\\loc{pengatur perjalanan kereta api}','course and state test; 3 levels','secondary school; height; colour vision','id-need, id-steps'),
('sa','station operator','diploma of the railway academy','no figure found','sa-train'),
('us','signal or switch operator','training by the railroad','no figure found','us-tasks'),
('uk','railway signaller','13 weeks, then up to 18 months on site','18 years; tests; medical','uk-train, uk-need'),
]
PLACES=[
('fr','SNCF Réseau, training centres','\\num{14000} people in rail traffic (2018)','fr-link, fr-need2'),
('nl','ProRail, traffic posts','groups of six trainees','nl-train'),
('es','Adif; approved training centres','no figure found','es-need'),
('pt','Infraestruturas de Portugal','no figure found','pt-tasks'),
('br','state companies of urban trains','no figure found','traicon:br-aso'),
('in','East Coast Railway, notice of 2026','\\num{12} posts, 8 candidates a post in the second test','in-need, in-test'),
('id','accredited training bodies; the infrastructure company sends its staff','state test','id-need'),
('sa','Saudi Railway Academy, Buraidah','one diploma for station work','sa-train'),
('us','railroads','no figure found','us-tasks'),
('uk','Network Rail, all regions','two rounds of online tests, one assessment day','uk-select'),
]
MAP=(['Trainee\\\\ signaller','Signaller at a\\\\ small post','Signaller in a\\\\ large centre','Head of a post,\\\\ shift manager'],['Traffic\\\\ controller','Traffic\\\\ inspector','Trainer of\\\\ signallers','Signalling\\\\ designer'],'uk-box, uk-next, fr-lead, pt-next, id-steps','Common moves. Dashed: other work in rail traffic.')
MAPFROM=2
BODY=r"""
# The job
A railway signaller decides which train may enter a stretch of track. The signaller sets the points and signals for one station or one area. [[uk-nr, fr-tasks, id-task]]
* Routes. Points and signals are set from levers, panels or screens. A train gets a free way only when the track is clear. [[uk-box, uk-tasks, id-task]]
* Watching. The signaller follows every train of the area and compares it with the timetable. [[nl-day, uk-tasks]]
* Talking. Drivers, other posts, the control centre and track workers call all day, in fixed phrases. [[uk-nr, fr-link, uk-words]]
* Works. Teams may enter the track only with the permission of the post. [[uk-nr, fr-lead]]
* Faults. When a point or a signal fails, the signaller stops trains, calls the technicians and writes a report. [[uk-tasks, nl-day]]
P Three kinds of workplace. A small box has levers and few routes, and one person may work there alone. A panel shows the tracks as lights. In a large centre several signallers sit at screens, each with an area. [[uk-box, nl-day, pt-tasks]]
P From station to station. In Indonesia the officer of one station asks the next station for the all-clear before a train leaves. After the train has gone, the signals go back to stop. [[id-task]]
P More than signals. Portuguese traffic operators also watch the station by camera, inform the public and direct shunting. In India the work belongs to the station master. [[pt-tasks, in-need]]
P Records. Portuguese operators enter the traffic data in the information systems. They look for faults of the station equipment, correct the simple ones and report the others. British signallers keep logs, forms and incident reports. [[pt-tasks2, uk-nr]]
P The other people. Drivers obey the signals, and controllers in the regional centre decide which train goes first after a delay. Technicians repair signals and points. [[uk-nr, fr-link, uk-tasks]]
P Different from the traffic controller. A signaller answers for the safety of one area and works with points and signals. A traffic controller (\cref{ch:railway-traffic-controller}) follows trains over many stations, changes the timetable and gives orders to the posts. Indonesian and Dutch rules have separate posts for the two. [[id-task, id-ctrl, nl-func]]
P Different from the signalling technician. The technician of a railway builds and repairs the equipment. The signaller uses it and reports the fault. [[uk-tasks, sa-train]]
!people
# A working day
A night shift at a signalling post for a busy area, from the tasks in Dutch, British and French documents. [[nl-day, nl-day2, uk-nr, fr-tasks]]
T 21.45. Handover. The colleague of the late shift explains a slow section and a broken barrier. The signaller reads the log. [[uk-tasks, nl-day2]]
T 22.30. The last passenger trains run by the timetable. The signaller sets the routes and watches each train leave the area. [[nl-day]]
T 23.50. A track team calls. The signaller closes one track, checks the closure twice and gives the permission to start. [[uk-nr, fr-lead]]
T 1.20. A long goods train arrives early. It waits on a side track until the next post is ready. [[nl-day2, fr-link]]
T 2.40. A point does not lock. The signaller stops the traffic over it, calls the technicians and writes the times down. [[nl-day, uk-tasks]]
T 3.30. Quiet. Two trains in an hour, and the screens still need attention. [[uk-box, nl-day]]
T 4.45. The track team reports that all people and tools are off the track. The line opens again. [[uk-nr]]
T 6.00. The first commuter trains are on their way. The next shift arrives, and the signaller hands over the area. [[nl-day2]]
# Routes in
The company that owns the tracks trains its signallers. No railway experience is needed in the Netherlands, France and the United Kingdom. [[uk-need, fr-need, nl-train]]
!flow
!route
P United Kingdom. The course has two weeks of introduction with a knowledge exam. Eleven weeks of class follow, with practical scenarios and written tests, often away from home from Monday to Friday. Then the trainee works at the post under supervision. Higher grades need up to 18 months until the last assessment. [[uk-train]]
P Netherlands. Trainees go back to school full-time for eight to nine months in groups of six. They are paid from the first day. Three examinations cover theory, practice and safety talk. [[nl-train, nl-pay]]
P France. Beginners are accepted. Training takes place in a centre and at a traffic unit. A driving licence is wanted for most posts. Some posts also take holders of a vocational certificate with five years of work. [[fr-need, fr-need2]]
P Spain. The state approval has two levels. An assistant sets points and barriers on orders. The traffic officer directs trains in a station; four years as assistant can replace the upper secondary diploma. [[es-lic, es-need]]
P Indonesia. Staff begin with the certificate for one station. After five years they may take the one for several stations, and after five more the one for a central post. [[id-steps]]
P United States. Signal and switch operators work in yards and beside the track. They set switches by hand, guide locomotives with signals and couple cars. Yardmasters tell them which track to use. [[us-tasks]]
# How selective it is, and where to study
The British and Dutch companies choose by tests of reasoning and by simulated tasks. The British one asks for no set school qualification at all. [[uk-select, uk-need, nl-select]]
P Dutch steps. Applicants play an online game, take an online assessment, come to an information evening and spend a day in tests. A medical closes the selection. Recent learning is a firm condition. [[nl-select]]
P British steps. A reasoning test comes first. Aptitude tests and questionnaires follow. On the last day candidates have an interview and act out tasks of a signaller. [[uk-select]]
P India. The notice of 2026 of the East Coast Railway had 12 posts of station master for its staff. Eight candidates a post were called to the second test. Colour vision must be normal and distance sight good without glasses. [[in-need, in-test]]
P Health. British signallers have a medical in person, with a drugs and alcohol test. Conditions that may cause fainting or loss of balance rule a person out. [[uk-need]]
!places
# Pay by experience
!pay
P United Kingdom. The owner of the tracks paid trainees \gbp{36196} a year in December 2026. Posts of grade 4 were offered at \gbp{42598} and posts of grade 6 at \gbp{49866}. The national guide gives \gbp{55000} with experience. Half of all rail transport operatives, a wider group, earned more than \gbp{54738} in 2025. [[uk-pay, uk-guide, uk-ashe]]
P Netherlands. The start is between \eur{3577} and \eur{3789} a month for 36 hours. The scale ends at \eur{5074}. Money for irregular hours and a budget of 13.61 per cent come on top. [[nl-pay]]
P Spain. In 2023 the entry grade had a base pay of \eur{1346} a month and two extra payments. A production bonus of \eur{600} to \eur{690} a month was added. The second grade follows after two years. [[es-base, es-step]]
P Portugal. Base pay starts at \eur{930} a month, paid 14 times, and rises by 1.5 per cent a year. It ends at \eur{1315}. [[pt-scale]]
P United States. Half of the brake, signal and switch operators earned more than \usd{68840} in 2025. One in ten earned less than \usd{45660}. [[us-wage]]
P India. Station masters are in level 6 of the public pay table. It starts at \inr{35400} a month and reaches \inr{47600} after ten steps. [[in-need, scipay:in-l6]]
P France. A union leaflet of 2019 gave \eur{1766} a month at the start and \eur{2637} at the end of the career for traffic operators of the national railway. [[fr-class]]
# Working conditions
* Shifts. Posts are open day and night, all year. British signallers cannot work part-time or from home. [[uk-shift]]
* Long turns. In Spain small stations may use turns of 12 hours. After an accident staff can stay up to 24 hours before someone relieves them. [[es-shift]]
* Attention. Most Dutch shifts run by the timetable. A failed point, a stranded train or a person on the track then asks for fast and exact action by strict procedures. [[nl-day, nl-day2]]
* Weight of mistakes. Nine out of ten American signal and switch operators call the result of a mistake very or extremely serious. Three quarters have strict deadlines every day. [[us-onet]]
* Relief. The post cannot stay empty. The signaller waits for the next shift, explains the state of the area and hands over the log. [[nl-day2, uk-tasks, es-shift]]
* Place. Some signallers work alone in a small box with levers. Others sit in a large centre, with six screens each and colleagues beside them. [[uk-box, nl-day]]
* Week. The British guide gives 42 to 46 hours a week. [[uk-guide]]
* Near home. The Yorkshire post of 2026 asked for a home within 50 minutes, because of rest times. Training may mean weeks away from home. [[uk-shift, uk-train]]
# Where it leads
!map
P Busier posts. Higher grades bring more routes, more trains and more pay. Each new post needs training on site before the signaller works alone. [[uk-box, uk-pay, uk-train]]
P Head of a post. In France the head of a signal box leads the signallers, handles incidents and gives the permits for track teams. In Britain the titles are signalling supervisor and control room manager. [[fr-lead, uk-next]]
P Traffic control. Portuguese operators can become traffic controllers and later inspectors. An inspector checks punctuality, supervises works and takes part in accident inquiries. [[pt-next]]
P Teaching and design. With more study some signallers design new signalling. Trainers let beginners practise failed signals and emergencies on simulated scenes. [[uk-next, nl-train, uk-words]]
"""
ROWS+=[('uk-words','United Kingdom: signallers learn standard railway terms and speak briefly, clearly and exactly with drivers, controllers and maintenance teams; they practise signal and points failures and emergencies in simulated scenarios','text','text','UK-NR-TR'),
('id-ctrl','Indonesia: the traffic controller follows the trains of several stations, moves crossings and overtakings to other stations and gives orders to the officers of the stations','text','text','ID-PM5')]
RELATED=[('Railway traffic controller','railway-traffic-controller','regulates the trains of a whole region.'),
('Train driver','train-driver','follows the signals in the cab.'),
('Air traffic controller','air-traffic-controller','keeps aircraft apart by radio and radar.'),
('Railway track worker','Book 1','repairs the track under the protection of the post.'),
('Railway signalling engineer','Book 6','designs the signals and their logic.')]
