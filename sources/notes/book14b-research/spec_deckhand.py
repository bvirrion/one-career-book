exec(open('/tmp/claude-1000/s/970553487341/scratchpad/book14b/py/common.py').read())
SLUG='deckhand'; PRE='deckha'; NO=19
NAME='deckhand'; TITLE='Deckhand'; CHART='a deckhand'
CODES='ISCO-08 8350; O*NET-SOC 53-5011; SOC 2020 8232; PCS 656B; CBO 7827'
IMG=('deckhand-mooring','A deckhand handles a mooring rope on the deck of a cargo ship.',"""The foredeck of a medium-sized cargo ship entering a harbour on an overcast morning. In the foreground a deckhand, a woman of about thirty of Southeast Asian appearance in orange overalls, a hard hat with the chin strap fastened, safety glasses, a life jacket, thick work gloves and safety boots, lays a heavy pale mooring rope in even turns on the steel deck beside a green mooring winch. A few metres behind, a man of about fifty of West African appearance in the same equipment stands at the control levers of the winch and looks towards the quay. Wet painted deck, railings, a grey harbour with cranes in the distance. Both stand clear of the tight rope. Ordinary natural faces, not any real person. No readable text, no logo, no brand, no flag, no insignia, no ship name.""")
GLANCE=[('The job','Handles ropes, keeps lookout and maintains the deck of a ship. [[us-task, uk-shet]]'),
('Route in','Short safety course or a maritime school, then time at sea. [[in-need, fr-cap, br-entry]]'),
('Licence','Safety training, medical certificate and a certificate for the watch. [[uk-ncs, es-watch, id-age]]'),
('Pay',''),
('Hours','Watches day and night; at least 10 hours of rest a day. [[itf-hours, uk-shet]]'),
('Status','Employee of a shipping company, a ferry line or the state. [[uk-ncs, uk-nlb]]')]
NOTES='Pay counts from the first contract as ordinary sailor on a merchant ship, ferry or tug. Officers are in the ledger of the deck officer. Fishing crews and naval sailors are left out. Shared rows: `teach:sa-prof-wage`, `scipay:sa-g8`, `teach:us-cps-prof`.'
SOURCES={
'US-ONET-535011':ON('53-5011','sailors and marine oilers'),
'US-CODE-7306':('United States Code, title 46, section 7306, able seamen','https://www.law.cornell.edu/uscode/text/46/7306'),
'US-CODE-7307':('United States Code, title 46, section 7307, able seamen, unlimited','https://www.law.cornell.edu/uscode/text/46/7307'),
'FR-PEAU-26':('Juristique, minimum wages of ferry operators in France, agreement of 31 March 2026','https://www.juristique.org/conventionnel/salaires-armateurs-services-passages-eau-2026'),
'FR-INSEE-23':('INSEE, employee pay by detailed occupation, 2023 (shared table)','data/derived/fr_insee_bts2023.csv'),
'FR-RNCP-39406':('France compétences, CAP maritime, RNCP 39406','https://www.francecompetences.fr/recherche/rncp/39406/'),
'FR-BRO-25':('Ministry in charge of the sea, France, La formation initiale maritime, 2025','https://formations.mer.gouv.fr/sites/default/files/2025-05/brochure-formation-initiale-maritime%20VF.pdf'),
'NL-CAO-26':('Collective agreement for the Dutch merchant navy 2026, full text with the wage table of 1 January 2026','https://bcsdelta.bcs.nl/hc/nl/article_attachments/33735394380178'),
'ES-NOSA-25':('Boletín Oficial del Estado, agreement of Remolcadores Nosa Terra 2025-2028','https://boe.es/boe/dias/2025/06/14/pdfs/BOE-A-2025-12024.pdf'),
'ES-ORD-02':('Boletín Oficial del Estado, order on the training of deck and engine sailors, 2002, consolidated text','https://boe.es/buscar/pdf/2002/BOE-A-2002-18310-consolidado.pdf'),
'PT-PSL-26':('Company agreement of Porto Santo Line and the union federation FESMAR, pay from March 2026 (Madeira labour office)','https://www.madeira.gov.pt//Portals/22/Documentos/AE%20-%20PORTO%20SANTO%20LINE.pdf'),
'PT-C61':('Directorate-General for maritime resources (DGRM), Portugal, circular 61, professional life of seafarers','https://www.dgrm.pt/documents/20143/618316/C_61_PT_+Rev+10.pdf/83f21e4e-efdd-c46f-fe5c-8a94eb37a799'),
'BR-P111':('Directorate of Ports and Coasts, Brazil, Portaria 111 of 2003, rules for professional seafarers (text on Normas Brasil)','https://www.normasbrasil.com.br/norma/portaria-111-2003_188495.html'),
'IN-MTI-26':('Shipping Corporation of India Land and Assets, Maritime Training Institute, General Purpose Rating course 2026','https://mti.shipindia.com/courses/gp-rating-leading-to-2nd-mate-ncv/'),
'IN-DGS-12':('Directorate General of Shipping, India, order 12 of 2026','https://dgma.gov.in/download/1779689701_6a13e8e5c4b70_dgs-order-12-of-2026.pdf'),
'IN-NAUT':('Directorate General of Shipping, India, nautical careers, 2026','https://dgma.gov.in/nautical-officer-career'),
'ID-PM70':('Ministry of Transport, Indonesia, regulation PM 70 of 2013 on the training and certificates of seafarers','https://peraturan.bpk.go.id/Download/270797/pm_70_tahun_2013.pdf'),
'ITF-ILO-26':('International Transport Workers\' Federation, ILO minimum wage scale from 1 January 2026, all ranks','https://www.itfseafarers.org/sites/default/files/node/resources/files/25En204REILORecommendedMinimumWages20262028Ax1.pdf'),
'ITF-WAGE':('International Transport Workers\' Federation, page on the wages, hours and leave of seafarers','https://www.itfseafarers.org/en/resources/wages'),
'SA-NLO-26':('National Labor Observatory, Saudi Arabia, wages of Saudi employees, first quarter of 2026 (key of the row teach:sa-prof-wage)','https://nlo.gov.sa/'),
'UK-NCS':('National Careers Service, Merchant Navy rating','https://nationalcareers.service.gov.uk/job-profiles/merchant-navy-rating'),
'UK-SHET-26':('Shetland Islands Council, Deckhand, Shetland based vessels, January 2026','https://myjobscotland.gov.uk/councils/shetland-islands-council/jobs/deckhand-shetland-based-vessels-456563'),
'UK-NLB-26':('Northern Lighthouse Board, Able Seafarer Deck Apprentices, April 2026','https://myjobscotland.gov.uk/organisations/northern-lighthouse-board/jobs/able-seafarer-deck-apprentices-468455'),
'UK-ASHE-25':('Office for National Statistics, Annual Survey of Hours and Earnings 2025, table 14 (shared table)','data/derived/uk_ashe2025r_t14.csv'),
'UK-SEAF-25':('Department for Transport, Seafarers in the UK shipping industry: 2025','https://www.gov.uk/government/statistics/seafarers-in-the-uk-shipping-industry-2025/seafarers-in-the-uk-shipping-industry-2025'),
}
ROWS=[
('us-task','United States, tasks of sailors: handle lines to moor ships; stand watch in the bow or on the bridge wing and look for obstacles, buoys and lighthouses; splice and repair ropes and wires; run and maintain winches and cranes; wash decks','text','text','US-ONET-535011'),
('us-task2','United States, further tasks: chip rust with wire brushes and air tools; paint decks, sides and lifeboats; grease machinery; steer under the orders of an officer; lower lifeboats in an emergency; attach hoses and run pumps for liquid cargo','text','text','US-ONET-535011'),
('us-onet','United States, survey of sailors: protective equipment every day 91 %, noise every day 79 %, very hot or cold temperatures every day 44 %, dangerous equipment every day 39 %','91; 79; 44; 39','%','US-ONET-535011'),
('us-onet2','United States, survey of sailors: a mistake would be extremely serious 51 %, very high responsibility for the safety of others 56 %, constant contact with others 46 %','51; 56; 46','%','US-ONET-535011'),
('us-wage','United States, sailors and marine oilers, May 2025: 10th percentile 34,560; 25th 41,430; median 51,520; 75th 67,590; 90th 83,620','34560; 41430; 51520; 67590; 83620','USD a year','US-ONET-535011'),
('us-able','United States, able seaman: at least 18 years, examination or recognised training, sight, hearing and physical condition good enough for the duties','18','years','US-CODE-7306'),
('us-time','United States, able seaman without limits: at least 18 months of service on deck at sea or on the Great Lakes; three years before the change of law of 2025','18; 3','months; years','US-CODE-7307'),
('fr-ferry','France, ferries, minimum a month in 2026 for 35 hours a week: sailor 1,847.80; qualified sailor 1,868.98; helmsman 1,923.61; bosun 2,001.95; one month more at the end of the year; 0.3 per cent for each year in the company','1847.80; 1868.98; 1923.61; 2001.95; 1; 0.3','EUR a month; month; %','FR-PEAU-26'),
('fr-pay','France, ferries, computed for 13 payments: sailor 24,021; qualified sailor after two years 24,442; helmsman after five years 25,382','24021; 24442; 25382','EUR a year','FR-PEAU-26'),
('fr-insee','France, sailors of the merchant navy (PCS 656B), 2023: median in the band from 40,000 to 49,999; 221 posts in the sample','40000--49999; 221','EUR a year; posts','FR-INSEE-23'),
('fr-cap','France, CAP maritime: sailor on any ship once the maritime certificates are obtained; it leads to the certificate of deck sailor; on cargo ships the sailor takes part in steering, protects crew and passengers and helps with cargo','text','text','FR-RNCP-39406'),
('fr-school','France: 12 maritime secondary schools along the coast with 1,760 pupils in September 2024, most of them boarders; courses at school, periods on a working ship and certificates of the international convention','12; 1760','schools; pupils','FR-BRO-25'),
('nl-scale','Netherlands, a month from 1 January 2026: trainee sailor (group II) 2,613 at step 2, 2,699 at step 3; sailor (group III) 2,707 at step 2, 2,881 at step 4, 3,323 at step 9, 3,410 at step 10; one step a year','2613; 2699; 2707; 2881; 3323; 3410','EUR a month','NL-CAO-26'),
('nl-prom','Netherlands: a trainee sailor becomes sailor after three years at the latest; half of the years as sailor on inland ships count, up to five','3; 5','years','NL-CAO-26'),
('nl-tank','Netherlands: supplement on tankers 210 a month in group II and 217 in group III','210; 217','EUR a month','NL-CAO-26'),
('nl-leave','Netherlands: a working day of leave for each Saturday and Sunday on board, besides 32 working days a year, 34 on tankers; leave at the latest after 4.5 months of service','32; 34; 4.5','days a year; months','NL-CAO-26'),
('nl-port','Netherlands: in port the normal day has eight hours between 6.00 and 18.00; port watch at most once in three watches; time ashore at least twice in three days where the port allows it','8; 3','hours; watches','NL-CAO-26'),
('nl-cargo','Netherlands: crew may load, unload or lash cargo in port only when there are too few qualified dock workers, only by choice and for extra pay','text','text','NL-CAO-26'),
('nl-ground','Netherlands: agreement covers sea-going ships of the member companies; pump sailor and lead sailor are in the same group as the qualified sailor','text','text','NL-CAO-26'),
('es-pay','Spain, tugs and coastal ships, 2026: deck boy 1,402.27 a month and extra payments of 1,196.03; bridge or engine sailor 1,987.96 and 1,737.56; two extra payments a year','1402.27; 1196.03; 1987.96; 1737.56; 2','EUR a month; payments a year','ES-NOSA-25'),
('es-calc','Spain, computed: deck boy 19,219 a year; sailor on salvage ships 25,886; sailor on tugs 27,331','19219; 25886; 27331','EUR a year','ES-NOSA-25'),
('es-rest','Spain: one day of rest for each day of work on harbour tugs in Vigo, in the Balearic ports and on salvage ships; one for two days of work on other sea-going ships','1; 1; 2','days','ES-NOSA-25'),
('es-watch','Spain: crew who take part in the navigation watch need the title of bridge sailor; course of at least 60 hours, 45 of theory and 15 of practice, after the basic safety course','60; 45; 15','hours','ES-ORD-02'),
('es-prog','Spain, contents of the course: compasses, orders to the helmsman, change from autopilot to hand steering, duties of the lookout, light and sound signals, handing over the watch, alarms','text','text','ES-ORD-02'),
('pt-pay','Portugal, Madeira ferry line, base pay a month from March 2026: sailor second class 940.00; sailor first class 968.20; bosun 1,166.99; food worth 13.67 a day','940.00; 968.20; 1166.99; 13.67','EUR a month; EUR a day','PT-PSL-26'),
('pt-cat','Portugal: the ratings on deck are trainee sailor and sailor; above them come local, coastal and high-sea masters, then officers; a basic safety certificate and a proof of physical and mental fitness are required','text','text','PT-C61'),
('br-entry','Brazil: from 18 years, after the training course for seafarers (CFAQ); the graduate enters as deck boy, level 3; the special module leads to auxiliary sailor on small craft, level 2','18; 3; 2','years; level','BR-P111'),
('br-adapt','Brazil, adaptation course for the seagoing group: 15 weeks with a supervised period on board','15','weeks','BR-P111'),
('br-up','Brazil: masters of coastal ships and bosuns with more than three years on board, recommended by company or master, may become second officer after a further course','3','years','BR-P111'),
('in-need','India, course for general purpose ratings: school leaving certificate after class 10 or 12 with 40 per cent, 40 per cent in English; unaided vision 6/6, no colour blindness','10; 12; 40; 40','class; %','IN-NAUT'),
('in-course','India: six months at the institute in Mumbai, then 12 months on ships; fee 450,000, for women 360,000; online examination of two hours, interview, medical test','6; 12; 450000; 360000; 2','months; INR; hours','IN-MTI-26'),
('in-age','India: upper age limit for the course raised from 25 to 28 years in May 2026','25; 28','years','IN-DGS-12'),
('in-warn','India: about 350,000 people had obtained a seafarer\'s book after five short safety courses only, and nearly 180,000 of them had not found a first ship; since May 2026 short courses alone no longer give the right to the book','350000; 180000','people','IN-DGS-12'),
('in-aband','Seafarers who asked the ITF for help after being abandoned in 2024: 3,133, of them 899 Indians','3133; 899','people','IN-DGS-12'),
('id-age','Indonesia: medical certificate from 16 years, valid for two years at most; rating of the navigation watch from 16 years with two months of watch practice or three months at sea with the basic diploma','16; 2; 16; 2; 3','years; months','ID-PM70'),
('id-able','Indonesia, able seafarer deck: from 18 years, at least 12 months of service on deck with the first certificate, then a course; required on ships of 500 gross tonnage or more','18; 12; 500','years; months; GT','ID-PM70'),
('itf-pay','International service, minimum basic pay a month from January 2026 by the ILO rate and its ITF scale: ordinary seaman 513, able seafarer 690, bosun 771; with 104 hours of overtime and leave pay the able seafarer reaches 1,212','513; 690; 771; 104; 1212','USD a month; hours','ITF-ILO-26'),
('itf-hours','International rules: at least 10 hours of rest a day and 77 a week, or at most 14 hours of work a day and 72 a week; normal week of 48 hours; leave of at least 2.5 days for each month','10; 77; 14; 72; 48; 2.5','hours; days','ITF-WAGE'),
('uk-ncs','United Kingdom, rating: 21,000 for beginners, 30,000 with experience; apprenticeship or direct application; basic sea safety training and medical certificate; a certificate for ratings of the watch may be needed','21000; 30000','GBP a year','UK-NCS'),
('uk-task','United Kingdom, tasks of a rating: moor ships, load and unload, inspect and clean holds and tanks, repair and paint, test fire-fighting and life-saving equipment, routine maintenance','text','text','UK-NCS'),
('uk-shet','United Kingdom, Shetland ferries 2026: windlass, capstan and ramps, lookout by day and night, securing of vehicles and cargo, sounding of tanks; 48.72 hours a week, two weeks on and two off; 49,906 to 53,063 with overtime and island allowance','48.72; 2; 2; 49906--53063','hours; weeks; GBP a year','UK-SHET-26'),
('uk-shet2','United Kingdom, Shetland: the deckhand is under the command of the master and reports to the mate or the engineer','text','text','UK-SHET-26'),
('uk-nlb','United Kingdom, lighthouse tenders: apprentice on deck 23,820 a year; college in Glasgow; two months on board, one month off; mentor on the ship and a training book','23820; 2; 1','GBP a year; months','UK-NLB-26'),
('uk-ashe','United Kingdom, marine and waterways transport operatives, full-time, 2025: 40th percentile 37,964; median 39,888; 60th percentile 43,827','37964; 39888; 43827','GBP a year','UK-ASHE-25'),
('uk-num','United Kingdom, 2025: about 24,550 seafarers at sea, among them 10,510 ratings; ratings 6 per cent more than in 2024','24550; 10510; 6','people; %','UK-SEAF-25'),
]
PAY=[('fr','0',24021,24021,'year','',2026,'A','total','fr-pay fr-ferry','Agreement of ferry operators: sailor, qualified sailor, helmsman; then sailors of the merchant navy of all ages.',''),
('fr','2-3',24442,24442,'year','',2026,'A','total','fr-pay fr-ferry','',''),
('fr','5',25382,25382,'year','',2026,'A','total','fr-pay fr-ferry','',''),
('fr','10',40000,49999,'year','',2023,'O','total','fr-insee','',''),
('nl','0','2613','2613','month','12',2026,'A','base','nl-scale nl-prom','Agreement of the merchant navy: trainee sailor, sailor after three years.',''),
('nl','2-3','2613','2699','month','12',2026,'A','base','nl-scale','',''),
('nl','5','2881','2881','month','12',2026,'A','base','nl-scale','',''),
('nl','10','3323','3323','month','12',2026,'A','base','nl-scale','','')]
add(PAY,'es',[19219,(25886,27331),(25886,27331),(25886,27331)],'A','es-calc es-pay',year=2026,note='Agreement of a tug company: deck boy, then sailor; no step for seniority.')
PAY+=[('pt','0','940.00','940.00','month','14',2026,'A','base','pt-pay','Agreement of a ferry line in Madeira: sailor of second, then first class; up to bosun after ten years.',''),
('pt','2-3','968.20','968.20','month','14',2026,'A','base','pt-pay','',''),
('pt','5','968.20','968.20','month','14',2026,'A','base','pt-pay','',''),
('pt','10','968.20','1166.99','month','14',2026,'A','base','pt-pay','','')]
MI='international minimum for the rank (ordinary seaman, able seafarer, bosun) at the official exchange rate, 12 months'
add(PAY,'br',[2866,3855,3855,(3855,4308)],'E','itf-pay',period='month',per=12,basis='base',year=2026,note='The agreements of shipping companies could not be read; pay on coastal ships may differ.',method=MI)
add(PAY,'in',[44710,60140,60140,(60140,67200)],'E','itf-pay',period='month',per=12,basis='base',year=2026,note='No published scale could be read.',method=MI)
add(PAY,'id',[8453000,11370000,11370000,(11370000,12704000)],'E','itf-pay',period='month',per=12,basis='base',year=2026,note='No published scale could be read; pay on domestic ships may be lower.',method=MI)
add(PAY,'sa',sa_vals(51520),'E','teach:sa-prof-wage scipay:sa-g8 teach:us-cps-prof us-wage',period='month',per=12,year=2026,note='No published pay could be read.',method='pay of Saudi professionals times the American ratio of sailors to professionals')
PAY+=[('us','0',34560,34560,'year','',2025,'O','total','us-wage','Sailors and marine oilers: lowest tenth, lowest quarter, median, highest quarter.',''),
('us','2-3',41430,41430,'year','',2025,'O','total','us-wage','',''),
('us','5',51520,51520,'year','',2025,'O','total','us-wage','',''),
('us','10',67590,67590,'year','',2025,'O','total','us-wage','',''),
('uk','0',24780,30000,'year','',2026,'E','total','uk-ncs minw:uk-nlw','National guide, then transport workers on water, full-time.','from the legal minimum for a full year to the experienced pay of the national guide'),
('uk','2-3',30000,30000,'year','',2026,'G','total','uk-ncs','',''),
('uk','5',37964,37964,'year','',2025,'O','total','uk-ashe','',''),
('uk','10',39888,39888,'year','',2025,'O','total','uk-ashe','','')]
EST={'br':('@m: 513, 690 and 771 USD x 5.5873','ITF-ILO-26'),
'in':('@m: 513, 690 and 771 USD x 87.158','ITF-ILO-26'),
'id':('@m: 513, 690 and 771 USD x 16,477.9','ITF-ILO-26'),
'sa':('@m: 10,600 x 51,520/(1,567 x 52), with the grade steps of the civil service','SA-NLO-26'),
'uk':('@m: 24,780 to 30,000','UK-NCS')}
MEASURE="""Pay before tax, counted from the first contract as a sailor on a merchant ship, ferry or tug. The French, Dutch, Spanish and Portuguese figures come mostly from agreements; food and lodging on board are free and not counted. Overtime, tanker and night supplements come on top. @E@ cells (\\textsf{E}) are estimates."""
PLURAL='deckhands'; SHORT='deckhands'
PEOPLE=('22/62/41, 42/80/61, 27/68/47, 31/72/52, 19/60/38',(97,12,95,12),'school diploma or less; steady practical work under orders; long lookouts; months in a small crew away from home')
FLOW=([('a',0,0,'School leaving\\\\ certificate'),('b',1,0,'Safety course and\\\\ medical test'),('c',2,0,'Trainee sailor\\\\ on board'),('d',3,0,'Able seafarer after\\\\ 12 to 18 months')],[('a','b'),('b','c'),('c','d')],'in-need, uk-ncs, id-able, us-time','From school to able seafarer.')
RW=('4.2cm','5.0cm')
ROUTE=[
('fr','\\loc{matelot de la marine marchande}','CAP maritime at a maritime school','certificate of deck sailor','fr-cap, fr-school'),
('nl','\\loc{matroos}','up to three years as trainee sailor','diploma or practice on board','nl-prom, nl-scale'),
('es','\\loc{marinero de puente}','course of at least 60 hours','basic safety course first','es-watch'),
('pt','\\loc{marinheiro}','none found','safety certificate, proof of fitness','pt-cat'),
('br','\\loc{moço de convés}','course for seafarers; 15 weeks for the short form','from 18 years','br-entry, br-adapt'),
('in','general purpose rating','6 months at school, 12 months on ships','class 10 with 40 per cent; at most 28 years','in-course, in-need, in-age'),
('id','\\loc{kelasi, juru mudi}','two months of watch practice, or time at sea','from 16 years, medical certificate','id-age'),
('sa','deckhand','none found','none found on an official page','itf-hours'),
('us','ordinary seaman, able seaman','18 months on deck for the highest level','18 years; examination; medical test','us-able, us-time'),
('uk','deck rating','apprenticeship or direct entry','basic safety training, medical certificate','uk-ncs, uk-nlb'),
]
PLACES=[
('fr','12 maritime secondary schools','\\num{1760} pupils in 2024','fr-school'),
('nl','companies with trainee posts','no figure found','nl-prom'),
('es','approved training centres','course of 60 hours or more','es-watch'),
('pt','training for the basic safety certificate','no figure found','pt-cat'),
('br','courses under the navy\'s port directorate','no figure found','br-entry'),
('in','Maritime Training Institute, Mumbai','examination, interview, medical test','in-course'),
('id','approved maritime training bodies','12 months on deck before the higher course','id-able'),
('sa','shipping companies','no figure found','itf-hours'),
('us','ships and recognised training','18 months on deck for the top level','us-able, us-time'),
('uk','shipping companies with City of Glasgow College and others','\\num{10510} ratings at sea in 2025','uk-nlb, uk-num'),
]
MAP=(['Trainee\\\\ sailor','Able\\\\ seafarer','Bosun','Deck\\\\ officer'],['Dock\\\\ worker','Fisher','Ship’s engineer\\\\ officer','Harbour\\\\ pilot'],'br-up, itf-pay, in-need','Common moves. Dashed: neighbouring jobs.')
MAPFROM=1
BODY=r"""
# The job
Deckhands do the practical work on the deck of a ship. They moor it, keep lookout, steer when an officer orders it, look after the cargo and keep the ship free of rust. [[us-task, us-task2, uk-shet]]
* Mooring. The crew sends ropes ashore, tightens them with winches and takes them in again before departure. On ferries the deckhand also works the ramps. [[us-task, uk-shet]]
* Lookout. The deckhand watches the sea from the bow or the bridge wing and reports ships, buoys, lights and obstacles to the officer. [[us-task, es-prog]]
* Steering. Under the orders of an officer the deckhand holds a course by hand when the autopilot is switched off. [[us-task2, es-prog]]
* Cargo. Vehicles and containers must be secured, holds cleaned and tanks sounded. On tankers the sailor connects hoses and helps with the pumps. [[uk-shet, uk-task, us-task2]]
* Maintenance. Deckhands remove rust, paint, grease moving parts and repair ropes and wires. [[us-task, us-task2]]
P Safety work. Deckhands test the equipment against fire and the lifeboats. In an emergency they lower the boats and help the passengers. More than half of American sailors say that they carry very high responsibility for the safety of others. [[uk-task, us-task2, us-onet2]]
P Line of command. The master commands the ship. The deckhand reports to an officer, usually the mate, and on small ships also to the engineer. The bosun is the senior sailor on deck. [[uk-shet2, itf-pay, pt-pay]]
P Kinds of ship. Work differs between tankers, container ships, ferries, supply ships and tugs. The ferry crews of Shetland work for two weeks and then have two weeks off. On Dutch cargo ships a period on board may last more than four months. [[uk-ncs, uk-shet, nl-leave]]
P Different from the dock worker. Dock workers (Book 2) load and unload ships in port and live ashore. In the Netherlands sailors may do this work only when there are too few dock workers, by choice and for extra pay. [[nl-cargo]]
P Different from the deck officer. The officer (\cref{ch:deck-officer}) is in charge of the watch and decides on course and speed. The deckhand is the lookout or helmsman of the same watch and holds a certificate for ratings. [[es-watch, us-task2, id-able]]
!people
# A working day
A day at sea on a coastal cargo ship, from the duties in American, British and Spanish documents. [[us-task, uk-task, es-prog]]
T 3.45. The deckhand is called and dresses warmly. On the bridge the colleague of the previous watch reports the course and the ships in sight. [[es-prog]]
T 4.00. Lookout. It is dark, and the deckhand reports a fishing boat on the right side to the officer. Later the officer orders hand steering for half an hour. [[us-task, us-task2]]
T 8.00. End of the watch, breakfast and sleep. The deckhand must have at least ten hours of rest in the day. [[itf-hours]]
T 13.00. Maintenance on deck. Two sailors chip rust from a railing with an air tool and cover the steel with a first coat of paint. [[us-task2, us-onet]]
T 15.00. The bosun and the deckhand test a fire hose and the winch of the lifeboat. [[uk-task, us-task2]]
T 16.00. Second watch. The ship comes near the port, and the deckhand looks for the buoys of the channel. [[us-task]]
T 19.10. Mooring. In helmet, gloves and life jacket the deckhand passes the ropes to the quay and runs the winch until the ship lies still. [[us-task, uk-shet, us-onet]]
# Routes in
Most sailors begin with school, a safety course and a medical certificate. Experience on board then opens the higher certificates. [[uk-ncs, in-need, id-able]]
!flow
!route
P France. Twelve maritime secondary schools along the coast teach the trade. The CAP maritime combines lessons, periods on a working ship and the certificates of the international convention on training. With it the graduate can obtain the certificate of deck sailor. [[fr-school, fr-cap]]
P Spain. Sailors who take part in the watch need the title of bridge sailor. The course lasts at least 60 hours, of which 15 are practice. It covers compasses, steering orders, the duties of the lookout and light and sound signals. [[es-watch, es-prog]]
P India. The course for general purpose ratings takes six months ashore and twelve months on ships. At the institute in Mumbai it costs \inr{450000}, and \inr{360000} for women. Since May 2026 five short safety courses alone no longer open the profession. [[in-course, in-warn]]
P Brazil. Candidates must be 18 and pass the training course for seafarers. They then enter as \loc{moço de convés}. A special module leads to work on small craft. [[br-entry]]
P Indonesia. A rating may join the watch at 16 after two months of practice under supervision. The certificate of able seafarer follows from 18, after twelve months on deck and another course. Ships of 500 gross tonnage or more require it. [[id-age, id-able]]
P United States. The highest level of able seaman now requires 18 months of service on deck. Before a change of law in 2025 it was three years. Candidates pass an examination and a medical test. [[us-time, us-able]]
# How selective it is, and where to study
Health decides first. Sight, colour vision, hearing and physical condition are tested, and the medical certificate must be renewed. [[us-able, in-need, id-age]]
P Tests. The institute in Mumbai holds an online examination of two hours in English, arithmetic, reasoning and professional knowledge. Candidates who pass come to an interview, and the medical test is last. The upper age limit rose to 28 years in 2026. [[in-course, in-age]]
P First ship. A certificate does not guarantee work. In India nearly \num{180000} holders of a seafarer's book were still without a first ship in 2026. They had taken only short safety courses, not the long one. The authority warns of agents who take money for false promises. [[in-warn]]
P Apprentices. British shipping companies and public bodies pay their apprentices. The Northern Lighthouse Board sends them to a college in Glasgow and to its ships, two months on board and one month off. [[uk-ncs, uk-nlb]]
P Numbers. About \num{10510} of the \num{24550} British seafarers at sea in 2025 were ratings, 6 per cent more than a year before. [[uk-num]]
!places
# Pay by experience
!pay
P Netherlands. The agreement sets one step for each year of service. A trainee starts at \eur{2613} a month and becomes sailor after three years at the latest. After ten years the pay reaches about \eur{3300}. Work on a tanker adds more than \eur{200} a month. [[nl-scale, nl-prom, nl-tank]]
P France. The ferry agreement pays a sailor \eur{1848} a month and a qualified sailor \eur{1869}, with a thirteenth month. The median of all sailors in the merchant navy lies above \eur{40000} a year. That group includes sailors of all ages and on all kinds of ship. [[fr-ferry, fr-insee]]
P Spain. On tugs a deck boy earned \eur{1402} a month in 2026 and a sailor \eur{1988}, with two extra payments a year. [[es-pay]]
P International service. The minimum basic pay for an able seafarer is \usd{690} a month in 2026. With leave pay and the usual overtime it comes to about \usd{1212}. Unions and shipowners agreed on it at the International Labour Organization. [[itf-pay, ilo-ab]]
P United Kingdom. The national guide gives \gbp{21000} for beginners and \gbp{30000} with experience. The ferries of Shetland offered about \gbp{50000} in 2026 for long weeks with overtime and an island allowance. [[uk-ncs, uk-shet]]
# Working conditions
* Rest. International rules demand at least 10 hours of rest a day and 77 a week. Lookout is kept by day and by night. [[itf-hours, uk-shet]]
* Time away. Dutch crews go on leave after at most four and a half months. Each weekend on board gives extra days of leave. [[nl-leave]]
* Tugs and ferries. Harbour tugs in Vigo give one day of rest for each day of work. Shetland crews work two weeks and are free for two. [[es-rest, uk-shet]]
* Body and weather. Nine out of ten American sailors wear protective equipment every day. Many work in great heat or cold, close to dangerous machines and in constant noise. [[us-onet]]
* Port. The normal day in port has eight hours. Dutch crews can go ashore at least twice in three days where the port allows it. [[nl-port]]
* Abandoned crews. Crews are sometimes left on board without support. In 2024 a total of \num{3133} seafarers asked the international federation of transport workers for help. [[in-aband]]
# Where it leads
!map
P Able seafarer and bosun. More service and a course lead to able seafarer. The bosun leads the deck crew. In the international scale the bosun's minimum is about a tenth above that of the able seafarer. [[id-able, itf-pay]]
P Officer. Sailors can take the examinations for officers after enough time at sea. In Brazil bosuns with more than three years on board may become second officer after a further course. Indian ratings can qualify for coastal ships first. [[br-up, in-need, in-ncv]]
P Tugs, pilot boats and offshore. Tugs, pilot boats and supply ships employ deckhands as well. Harbour tugs in Vigo give as many days of rest as days of work. [[us-jobs, uk-ncs, es-rest]]
P Ashore. The British guide names engineering ashore, ship surveying, port management and shipping services as later careers. The Marine Society helps seafarers with the move ashore. [[uk-shore]]
"""
ROWS+=[('ilo-ab','Shipowners and unions agreed at the ILO on the minimum basic pay of the able seafarer: 690 a month from 2026, 704 from 2027, 715 from 2028','690; 704; 715','USD a month','ILO-AB'),
('in-ncv','India: ratings can qualify step by step as able seafarer, then as officer of coastal ships and later of all ships','text','text','IN-NAUT'),
('us-jobs','United States, titles in use: able seaman, deckhand, relief deckhand, pilot boat deckhand, tankerman, oiler','text','text','US-ONET-535011'),
('uk-shore','United Kingdom: moves to engineering ashore, marine surveying, port management and shipping services; support from the Marine Society','text','text','UK-NCS')]
SOURCES['ILO-AB']=('International Labour Organization, agreement on the minimum wage of seafarers','https://www.ilo.org/resource/news/subcommittee-wages-seafarers-reaches-agreement-increase-seafarer-minimum')
RELATED=[("Ship's engineer officer",'ships-engineer-officer','runs the engines.'),
('Deck officer','deck-officer','is in charge of the watch on the bridge.'),
('Sea rescue crew member','sea-rescue-crew-member','rescues people from ships and the sea.'),
('Dock worker','Book 2','loads and unloads ships in port.'),
('Coastguard','coastguard','watches the coast and leads rescues at sea.')]
