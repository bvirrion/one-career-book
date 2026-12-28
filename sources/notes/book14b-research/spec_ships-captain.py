exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/sea.py').read())
SLUG='ships-captain'; PRE='shipcap'; NO=26; STINT=3
NAME="ship's captain"; TITLE="Ship's captain"; CHART="a ship's captain"
CODES='ISCO-08 3152; O*NET-SOC 53-5021; SOC 2020 3512; PCS 389C; CBO 2151'
IMG=('ships-captain-bridge-wing','A captain watches the distance to the quay from the bridge wing.',"""The open bridge wing of a large white passenger ferry high above the water, early on a clear cool morning. The ship's captain, a woman of about fifty-five of southern European appearance with short grey hair, in a plain navy-blue waterproof jacket without badges, leans slightly over the solid rail and looks down along the side of the ship toward a concrete quay some metres away, one hand on a small control lever of a plain metal console. Behind the captain, through an open door, part of a bridge with large windows can be seen. Far below, two people in orange high-visibility jackets and white helmets with fastened chin straps wait on the quay beside mooring posts. Calm grey-green water, soft side light. Ordinary natural face, not any real person. No readable text, no screens, no ship name, no logo, no flag, no shipping company livery, no rank stripes.""")
GLANCE=[('The job','Commands a ship and answers for its crew, passengers and cargo. [[in-master, sa-command, uk-command]]'),
('Route in','Years at sea as deck officer, a further certificate, then a post given by the company. [[in-coc, sa-command, us-need]]'),
('Licence','Required: a certificate as master, by size of ship. [[in-coc, es-need, uk-jobneed]]'),
('Pay',''),
('Hours','On call day and night on board; equal time off on some ferries. [[uk-job, sa-ports, us-week]]'),
('Status','Employee of a shipping company, a ferry line or a public body. [[uk-job, us-pay, sa-command]]')]
NOTES="""Pay is counted from the first command. Agreements by tonnage: the size classes were placed on the years by us; France, Netherlands. India: guide of the authority a month, x 12 as in deck-officer; the row "Senior Master" (800,000 to 1,000,000) only in the text. Brazil, Indonesia: ITF minimum of the master. Saudi Arabia: American upper quarter of captains, mates and pilots over professionals.
Not read: transpetro.com.br (error 502, also the agreement of the skippers' union found by search), wetten.overheid.nl (closed by robots.txt), law.alaska.gov summary (connection reset; the full agreement was read), doa.alaska.gov rate table of July 2025 (404).
Searches without result: agreements of Brazilian shipping companies with the officers' union, Indonesian pay of masters (only news and sites that are not used)."""
SOURCES={k:SS[k] for k in 'US-ONET-535021 US-CFR-11404 US-USC-2304 US-MMP-25 FR-JUR-25 FR-PEAU-26 FR-BRO-25 NL-CAO-26 ES-NOSA-25 ES-RD-269 PT-PSL-26 PT-C61 BR-P111 IN-NAUT ID-PM70 ITF-ILO-26 SA-CML SA-NLO-26 UK-SHM-26 UK-SHJ-26 UK-MSA-92 UK-MSA-58'.split()}
ROWS=[
('sa-command','Saudi Arabia, maritime law: the operator appoints and dismisses the master; only the master commands ship and voyage; the officer next in rank takes over on death, absence or inability; the master keeps the ship seaworthy and the supplies sufficient','text','text','SA-CML'),
('sa-ports','Saudi Arabia: the master takes command in person when arriving at or leaving ports, in waterways and where navigation is difficult, even with a pilot on board','text','text','SA-CML'),
('sa-leave','Saudi Arabia: the master keeps command until the port is reached and orders the ship to be abandoned only in imminent danger and after asking the officers','text','text','SA-CML'),
('sa-order','Saudi Arabia: the master has the powers of a notary on board, keeps order, may impose penalties, records births and deaths in the logbook; after a crime collects evidence and may order the detention of a suspect','text','text','SA-CML'),
('sa-agent','Saudi Arabia: the master acts for the operator where no agent is present, follows the operator\'s commercial instructions, keeps documents and certificates on board','text','text','SA-CML'),
('sa-report','Saudi Arabia: logbook to the registration office within 24 hours of arrival; report on unusual events within 24 hours','24','hours','SA-CML'),
('sa-repair','Saudi Arabia: when a ship cannot be repaired in reasonable time, the master hires other ships to carry the goods to their destination','text','text','SA-CML'),
('br-duty','Brazil, duties: inspect the ship every day or have it inspected; keep a training programme; see that everybody knows the place and task in fire, collision or abandonment; supervise loading, unloading and ballast','text','text','BR-P111'),
('br-duty2','Brazil, duties: steer the ship in person in dangerous passages, on entering and leaving port, on mooring and anchoring, in storms and fog','text','text','BR-P111'),
('br-duty3','Brazil: in extreme danger the captain calls the officers to a council, has the casting vote and may act against its advice; leaves the ship last','text','text','BR-P111'),
('br-duty4','Brazil: may perform marriages, approve wills and record births and deaths on board in cases of necessity','text','text','BR-P111'),
('br-pen','Brazil, penalties a captain may give: spoken warning, written warning, suspension, putting ashore; nobody is punished without being heard','4','penalties','BR-P111'),
('br-rank','Brazil, ranks of captain: captain for all seas (Capitão de Longo Curso) and captain for coastal trade (Capitão de Cabotagem); navy officers may enter these ranks after a course','2','ranks','BR-P111'),
('in-master','India: the master is finally responsible for the ship, its cargo and its crew and for compliance with international and national law','text','text','IN-NAUT'),
('in-coc','India: master certificate after at least 36 months of sea service with at least 12 months as chief officer; written papers and oral examination on command, maritime law, commercial operations and emergencies','36; 12','months','IN-NAUT'),
('in-extra','India: a voluntary higher examination, Extra Master, with a dissertation, valued for posts ashore in administration, classification societies and academies','text','text','IN-NAUT'),
('in-shore','India: large ports engage experienced masters as pilots; teaching at maritime institutes is another way','text','text','IN-NAUT'),
('in-pay','India, guide, a month: chief officer 350,000 to 550,000; master 500,000 to 800,000 and more; senior master 800,000 to 1,000,000','350000; 550000; 500000; 800000; 1000000','INR a month','IN-NAUT'),
('es-need','Spain: master\'s degree in nautical studies, the certificate as first or second class pilot, and 36 months as bridge officer, or 24 with 12 as captain or first officer, on ships of 500 gross tonnage or more; the certificate has no limit','36; 24; 12; 500','months; GT','ES-RD-269'),
('es-small','Spain: a first class pilot with 36 months as bridge officer may command ships below 3,000 gross tonnage','36; 3000','months; GT','ES-RD-269'),
('es-pay','Spain, salvage and sea-going ships of a tug company, 2025: captain 3,129.65 a month and two extra payments of 2,447.96; computed 42,452 a year; first bridge officer 38,988','3129.65; 2447.96; 42452; 38988','EUR','ES-NOSA-25'),
('us-need','United States, master of ocean ships without limit: one year as chief mate; or 12 months on deck with the chief mate certificate, partly as second or third mate at half value','1; 12','year; months','US-CFR-11404'),
('us-help','United States: the captain must help any person in danger of being lost at sea when the ship is not put in serious danger; fine of up to 1,000 or prison of up to two years','1000; 2','USD; years','US-USC-2304'),
('us-pay','United States, state ferries of Alaska: master 64.53 an hour from July 2025, chief mate 55.15; 5 per cent more from July 2026; overtime 96.80','64.53; 55.15; 5; 96.80','USD an hour; %','US-MMP-25'),
('us-week','United States, state ferries of Alaska: two weeks on board with 168 hours of work, then two weeks off; or one week with 84 hours, then a week off','2; 168; 1; 84','weeks; hours','US-MMP-25'),
('us-gap','United States, state ferries of Alaska: a master earns 17 per cent more than a chief mate, on the small Lituya 7 per cent','17; 7','%','US-MMP-25'),
('us-calc','United States, computed: 64.53 x 1.05 x 2,184 hours (84 hours in each of 26 weeks) = 147,980 a year; residents of Alaska get 664.40 more for two weeks','147980; 2184; 664.40','USD; hours','US-MMP-25'),
('us-wage','United States, captains, mates and pilots of water vessels, May 2025: median 92,460; 75th percentile 127,180; 90th 170,640','92460; 127180; 170640','USD a year','US-ONET-535021'),
('us-onet','United States, survey of captains, mates and pilots: over 40 hours a week 82 %, decisions every day 80 %, very high responsibility for the safety of others 73 %, a mistake extremely serious 72 %','82; 80; 73; 72','%','US-ONET-535021'),
('us-task','United States, tasks: inspect the vessel, watch loading, dock and undock, use charts and weather reports, keep records, lead the crew, exchange information by radio','text','text','US-ONET-535021'),
('fr-pay','France, minimum a year from January 2025, captain in ocean trade: ships under 3,000 54,412.94; from 3,000 to 15,000 60,151.98; above 63,049.92; second captain 41,107.50 to 45,967.56','54412.94; 60151.98; 63049.92; 41107.50; 45967.56','EUR a year','FR-JUR-25'),
('fr-coast','France, the same agreement, coastal trade: captain 46,991.91 to 54,679.38; on ships under 500 41,960.13','46991.91; 54679.38; 41960.13','EUR a year','FR-JUR-25'),
('fr-ferry','France, ferries, minimum a month in 2026: captain on ships under 200 2,609.69; above 200 2,702.96; from 500 to 3,000 3,028.20; above 3,000 3,512.71; one month more at the end of the year','2609.69; 2702.96; 3028.20; 3512.71','EUR a month','FR-PEAU-26'),
('fr-need','France: one diploma for the command of ships up to 3,000 and one without limit; the second is prepared after a year at sea','3000; 1','tonnage; year','FR-BRO-25'),
('nl-scale','Netherlands, a month from January 2026, captain: ships of 9,000 to 18,000 gross tonnage 5,203 at step 0, 5,611 at step 2, 6,222 at step 5, 7,242 at step 10; above 18,000 5,462 to 7,602; up to 2,000 4,060 to 5,650','5203; 5611; 6222; 7242; 5462; 7602; 4060; 5650','EUR a month','NL-CAO-26'),
('nl-tank','Netherlands: tanker supplement of a captain 459 a month on ships of 9,000 to 18,000, 482 above','459; 482','EUR a month','NL-CAO-26'),
('nl-cao','Netherlands: captains have been covered by the agreement since April 2014; the captain orders overtime and decides when leave ashore is possible','2014','year','NL-CAO-26'),
('pt-pay','Portugal, Madeira ferry line, base pay a month from March 2026: captain 2,857.22; first officer 2,336.04; officer in charge of a watch 1,477.02','2857.22; 2336.04; 1477.02','EUR a month','PT-PSL-26'),
('pt-rank','Portugal, officers on deck: trainee, second class pilot, first class pilot, captain of the merchant navy','4','ranks','PT-C61'),
('id-need','Indonesia, certificate ANT I: certificate ANT II, then 36 months as officer of the watch on ships of 500 or more, or 24 months with 12 as chief officer on ships of 3,000 or more; course and examination; master of ships of all sizes','36; 500; 24; 12; 3000','months; GT','ID-PM70'),
('itf-pay','International service, minimum a month from January 2026: basic pay of the master 2,325, of the chief officer 1,501; the master with leave pay and overtime 4,083','2325; 1501; 4083','USD a month','ITF-ILO-26'),
('uk-command','United Kingdom, Shetland ferries: overall command after a procedure with the captain who leaves; safety of life, of the ship and of the sea come before timetable, cost and convenience','text','text','UK-SHJ-26'),
('uk-duty','United Kingdom, Shetland ferries, duties: safety rules known to the crew, right number of crew, new crew trained, drills, logbooks and oil record book, discipline, security and money on board, complaints of passengers','text','text','UK-SHJ-26'),
('uk-duty2','United Kingdom, Shetland ferries, duties: report defects, talk with coastguard, booking staff and passengers when service is disrupted, record accidents and keep the evidence, take own watches','text','text','UK-SHJ-26'),
('uk-jobneed','United Kingdom, Shetland ferries: certificate as master below 3,000 tonnes, radio certificate, medical certificate, service as master or mate, earlier post as manager, good ship handling','3000','tonnes','UK-SHJ-26'),
('uk-job','United Kingdom, Shetland ferries, 2026: master 68,884.04 to 73,740.81 a year with overtime and allowances; 42 hours a week on average; two weeks on, two weeks off','68884.04; 73740.81; 42; 2','GBP a year; hours; weeks','UK-SHM-26'),
('uk-collide','United Kingdom: after a collision the captain must help the other ship, stay until no more help is needed and give the names of ship and ports; fine or prison of up to two years','2','years','UK-MSA-92'),
('uk-danger','United Kingdom: a captain or seaman whose neglect of duty or drinking endangers a ship or people may be punished with up to two years of prison','2','years','UK-MSA-58'),
]
PAY=[('fr','0',54413,54413,'year','',2025,'A','total','fr-pay','Agreement for officers of maritime transport, ocean trade: captain by tonnage of the ship, small ships first.',''),
('fr','2-3',54413,60152,'year','',2025,'A','total','fr-pay','',''),
('fr','5',60152,60152,'year','',2025,'A','total','fr-pay','',''),
('fr','10',60152,63050,'year','',2025,'A','total','fr-pay','','')]
add(PAY,'nl',[5203,5611,6222,7242],'A','nl-scale',period='month',per=12,basis='base',year=2026,note='Agreement of the merchant navy: captain on ships of 9,000 to 18,000 gross tonnage, one step a year.')
add(PAY,'es',[42452]*4,'A','es-pay',year=2025,note='Agreement of a tug company, ships for salvage and the open sea.')
add(PAY,'pt',['2857.22']*4,'A','pt-pay',period='month',per=14,basis='base',year=2026,note='Agreement of a ferry line in Madeira.')
MI='international minimum of the master, 2,325 USD a month, at the official exchange rate, 12 months; no steps by years'
add(PAY,'br',[12990]*4,'E','itf-pay',period='month',per=12,basis='base',year=2026,note='The agreements of shipping companies could not be read; this is the lowest basic pay of the international scale.',method=MI)
PAY+=[('in','0',500000,500000,'month','12',2026,'G','total','in-pay','Guide of the Directorate General of Shipping: master; the most for a year, as the pay is counted for twelve months.',''),
('in','2-3',500000,500000,'month','12',2026,'G','total','in-pay','',''),
('in','5',500000,800000,'month','12',2026,'G','total','in-pay','',''),
('in','10',800000,800000,'month','12',2026,'G','total','in-pay','','')]
add(PAY,'id',[38311000]*4,'E','itf-pay',period='month',per=12,basis='base',year=2026,note='No published scale could be read; pay on domestic ships may be lower.',method=MI)
add(PAY,'sa',sa_vals(127180),'E','teach:sa-prof-wage scipay:sa-g8 teach:us-cps-prof us-wage',period='month',per=12,year=2026,note='No published pay could be read.',method='pay of Saudi professionals times the American ratio of the upper quarter of captains, mates and pilots to professionals')
add(PAY,'us',[147980]*4,'A','us-pay us-week us-calc',year=2026,note='Agreement for the state ferries of Alaska, 26 weeks of 84 hours; no steps by years.')
PAY+=[('uk','0',68884,68884,'year','',2026,'S','total','uk-job','Public ferries of the Shetland Islands, with overtime and allowances: bottom and top of the grade.',''),
('uk','2-3',68884,73741,'year','',2026,'S','total','uk-job','',''),
('uk','5',73741,73741,'year','',2026,'S','total','uk-job','',''),
('uk','10',73741,73741,'year','',2026,'S','total','uk-job','','')]
EST={'br':('@m: 2,325 x 5.5873','ITF-ILO-26'),'id':('@m: 2,325 x 16,477.9','ITF-ILO-26'),
'sa':('@m: 10,600 x 127,180/(1,567 x 52), with the grade steps of the civil service','SA-NLO-26')}
MEASURE="""Pay before tax, counted from the first command, not from the first post at sea. The certificate alone asks for two to three years as an officer, and one of them usually as chief officer. In France and the Netherlands pay depends on the size of the ship; tanker supplements and overtime come on top. The Indian amounts are a month’s pay counted for twelve months, the most a captain can earn in a year; the row stands far to the right because prices in India are low. Several agreements have no steps by years. @E@ cells (\\textsf{E}) are estimates."""
PLURAL="ship's captains"; SHORT='captains'
PEOPLE=('26/66/46, 56/88/75, 38/77/60, 26/66/45, 9/42/24',(109,12,107,12),'final decision under pressure, by day and night; command of a crew; rules, papers and money; long absences from home')
FLOW=([('a',0,0,'Deck officer\\\\ in charge of a watch'),('b',1,0,'Chief officer,\\\\ about 12 months'),('c',2,0,'Certificate\\\\ as master'),('d',3,0,'First command,\\\\ chosen by the owner')],[('a','b'),('b','c'),('c','d')],'in-coc, id-need, us-need, sa-command','From the first watch to the first command.')
RW=('4.2cm','5.2cm')
ROUTE=[
('fr','\\loc{capitaine de navire}','further diploma after a year at sea','deck officer; ships up to 3,000 or without limit','fr-need'),
('nl','\\loc{kapitein}','no figure found','promotion by the company','nl-cao'),
('es','\\loc{capitán de la marina mercante}','36 months as bridge officer','master’s degree and examination','es-need'),
('pt','\\loc{capitão da marinha mercante}','two ranks as pilot first','degree in nautical studies','pt-rank, deckoff:pt-deg'),
('br','\\loc{capitão de longo curso}','no figure found','way up from the ranks; course for navy officers','br-rank'),
('in','master mariner','36 months at sea, 12 as chief officer','written papers and oral examination','in-coc'),
('id','\\loc{nakhoda}','36 months, or 24 with 12 as chief officer','certificate ANT II, course, examination','id-need'),
('sa','master','no figure found','appointed by the operator','sa-command'),
('us','master','one year as chief mate','certificate as chief mate','us-need'),
('uk','master','service as master or mate','certificate, medical, radio certificate','uk-jobneed'),
]
PLACES=[
('fr','ENSM, maritime college','one diploma up to 3,000, one without limit','fr-need'),
('nl','companies under the agreement of the merchant navy','captains covered since 2014','nl-cao'),
('es','university schools; tests of the merchant navy directorate','examination of professional fitness','es-need, harbpil:es-train'),
('pt','ferry line of Madeira','one captain’s grade in the pay table','pt-pay'),
('br','training centres of the navy','two ranks of captain','br-rank'),
('in','examination centres in Mumbai, Chennai and Kolkata','written papers and oral examination','in-exam'),
('id','approved maritime colleges','course and state examination','id-need'),
('sa','shipping companies','no figure found','sa-command'),
('us','state ferries of Alaska','bids for posts among the officers','us-bid'),
('uk','Shetland Islands Council ferries','master or mate with a management post before','uk-jobneed'),
]
MAP=(['Second\\\\ officer','Chief\\\\ officer','Captain of a\\\\ small ship','Captain of a\\\\ large ship'],['Harbour\\\\ pilot','Fleet\\\\ superintendent','Ship\\\\ surveyor','Teacher at a\\\\ maritime college'],'in-coc, es-small, fr-pay, in-shore, deckoff:in-shore','Common moves. Dashed: posts ashore or in port.')
MAPFROM=2
BODY=r"""
# The job
A ship's captain, called master in law, commands the ship and the voyage. The captain answers for the people, the ship, the cargo and the sea around it. [[in-master, sa-command, uk-command]]
* Decisions. Safety of life comes first. A captain may cancel a departure or change the course at any time, whatever the timetable or the cost. [[uk-command]]
* Difficult water. The captain takes over the bridge in person in ports, narrow waters, storm and fog. A pilot on board does not change this. [[sa-ports, br-duty2]]
* The crew. The captain checks that enough qualified people are on board, trains new members and holds drills. [[uk-duty, br-duty]]
* Papers. Logbook, certificates and lists of crew, cargo and passengers must be complete and on board. [[sa-agent, sa-report, uk-duty]]
* The company. The captain follows the operator's commercial instructions and speaks for the operator in ports without an agent. When the ship cannot be repaired in reasonable time, a Saudi captain hires other ships for the cargo. [[sa-agent, sa-repair]]
P Law on board. Far from land the captain keeps order. In Saudi Arabia and Brazil captains record births and deaths, and after a crime a Saudi captain secures the evidence. Brazilian captains may even marry a couple or approve a last will in an emergency. [[sa-order, br-duty4]]
P Penalties. Brazilian rules allow four: a spoken warning, a written warning, suspension and putting a person ashore. Nobody may be punished without being heard. [[br-pen]]
P Help at sea. A captain must help people in danger when the own ship can do it safely. After a collision the two ships help each other and exchange names and ports. American and British law punish a captain who refuses. [[us-help, uk-collide]]
P In great danger. A Brazilian captain calls the officers together before the ship is given up. The captain has the last word and is the last to leave. Saudi law also asks for the advice of the officers. [[br-duty3, sa-leave]]
P Different from the deck officer. A deck officer (\cref{ch:deck-officer}) commands one watch and has one field, such as cargo or safety equipment. The captain is responsible for all fields and all hours. On large ships the officers keep the watches; on small ferries the captain also takes a watch. [[deckoff:in-rank, in-master, uk-duty2]]
P Different from the pilot. A harbour pilot (\cref{ch:harbour-pilot}) knows one port with its currents and winds. The captain is trained for the open sea and keeps the responsibility while the pilot conducts the ship. [[harbpil:br-diff, harbpil:fr-role]]
!people
# A working day
A day of a captain on a car ferry between islands, from the job profile of the Shetland ferries and the duties in Brazilian and Saudi rules. [[uk-duty, uk-duty2, br-duty, sa-ports]]
T 5.30. Two weeks on board begin. The captain who leaves explains the state of the ship, and both sign the change of command. [[uk-command, uk-job]]
T 6.00. Tour of the ship with the engineer. A light on the car deck is broken, and the captain reports it to the office. [[br-duty, uk-duty2]]
T 6.40. The wind forecast is read twice. The captain decides to sail and to follow the longer route behind the island. [[us-task, uk-command]]
T 7.00. Departure. The captain steers away from the quay from the bridge wing and gives the watch to the mate in open water. [[sa-ports, us-task]]
T 9.30. A new sailor joins. The captain explains the place and task of each person in case of fire. [[uk-duty, br-duty]]
T 11.00. Drill with fire hoses and the rescue boat. The time and the result go into the logbook. [[uk-duty]]
T 13.15. The wind grows stronger. The captain talks with the coastguard and the booking office and cancels the last trip. [[uk-duty2, uk-command]]
T 14.00. Forty passengers wait on the quay. The captain explains the decision and answers a complaint. [[uk-duty, uk-duty2]]
T 16.30. Time sheets, oil record book and orders for the night. The captain sleeps on board and can be called at any hour. [[uk-duty, us-onet]]
# Routes in
Nobody starts as a captain. The way leads through the ranks of the deck officer and at least two examinations. [[in-coc, id-need, es-need]]
!flow
!route
P Time at sea. India asks for 36 months of sea service, with twelve of them as chief officer. Spain and Indonesia accept 24 months when twelve were spent as chief officer. The United States ask for one year as chief mate. [[in-coc, es-need, id-need, us-need]]
P The examination. Indian candidates write papers and have an oral examination on command, maritime law, commercial operations and emergencies. Spain adds a master's degree in nautical studies. [[in-coc, es-need]]
P Size of the ship. Certificates have limits. A Spanish first class pilot with 36 months as bridge officer can command ships below \num{3000} gross tonnage. France has a diploma for ships up to \num{3000} and another without limit. [[es-small, fr-need]]
P Navy officers. In Brazil officers of the navy can become captains of merchant ships after a course at a training centre. Higher ranks enter as captain for all seas, middle ranks as captain for coastal trade. [[br-rank]]
P The first command. The certificate gives no post. The company chooses its captains and can dismiss them. In the Shetland Islands candidates need earlier experience as captain or mate and in a management post. [[sa-command, uk-jobneed]]
# How selective it is, and where to study
A ship has one captain and two or three deck officers below. The company decides who among the holders of the certificate gets the command. [[sa-command, deckoff:in-rank, uk-jobneed]]
P What companies look for. The Shetland notice lists leadership, good ship handling, the ability to deal with the public and knowledge of the safety rules. A valid medical certificate is needed as well. [[uk-jobneed]]
P State ferries. On the ferries of Alaska officers bid for posts. Masters, chief mates and all deck officers have their own lists by years of service. A master there earns 17 per cent more than the chief mate. [[us-bid, us-gap]]
P Further study. India has a voluntary examination above the master's certificate, called Extra Master, with a dissertation. It is valued for posts ashore. [[in-extra]]
!places
# Pay by experience
!pay
P United Kingdom. The Shetland ferries offered \gbp{68884} to \gbp{73741} a year in 2026, with overtime and island allowance. Captains there work two weeks and then have two weeks off. [[uk-job]]
P United States. The agreement of the Alaska ferries set \usd{64.53} an hour from July 2025, and five per cent more a year later. Over 26 weeks of 84 hours this makes \usd{147980} a year. Of all captains, mates and pilots, one in ten earned more than \usd{170640}. [[us-pay, us-calc, us-wage]]
P France. In ocean trade the minimum is \eur{54413} a year on ships under \num{3000} and \eur{63050} on the largest. In coastal trade it is \eur{46992} to \eur{54679}. Ferry captains have lower minimum pay, from \eur{2610} to \eur{3513} a month. [[fr-pay, fr-coast, fr-ferry]]
P Netherlands. A captain on a ship up to \num{2000} gross tonnage begins at \eur{4060} a month. On ships of \num{9000} to \num{18000} pay starts at \eur{5203} and reaches \eur{7242} after ten steps. Tankers bring \eur{459} more. [[nl-scale, nl-tank]]
P India. The guide of the shipping authority gives \inr{500000} to \inr{800000} a month for a master and up to \inr{1000000} for a senior master. A chief officer receives at most \inr{550000}. [[in-pay]]
P International minimum. The lowest basic pay of a captain in worldwide trade is \usd{2325} a month in 2026. With leave pay and overtime it is \usd{4083}. [[itf-pay]]
P Portugal. The ferry line of Madeira paid its captain \eur{2857} a month, two extra months included in the year, and \eur{2336} to its first officer. [[pt-pay]]
# Working conditions
* Always responsible. The captain has no colleague of the same rank on board. The chief officer takes over only when the captain is ill or away. [[sa-command]]
* Hours. Four out of five American captains and mates work over 40 hours a week. Alaska ferry officers work 84 hours in a week on board, followed by the same time at home. [[us-onet, us-week]]
* Two weeks on, two weeks off. Shetland ferries work in this rhythm, with 42 hours a week on average. [[uk-job]]
* Night calls. Storm, fog and port arrivals bring the captain to the bridge at any hour. [[br-duty2, sa-ports]]
* Punishment. In the United Kingdom neglect of duty or drinking that puts a ship in danger can lead to two years of prison. [[uk-danger]]
* Reports. In Saudi Arabia a report on an accident is due within 24 hours of arrival. The logbook goes to the authority within the same time. [[sa-report]]
* Leave. Months on board are followed by leave. The Dutch agreement grants it after four and a half months of service at the latest. [[deckoff:nl-leave]]
# Where it leads
!map
P Larger ships. In the French and Dutch agreements a captain earns more on a larger ship. After a promotion a Dutch officer starts at the first step above the old pay and then gains one step a year. [[fr-pay, nl-scale, deckoff:nl-promo]]
P Harbour pilot. Indian and Spanish ports take pilots from the captains. Spain asks for two years in command of ships above \num{1000} gross tonnage. [[in-shore, harbpil:es-need]]
P Ashore. Former captains supervise fleets, inspect ships for classification societies, teach at maritime institutes or work in maritime law and insurance. [[deckoff:in-shore, in-extra]]
"""
ROWS+=[('in-exam','India: examinations at the centres in Mumbai, Chennai and Kolkata; each level has written papers and an oral part','3','centres','IN-NAUT'),
('us-bid','United States, state ferries of Alaska: officers bid for posts; separate seniority lists for all deck officers, for masters and for chief mates; a master enters the list of masters after promotion by a bid award','3','lists','US-MMP-25')]
RELATED=[('Deck officer','deck-officer','commands a watch under the captain.'),
('Harbour pilot','harbour-pilot','brings ships through one port.'),
("Ship's engineer officer",'ships-engineer-officer','runs the engines and machines.'),
('Airline pilot','airline-pilot','commands an aircraft with passengers.')]
