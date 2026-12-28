exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
SLUG='flight-instructor'; PRE='fligins'; NO=15
NAME='flight instructor'; TITLE='Flight instructor'; CHART='a flight instructor'
CODES='ISCO-08 3153; O*NET-SOC 53-2012; SOC 2020 3511; CBO 2153-15'
IMG=('flight-instructor-briefing','A flight instructor explains a manoeuvre with a model aircraft before a lesson.',"""A small airfield in the morning, a white single-engine training aircraft parked on grass and tarmac behind. In the foreground a flight instructor, a woman of about thirty-five of Latin American appearance in a light jacket, holds a small plain model aeroplane and shows a bank angle to a student pilot, a young man of about twenty of South Asian appearance with a headset round his neck. Both have ordinary natural faces, not any real person. They stand beside the wing, relaxed and attentive, soft sunlight, a windsock far behind. No readable text, no registration on the aircraft, no logo, no brand, no flag, no insignia.""")
GLANCE=[('The job','Teaches students to fly, in the air, in the simulator and in briefings on the ground. [[uk-what, in-duty]]'),
('Route in','Professional pilot licence, then an instructor course of about four months. [[pt-course, uk-become]]'),
('Licence','Required: a pilot licence and an instructor certificate for the class of aircraft. [[us-cert, nl-req]]'),
('Pay',''),
('Hours','Depends on daylight and weather; weekends are common. American instructors teach at most eight hours in 24. [[uk-good, us-limit, us-wmu2]]'),
('Status','Employee of a flight academy or college, or self-employed at a small school. [[uk-good, nl-req]]')]
NOTES="""Pay counts from the first post as instructor with the certificate. Hourly American pay is multiplied by 2,080 hours, the full-time year named on the page of the college. Shared rows: `minw`, `teach:sa-prof-wage`, `teach:us-cps-prof`, `finapay:id-grad`, `scipay:sa-g8`.
A French vacancy of Airbus Flight Academy with a pay range appears in a search result; the page itself is gone (404 on two addresses), so the range is not used. The scale of the French state's pilots (decree 2011-502) stands on legifrance (barred).
Not read or not used: aerocontact.com (closed by robots.txt); findajob.dwp.gov.uk (error page); uk.careers.skyborne.com (410, vacancies gone); studentjob.es (410); wayman.edu (403); wizbii.com (404); meteojob.com (no pay); jooble, payscale, salary.com, erieri.com (aggregators); salario.com.br (barred); lawinsider.com (barred); nationaleberoepengids.nl (terms)."""
SOURCES={
'UK-CAA-STEM':('UK Civil Aviation Authority, Flight training, careers page','https://stem.caa.co.uk/general-aviation/flight-training/'),
'UK-SKYBORNE-26':('AFM, Skyborne Airline Academy seeks flight instructors at UK base, 2026','https://afm.aero/skyborne-airline-academy-seeks-flight-instructors-at-uk-base-with-additional-rating-sponsorship-in-2026'),
'UK-LEA-26':('AFM, Leading Edge Aviation, single-engine IFR flight instructors for Oxford and Spain, 2026','https://afm.aero/leading-edge-aviation-is-seeking-to-recruit-single-engine-ifr-flight-instructors-in-2026-for-oxford-and-spain-campuses'),
'ES-LEA-ME':('Leading Edge Aviation, Multi Engine Flight Instructor, Alhama de Murcia, vacancy','https://leadingedgeaviation.pinpointhq.com/jobs/390368'),
'NL-KLMFA-CAO':('De Unie, collective agreement of KLM Flight Academy 2023--2025','https://www.unie.nl/wp-content/uploads/20240705-KLMFA-CAO-2023-2025-tm-31mei-DEF-.pdf'),
'NL-KLMFA-VAC':('KLM Flight Academy, vacancy for flight instructors at Eelde, 17 November 2025','https://klmflightacademy.nl/vacature-vlieginstructeurs-eelde-80-100/'),
'PT-SEVENAIR':('Sevenair Academy, Flight Instructor Course FI(A), Ponte de Sor','https://www.sevenair.com/flight-instructor-course'),
'BR-ACT-FLORIPA':('Sindicato Nacional dos Aeronautas, agreement for the instructors of Voe Floripa 2025--2027','https://aeronautas.org.br/wp-content/uploads/2025/12/ACT-2025.2027-Voe-Floripa_revjur.pdf'),
'IN-IGRUA-AFI':('Indira Gandhi Rashtriya Uran Akademi, Assistant Flying Instructor, advertisement 21/2026','https://igrua.gov.in/sites/default/files/AFI.pdf'),
'IN-IGRUA-UT':('Indira Gandhi Rashtriya Uran Akademi, Under Trainee Assistant Flight Instructor, 2026','https://igrua.gov.in/sites/default/files/UTAFI_0.pdf'),
'US-NMC-PAY':('Northwestern Michigan College, Aviation flight instructor pay schedule, from 3 August 2025','https://nmc.edu/departments/human-resources/salaries-benefits/aviation-adjunct-scale.html'),
'US-WMU-CFI':('Western Michigan University, Why CFI at WMU','https://wmich.edu/aviation/jobs/whycfi'),
'US-CFR-61183':('Cornell Law School, Legal Information Institute, 14 CFR 61.183, flight instructor certificate','https://www.law.cornell.edu/cfr/text/14/61.183'),
'US-CFR-61195':('Cornell Law School, Legal Information Institute, 14 CFR 61.195, flight instructor limitations','https://www.law.cornell.edu/cfr/text/14/61.195'),
'ID-CURUG-ST':('Politeknik Penerbangan Indonesia Curug, statistics 2021--2025','https://ppicurug.ac.id/wp-content/uploads/2026/03/2021-2025-STATISTIK-PPI-CURUG.pdf'),
'FP-ID-JT':('Shared row finapay:id-grad, estimate for a graduate in Indonesia','sources/ledger/study-9b-pay.md'),
'SA-NLO-26':('National Labor Observatory, Saudi Arabia, wages of Saudi employees, first quarter of 2026 (key of the row teach:sa-prof-wage)','https://nlo.gov.sa/'),
}
ROWS=[
('uk-what','United Kingdom: teaches people how to control an aircraft and navigate, alone or in a crew; guides students through a programme for the licence or rating; flying and theory, then examinations and a skills test with an examiner','text','text','UK-CAA-STEM'),
('uk-become','United Kingdom, way in: pilot licence, flying experience, approved instructor course with classroom and practice (how people learn, teaching techniques, demonstration of exercises, assessment, feedback), theory examinations and practical assessment','text','text','UK-CAA-STEM'),
('uk-good','United Kingdom: flexible work, many instructors self-employed with free choice of hours; some teach on days off from commercial flying; lessons for the private licence depend on the weather','text','text','UK-CAA-STEM'),
('uk-place','United Kingdom: schools from a small farm strip to a large international airport, from one instructor to many','text','text','UK-CAA-STEM'),
('uk-next','United Kingdom, next posts: deputy or head of training, ground examiner, manager of a flight school, instructor of instructors, examiner; further ratings for multi-engine, instrument and tailwheel aircraft','text','text','UK-CAA-STEM'),
('uk-pay','United Kingdom, Skyborne, sponsored flight instructor: starting pay 55,000 a year; 30 days of leave including public holidays, week of 4.5 days','55000; 30; 4.5','GBP a year; days','UK-SKYBORNE-26'),
('uk-sky','United Kingdom, Skyborne: unrestricted instructor certificate, commercial licence, instrument rating, 200 hours by instruments; duties: teaching in aircraft and simulator, briefings and debriefings, training manual, safety','200','hours','UK-SKYBORNE-26'),
('uk-sky2','United Kingdom, Skyborne: the academy sponsors additional ratings under a bond, with flight hours on multi-engine aircraft in Florida','text','text','UK-SKYBORNE-26'),
('uk-lea','United Kingdom and Spain, Leading Edge Aviation: instrument instruction on single-engine aircraft at Oxford and Alhama de Murcia; later change to multi-engine instruction; class 1 medical certificate','text','text','UK-LEA-26'),
('es-pay','Spain, Leading Edge Aviation, multi-engine flight instructor at Alhama de Murcia, permanent post','38000--55000','EUR a year','ES-LEA-ME'),
('nl-pay','Netherlands, KLM Flight Academy, monthly pay from 1 July 2024, scales J and K: step 0 3,686 (J); step 2 3,964 (J), step 3 4,618 (K); step 5 4,385 (J), 4,955 (K); step 10 5,086 (J), 5,797 (K); step 14 6,470 (K)','3686; 3964; 4618; 4385; 4955; 5086; 5797; 6470','EUR a month','NL-KLMFA-CAO'),
('nl-vac','Netherlands, KLM Flight Academy, vacancy of November 2025: 3,686 to 6,470 a month by age and experience, the ends of scales J and K; at least 24 days of leave; contract of one year, then permanent','3686; 6470; 24; 1','EUR a month; days; year','NL-KLMFA-VAC'),
('nl-extra','Netherlands, KLM Flight Academy: holiday allowance 8 %, year-end payment 8.33 % of twelve monthly salaries','8; 8.33','%','NL-KLMFA-CAO'),
('nl-payy','Netherlands, computed, monthly pay x 12 x 1.1633: 51,455; 55,336 and 64,466; 61,213 and 69,170; 70,999 and 80,924','51455; 55336; 64466; 61213; 69170; 70999; 80924','EUR a year','NL-KLMFA-CAO'),
('nl-team','Netherlands, KLM Flight Academy: about 20 flight instructors and a pool on call; about 80 students a year, two years of training; single-engine and multi-engine aircraft and simulator','20; 80; 2','instructors; students; years','NL-KLMFA-VAC'),
('nl-req','Netherlands, KLM Flight Academy, wanted: commercial or airline licence, instructor certificate, night rating, Dutch and English; instrument and multi-engine ratings an advantage','text','text','NL-KLMFA-VAC'),
('nl-klm','Netherlands, KLM Flight Academy: instructors chosen for it can move to KLM as pilots after about 4.5 years; others stay with a permanent contract','4.5','years','NL-KLMFA-CAO'),
('nl-late','Netherlands, KLM Flight Academy: half a free day after seven lessons that end after 23.30','7; 0.5','lessons; days','NL-KLMFA-CAO'),
('pt-course','Portugal, Sevenair, instructor course: about 4 months full-time, weekends included; entry with commercial licence, or private licence with commercial theory and 200 hours of flight, 150 of them in command; test flight before the course','4; 200; 150','months; hours','PT-SEVENAIR'),
('pt-first','Portugal, Sevenair: for many pilots teaching is the first paid post; it builds the hours that airlines ask for','text','text','PT-SEVENAIR'),
('br-pay','Brazil, instructors of Voe Floripa 2025--2027: fixed monthly pay of at least 1,577.04 for 176 hours with up to 45 hours of flight or simulator; danger allowance of 30 %','1577.04; 176; 45; 30','BRL a month; hours; %','BR-ACT-FLORIPA'),
('br-paym','Brazil, computed: 1,577.04 x 1.30 = 2,050.15 a month','2050.15','BRL a month','BR-ACT-FLORIPA'),
('br-var','Brazil, Voe Floripa, for each hour: 35.34 above 45 hours of flight; 45.43 more on multi-engine aircraft; 22.09 more by instruments; 31.52 for theory in the classroom; night 50 % more','35.34; 45.43; 22.09; 31.52; 50','BRL; %','BR-ACT-FLORIPA'),
('nl-lol','Netherlands, KLM Flight Academy: insurance for the loss of the licence, 150,000 euros for each instructor','150000','EUR','NL-KLMFA-CAO'),
('uk-lol','United Kingdom, Skyborne: 100,000 pounds on loss of licence, life assurance of three yearly salaries','100000; 3','GBP; years of pay','UK-SKYBORNE-26'),
('us-wmu3','United States, Western Michigan University, for instructors: paid training at the start, free practice in aircraft and simulator, paid medical examination, reduced price for further ratings, about 200 new students a year','200','students','US-WMU-CFI'),
('br-solo','Brazil, Voe Floripa, paid teaching: practical lessons on board with briefing and debriefing, simulator hours, other flights asked by the school, supervision of students in solo flights','text','text','BR-ACT-FLORIPA'),
('br-days','Brazil, Voe Floripa: at least eight free days a month, once a month a whole weekend','8','days','BR-ACT-FLORIPA'),
('in-pay','India, state flying academy, assistant flying instructor: 125,000 a month and 500 for each flight hour; contract of two years; three posts; at most 45 years of age; accommodation on the campus if available','125000; 500; 2; 3; 45','INR; years; posts','IN-IGRUA-AFI'),
('in-duty','India, state flying academy, duties: flight training by the syllabus, briefing before and debriefing after each flight, assessment, safety and procedures, training records and progress reports, guidance, coordination with operations, engineering, air traffic services and ground school','text','text','IN-IGRUA-AFI'),
('in-lic','India, state flying academy: commercial licence, instrument rating, assistant flight instructor rating, radio licences, class 1 medical certificate','text','text','IN-IGRUA-AFI'),
('in-ut','India, state flying academy, trainee assistant instructor: three posts, at most 35 years of age, commercial licence and recent flying on the Diamond DA40, good record in training','3; 35','posts; years','IN-IGRUA-UT'),
('us-scale','United States, college in Michigan, hourly pay from August 2025: beginner 24.75; instrument instructor 26.75 to 29.75 over six semesters, 28.50 in the fourth; lead instructor 30.50 to 33.25, 32.00 in the fourth; senior instructor 34.75, from 2,500 hours','24.75; 26.75; 28.50; 29.75; 30.50; 32.00; 33.25; 34.75; 2500','USD an hour; hours','US-NMC-PAY'),
('us-scaley','United States, computed, x 2,080 hours: 24.75 = 51,480; 28.50 = 59,280; 29.75 = 61,880; 32.00 = 66,560; 34.75 = 72,280','51480; 59280; 61880; 66560; 72280','USD a year','US-NMC-PAY'),
('us-wmu','United States, Western Michigan University: 26 an hour at the start, 31 after 350 hours of teaching with the instrument rating, 37 as multi-engine instructor or check instructor, 39 as advanced check instructor','26; 31; 350; 37; 39','USD an hour; hours','US-WMU-CFI'),
('us-wmu2','United States, Western Michigan University: up to 8 students for each instructor; flying Monday to Saturday all year; 50 to 60 paid flight hours a month on average; more than 700 students of flight science','8; 50--60; 700','students; hours','US-WMU-CFI'),
('us-cert','United States, instructor certificate: 18 years of age, commercial or airline licence with instrument rating, two knowledge tests (teaching and aeronautics), practical test, training in spins, at least 15 hours in command of the class of aircraft','18; 15','years; hours','US-CFR-61183'),
('us-limit','United States: at most 8 hours of flight teaching in any 24 hours','8','hours','US-CFR-61195'),
('id-staff','Indonesia, state aviation polytechnic at Curug: 64 permanent lecturers and instructors in 2025, 23 of them women; 24 new diploma students for pilot in 2025','64; 23; 24','persons','ID-CURUG-ST'),
]
NLP=[51455,(55336,64466),(61213,69170),(70999,80924)]
sF=lambda w:55000*w/28.50
PAY=[]
add(PAY,'fr',sc(NLP,12.51/14.99),'E','nl-payy minw:fr-smic minw:nl-hour',note='No French scale could be read.',method='scale of the Dutch airline academy times the ratio of the two hourly minimum wages')
add(PAY,'nl',NLP,'A','nl-pay nl-extra nl-payy',year=2024,note='Academy of one airline, scales J and K.')
PAY+=[('es','0',38000,38000,'year','',2026,'G','base','es-pay','Vacancy of one academy: the ends of its range at the start and at five years.',''),
('es','2-3',46500,46500,'year','',2026,'E','base','es-pay','','middle of the published range'),
('es','5',55000,55000,'year','',2026,'G','base','es-pay','',''),
('es','10',59727,59727,'year','',2026,'E','base','es-pay us-scale','','upper end of the range times the step from lead to senior instructor on an American scale')]
add(PAY,'pt',sc([38000,46500,55000,59727],PTES),'E','es-pay minw:pt-rmmg minw:es-smi',basis='base',note='No published pay could be read.',method='pay of the Spanish academy times the ratio of the two minimum wages')
add(PAY,'br',['2050.15']*4,'A','br-pay br-paym',period='month',per=13,year=2025,basis='base',note='Lowest pay in one school, without the extra flight hours; it does not rise with experience.')
PAY+=[('in','0','125000','125000','month','12',2026,'S','base','in-pay','State academy, assistant instructor, without the pay for flight hours.',''),
('in','2-3','125000','125000','month','12',2026,'S','base','in-pay','',''),
('in','5','162000','162000','month','12',2026,'E','base','in-pay us-scale','','times 32.00/24.75, the steps of an American scale'),
('in','10','176000','176000','month','12',2026,'E','base','in-pay us-scale','','times 34.75/24.75, the steps of an American scale')]
add(PAY,'id',id_vals(66560),'E','finapay:id-grad us-scaley teach:us-cps-prof',period='month',per=13,basis='base',note='No published pay could be read.',method='pay of a graduate in a bank times the American ratio of flight instructors to professionals')
add(PAY,'sa',sa_vals(66560),'E','teach:sa-prof-wage teach:us-cps-prof us-scaley scipay:sa-g8',period='month',per=12,note='No published pay could be read.',method='average pay of Saudi professionals times the American ratio of flight instructors to professionals')
PAY+=[('us','0',51480,51480,'year','',2025,'S','base','us-scale us-scaley','College in Michigan, full-time year of 2,080 paid hours.',''),
('us','2-3',59280,61880,'year','',2025,'S','base','us-scale us-scaley','',''),
('us','5',66560,66560,'year','',2025,'S','base','us-scale us-scaley','',''),
('us','10',72280,72280,'year','',2025,'S','base','us-scale us-scaley','',''),
('uk','0',47763,47763,'year','',2026,'E','base','uk-pay us-scale','Vacancy of one academy for an experienced instructor.','vacancy times 24.75/28.50, the steps of an American scale'),
('uk','2-3',55000,55000,'year','',2026,'G','base','uk-pay','',''),
('uk','5',61754,61754,'year','',2026,'E','base','uk-pay us-scale','','vacancy times 32.00/28.50'),
('uk','10',67061,67061,'year','',2026,'E','base','uk-pay us-scale','','vacancy times 34.75/28.50')]
EST={'fr':('@m: x 12.51/14.99','NL-KLMFA-CAO'),'es':('@m: 55,000 x 34.75/32.00 = 59,727','ES-LEA-ME'),
'pt':('@m: x 12,880/17,094','ES-LEA-ME'),'in':('@m','IN-IGRUA-AFI'),
'id':('@m: finapay:id-grad x 66,560/(1,567 x 52)','FP-ID-JT'),
'sa':('@m: 10,600 x 66,560/(1,567 x 52) at five years, the other points by the steps of grade 8 of the civil service','SA-NLO-26'),
'uk':('@m','UK-SKYBORNE-26')}
MEASURE="""Pay before tax, counted from the first post with the instructor certificate. The Netherlands, Spain, India, the United States and the United Kingdom show one school each; Brazil gives the lowest pay of one agreement. American pay is counted for a full-time year, although many instructors are paid for fewer hours. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='flight instructors'; SHORT='instructors'
PEOPLE=('36/77/57, 44/80/64, 40/80/61, 42/79/61, 14/50/31',(108,12,109,12),'a pilot licence with its theory examinations; teaching, feedback and patience as daily work; correction of errors in flight')
FLOW=([('a',0,0,'Private, then\\\\ commercial licence'),('b',1,0,'Instructor course,\\\\ about four months'),('c',2,0,'Practical test,\\\\ certificate'),('d',3,0,'Instructor at\\\\ a flight school')],[('a','b'),('b','c'),('c','d')],'pt-course, us-cert, uk-become','The usual way in, from pilot to instructor.')
RW=('4.3cm','4.6cm')
ROUTE=[
('fr','\\loc{instructeur de vol}','none found','\\num{200} flight hours or commercial licence','pt-course'),
('nl','\\loc{vlieginstructeur}','none found','commercial licence, night rating','nl-req'),
('es','\\loc{instructor de vuelo}','none found','instrument instruction, class 1 medical certificate','uk-lea'),
('pt','\\loc{instrutor de voo}','about 4 months','commercial licence or \\num{200} flight hours','pt-course'),
('br','\\loc{instrutor de voo}','none found','commercial licence','br-pay, airlpil:br-lic'),
('in','assistant flying instructor','traineeship at the academy','commercial licence, at most 35 years','in-ut, in-lic'),
('id','\\loc{instruktur penerbang}','none found','commercial licence','id-staff'),
('sa','flight instructor','none found','none found on an official page','sa-est-0'),
('us','certified flight instructor','no fixed length; three tests','18 years, commercial licence','us-cert'),
('uk','flight instructor, FI(A)','approved course','pilot licence and flying experience','uk-become'),
]
PLACES=[
('fr','national school ENAC and private academies','no figure found','airlpil:fr-epl'),
('nl','KLM Flight Academy, Eelde','about 20 instructors for 80 students a year','nl-team'),
('es','Leading Edge Aviation, Alhama de Murcia','no figure found','es-pay, uk-lea'),
('pt','Sevenair Academy, Ponte de Sor','test flight before the course','pt-course'),
('br','flying schools and flying clubs','no figure found','br-pay'),
('in','state flying academy, Amethi','3 instructors and 3 trainees wanted (2026)','in-pay, in-ut'),
('id','aviation polytechnic, Curug','64 permanent lecturers (2025)','id-staff'),
('sa','flight schools','no figure found','sa-est-0'),
('us','Western Michigan University; Northwestern Michigan College','up to 8 students for each instructor','us-wmu2, us-scale'),
('uk','Skyborne, Gloucestershire; Leading Edge, Oxford','200 hours by instruments','uk-sky, uk-lea'),
]
MAP=(['Instructor','Instrument and\\\\ multi-engine','Lead or senior\\\\ instructor','Head of\\\\ training'],['Airline pilot','Cargo pilot','Examiner','Driving\\\\ instructor'],'us-scale, uk-next, nl-klm','Common moves. Dashed: neighbouring jobs.')
BODY=r"""
# The job
Flight instructors teach people to fly aeroplanes, from the first lesson to a professional licence. They sit beside the student in the aircraft or in the simulator, and they explain and correct on the ground. [[uk-what, in-duty]]
* Briefing. Before the flight the instructor explains the exercise, the weather and the safety rules. [[in-duty, uk-sky]]
* In the air. The instructor demonstrates the exercise, lets the student repeat it and corrects errors. [[uk-become]]
* Debriefing. After landing both discuss what went well and what must be repeated. [[in-duty]]
* Records. Every lesson is written in the training file and the logbook, with a report on progress. [[in-duty]]
* Coordination. Aircraft, simulators and lessons are arranged with operations, technicians, air traffic services and theory teachers. [[in-duty]]
P Programme. The lessons follow the syllabus for a private licence, a commercial licence or an instrument rating. At the end come the theory examinations and a flight with an examiner. The instructor decides when the student is ready for the next step. [[uk-what, in-duty]]
P Progress. Student pilots learn at different speeds. The instructor follows each one, gives advice for weak points and writes progress reports. University instructors in Michigan have up to eight students at the same time. [[in-duty, us-wmu2]]
P First solo. Supervising students who fly alone is part of the work. The Brazilian agreement counts it, with briefings and simulator lessons, as paid teaching time. [[br-solo]]
P Kinds of schools. Some schools have one instructor at a grass strip, and others train airline pilots at an international airport. KLM's academy at Eelde has about 20 instructors for some 80 new students a year. The course there lasts two years. [[uk-place, nl-team]]
P Different from the airline pilot. The airline pilot (\cref{ch:airline-pilot}) flies passengers on routes. The instructor flies short lessons and lets somebody else hold the controls. [[uk-what, airlpil:us-task]]
P Different from the driving instructor. The driving instructor (Book 3) teaches one licence on public roads. The flight instructor needs a professional pilot licence, an instructor rating, radio licences and a class 1 medical certificate. [[in-lic]]
!people
# A working day
A summer day at a flight academy with four lessons, from the duties listed by Indian and British schools. [[in-duty, uk-sky]]
T 7.30. The instructor reads the weather and checks which aircraft are free. The first lesson, a navigation flight, needs clear sight for two hours. [[in-duty, uk-good]]
T 8.00. Briefing with a student in the third month. The student explains the route, the fuel and the airspace, and the instructor asks what happens if a cloud bank lies on the way. [[in-duty]]
T 8.40. Flight. The instructor stays silent as long as the student corrects small errors alone. At the second airfield the approach is too high, and they fly round again. [[uk-become]]
T 11.00. Debriefing and training report. The approach is marked for repetition. [[in-duty]]
T 13.00. Simulator lesson for an older student: flying by instruments, with one failed instrument after ten minutes. [[uk-sky]]
T 15.10. Three landings with a beginner. The instructor leaves the aircraft, and the student flies one round alone under supervision by radio. [[br-solo]]
T 16.45. The wind rises, and the last lesson is cancelled. The instructor uses the hour for theory and signs the logbooks. [[uk-good, in-duty]]
# Routes in
Every flight instructor is a pilot first. The instructor course then teaches how people learn, how to demonstrate an exercise and how to assess a student. [[uk-become]]
!flow
!route
P Europe. The Portuguese academy Sevenair teaches the course in about four months full time. Candidates have a commercial licence, or a private one with commercial theory and \num{200} hours of flight, 150 of them in command. They fly with a senior instructor before the course begins. [[pt-course]]
P United States. The certificate requires 18 years of age and a commercial or airline licence with instrument rating. Two theory tests cover teaching and aeronautics. A practical test and training in spins complete it. [[us-cert]]
P India. The state academy takes trainees up to 35 years of age with a commercial licence and recent practice on its own type of aircraft. Assistant instructors must already hold the instructor rating. [[in-ut, in-lic]]
P First paid post. For many new pilots teaching is the first paid work in aviation. It gives them the flight hours that airlines ask for. [[pt-first]]
P Further ratings. The first certificate covers simple single-engine aircraft. Teaching by instruments, at night or on several engines needs further ratings, and some academies pay for them. [[uk-next, nl-req, uk-sky2]]
# How selective it is, and where to study
Schools test candidates twice, first for the instructor course and again for the post. The number of posts follows the number of students, about 80 a year at KLM's academy and 200 at the university in Michigan. [[pt-course, nl-team, us-wmu3]]
P Academies. KLM Flight Academy wants a commercial licence, an instructor certificate, a night rating, and Dutch and English. Instrument and multi-engine ratings are an advantage. Skyborne in Britain asks for \num{200} hours by instruments. [[nl-req, uk-sky]]
P Way to an airline. KLM examines some candidates for its academy as future airline pilots too. When teaching and training go well, they are declared fit for the airline after about four and a half years. They move when it has a vacancy. [[nl-klm]]
P Numbers. The Indian state academy advertised three posts for instructors and three for trainees in 2026. The Indonesian polytechnic at Curug had 64 permanent lecturers, 23 of them women. [[in-pay, in-ut, id-staff]]
!places
# Pay by experience
!pay
P Netherlands. KLM Flight Academy offers \eur{3686} to \eur{6470} a month by age and experience. A holiday allowance of 8 per cent and a year-end payment of 8.33 per cent come on top. [[nl-vac, nl-extra]]
P United States. A college in Michigan pays \usd{24.75} an hour to beginners and \usd{34.75} to senior instructors with \num{2500} hours. Western Michigan University starts at \usd{26} and pays \usd{37} for lessons on two engines. [[us-scale, us-wmu]]
P United Kingdom. Skyborne offered \gbp{55000} in 2026 to instructors with an unrestricted certificate. Many other instructors are self-employed. [[uk-pay, uk-sky, uk-good]]
P Spain. The academy at Alhama de Murcia gives a range of \eur{38000} to \eur{55000} for lessons on two engines. [[es-pay]]
P India. The state academy pays \inr{125000} a month and \inr{500} for each flight hour, in contracts of two years. [[in-pay]]
P Brazil. A school in Florianópolis guarantees \brl{1577.04} a month and 30 per cent for danger. Above 45 flight hours each hour brings \brl{35.34} more, and \brl{45.43} is added on aircraft with several engines. [[br-pay, br-var]]
# Working conditions
* Weather. Lessons for beginners need good sight and little wind, so some are postponed. The school at Eelde also teaches by instruments and in the simulator, which depend less on the sky. [[uk-good, nl-team]]
* Limits. American instructors may teach at most eight hours in the air within 24 hours. [[us-limit]]
* Paid hours. University instructors in Michigan fly 50 to 60 paid hours a month, from Monday to Saturday, with up to eight students each. [[us-wmu2]]
* Evenings. KLM's academy gives half a free day after seven lessons that end after 23.30. [[nl-late]]
* Free time. The Brazilian agreement guarantees eight free days a month and one whole weekend. Skyborne plans a week of four and a half days and 30 days of leave. [[br-days, uk-pay]]
* Licence and health. A pilot who fails the medical examination cannot teach in the air. KLM's academy insures each instructor for \eur{150000} against the loss of the licence, and Skyborne pays \gbp{100000}. [[nl-lol, uk-lol, in-lic]]
* Benefits. The university in Michigan pays the training at the start and the medical examination. It lets its instructors practise free of charge in aircraft and simulators. [[us-wmu3]]
* Safety. Indian and British schools ask instructors to uphold safety in every part of the training. They follow the training manual and all procedures of the academy. [[in-duty, uk-sky]]
# Where it leads
!map
P Inside the school. Instructors become lead or senior instructors, deputies or heads of training. Others manage a flight school, train new instructors or become examiners. [[us-scale, uk-next]]
P More ratings. With the rating for several engines an instructor teaches advanced students and earns more. [[us-wmu, uk-lea]]
P To the airlines. Instructors collect the hours for an airline licence while they teach. American freight airlines and the Dutch KLM both take pilots who began this way. [[pt-first, nl-klm, cargpil:us-route]]
P Part time. Some airline pilots teach on their free days, and instructors choose their own hours at many small schools. [[uk-good]]
"""
RELATED=[('Airline pilot','airline-pilot','flies passengers on scheduled routes.'),
('Cargo pilot','cargo-pilot','flies freight, often after some years as instructor.'),
('Helicopter pilot','helicopter-pilot','flies and sometimes teaches on helicopters.'),
('Driving instructor','Book 3','teaches learners on public roads.'),
('Air traffic controller','air-traffic-controller','guides training flights near the airport.')]
