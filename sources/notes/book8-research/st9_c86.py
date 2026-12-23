from h import *
from fin import fin
from uu import U
S='fisheries-officer'; p='fisho'
c=C(S,p,'fisheries officer',86,intro="Pay counts from the first paid year as a fisheries officer. Shared rows: `scipay`, `metr:es-sum` (base pay of group A2 in Spain), `emd:fr-grid`, `minw`.\nCodes (not printed): O*NET-SOC 33-3031.00; ISCO-08 3359, 2132; SOC 2020 3581; ROME K1704; CBO 2140-10, 3522.\nNot read: efishmed.efca.europa.eu (403), sepg.pap.hacienda.gob.es and chooseandconnect.com (closed by robots.txt), documents.dadesobertes.gencat.cat, servicio.mapa.gob.es and sianter.kkp.go.id (404). Two gazette lists with names of staff (BOE-A-2026-6335, 6345) were closed at once and are not cited.")
s=c.src; r=c.row
s('UK-EIFCA-IFCO','Eastern IFCA, Inshore Fisheries and Conservation Officer, Lowestoft, July 2026',U['fo-east'])
s('UK-EIFCA-SEN','Eastern IFCA, Senior Inshore Fisheries and Conservation Officer (Marine), July 2026',U['fo-senp'])
s('UK-EIFCA-JD','Eastern IFCA, job description, Senior IFCO (Marine), March 2026',U['fo-sen'])
s('UK-NWIFCA','North Western IFCA, vacancy, science officer, September 2026',U['fo-nw'])
s('FR-DDTM62','State coastal service of Pas-de-Calais, recruitment of a syndic des gens de mer, Boulogne-sur-Mer, April 2026',U['fo-synd'])
s('FR-ECO-TSPDD','French environment ministries, competition for technicien supérieur principal du développement durable, November 2026',U['fo-eco'])
s('PT-DGRM-8','DGRM, notice of a competition for 8 inspectors of fisheries, March 2023',U['fo-dg'])
s('PT-DL50','Decree-Law 50/2025, supplement for the career of fisheries inspection',U['fo-dl'])
s('ES-BOE-PESCA','Spanish State, competition for fisheries inspectors, BOE-A-2025-23925, November 2025',U['fo-b1'])
s('IN-KPSC-FO','Kerala Public Service Commission, Fisheries Officer, category 416/2025',U['fo-ker'])
s('ID-KKP-3','Indonesia, ministry of marine affairs and fisheries, regulation 3/2026 on posts and their classes',U['fo-id'])
s('US-MS-LEO1','Mississippi Department of Marine Resources, Law Enforcement Officer I, May 2026',U['fo-ms1'])
s('US-MS-LEO2','Mississippi Department of Marine Resources, Law Enforcement Officer II, July 2026',U['fo-ms2'])
s('NL-RVO-CTRL','RVO, checks and enforcement in sea and coastal fishing, 2026',U['fo-rvo2'])
s('NL-RVO-VERORD','RVO, the European control regulation for fishing, 2026',U['fo-rvo'])
s('US-ONET-3031','O*NET OnLine, 33-3031.00, fish and game wardens, details',U['on-fish'])
r('uk-job','England, inshore fisheries and conservation officer, Lowestoft, 2026: enforcement ashore and at sea, investigations and case files; crew on the authority\'s vessels, boarding, watchkeeping; intelligence on offences; contact with fishing industry and communities; surveys; upkeep of vessels and vehicles; Lincolnshire, Norfolk and Suffolk','list','text','UK-EIFCA-IFCO')
r('uk-pay','England, the same: 35,042 to 38,068 a year with a supplement of 7.5 % for early mornings, evenings, weekends and occasional work offshore; 37 hours a week; permanent','35042; 38068; 7.5; 37','GBP a year; %; hours','UK-EIFCA-IFCO')
r('uk-req','England, the same: English and mathematics at GCSE level, driving licence, medical certificate for seafarers (ENG1 or ML5), able to become a warranted enforcement officer, security check; welcome: enforcement, fisheries law, boat handling','list','text','UK-EIFCA-IFCO')
r('uk-sen','England, senior officer (marine), King\'s Lynn, 2026: 43,835 to 48,473 with the same supplement; lead skipper of a patrol vessel, head of a small team; commercially endorsed RYA Yachtmaster or equivalent','43835; 48473','GBP a year','UK-EIFCA-SEN')
r('uk-case','England, the same, duties: secure evidence, interview witnesses and suspects, prepare the case file, give evidence in court; navigation and passage plans; research equipment such as trawl and dredge; intelligence; everything recorded','list','text','UK-EIFCA-JD')
r('uk-sci','England, North Western IFCA, science officer, 2026: 34,811 to 40,444; surveys between the tides and at sea, stock assessment, maps, rules for fishing and protected areas; helps with enforcement; one of ten such authorities in England','34811; 40444; 10','GBP a year; authorities','UK-NWIFCA')
r('fr-job','France, syndic des gens de mer, navigation and safety, Boulogne-sur-Mer, 2026: safety at sea and policing; checks on fishing and on the use of the coast; rules of navigation; rescue of people and goods; advice to professionals and users; at sea and ashore, by day or night; uniform; a weapon possible after training','list','text','FR-DDTM62')
r('fr-req','France, the same: without a competition: file and interview; good physical condition, able to go to sea, a yearly medical check; 1 post','1','post','FR-DDTM62')
r('fr-tech','France, technicien supérieur principal du développement durable, the higher corps: competition with two years of higher education, written tests in February 2027, oral from May; 10 to 14 weeks of paid training; at least 2,020 a month net; first post about three years; promotion to chief technician or engineer','2; 10-14; 2020; 3','years; weeks; EUR a month net','FR-ECO-TSPDD')
r('pt-job','Portugal, fisheries inspector: inspections, control, watching, patrols and audits of commercial and leisure fishing, sea farms, imports and exports, processing and trade, gear, vessels and transport by land, sea or air; opens the case files','list','text','PT-DGRM-8')
r('pt-req','Portugal, the same: degree; 6 of the 8 posts for biology, computing, mathematics, electronics, law, genetics or veterinary medicine, 2 for marine engineering or shipbuilding; spoken and written English, able to swim, fit for work on ships, driving licence; over 18; graduates begin at the third position of the career','8; 6; 2; 3','posts; position','PT-DGRM-8')
r('pt-scale','Portugal, inspector of fisheries, 2026, positions 1 to 5 of 14: 1,499.15; 1,709.68; 1,920.20; 2,137.05; 2,353.90 a month, 14 payments','1920.20; 2137.05','EUR a month','DGAEP-SRAP')
r('pt-sup','Portugal: supplement for risk and hardship since 2025: 125 a month from January 2026 and a part that depends on base pay; the law names boarding between vessels on the high sea, descents from aircraft, and cold stores below zero','125','EUR a month','PT-DL50')
r('es-comp','Spain, fisheries inspectors of the ministry, November 2025: competition for a scale with 65 open posts, one of its programmes is fisheries inspection; three-year or full degree; driving licence; tests: 50 metres of swimming in a minute at most and two runs, with a medical certificate; three topics in writing in four hours; a practical case in two hours; course of at most three months with English','65; 50; 4; 2; 3','posts; metres; hours; months','ES-BOE-PESCA')
r('es-sum','Spain, calculation from metr:es-sum: base pay A2 1,199.52 x 12 + 874.83 x 2 = 16,143.90; post level 20, 550.01 x 14 = 7,700.14; together 23,844.04; each three years 585.96: 24,430.00 with one, 25,601.92 with three; the supplement of the post itself is not included','23844.04; 24430.00; 25601.92','EUR a year','ES-BOE-16285')
r('in-post','India, Kerala, Fisheries Officer, notice of 2025: 35,600 to 75,400 a month; age 18 to 36; bachelor\'s or master\'s degree in fisheries, marine biology, aquaculture, zoology and related fields; two years of probation with an accounts test and the training course of the fisheries department','35600; 75400; 18-36; 2','INR a month; years','IN-KPSC-FO')
r('in-yr','Calculation from fisho:in-post: 35,600 raised by 3 % for each year, as in the central pay matrix','37768; 38901; 41270; 47844','INR a month','IN-KPSC-FO')
r('id-class','Indonesia, fisheries ministry, 2026: fisheries inspector (pengawas perikanan) in four grades for graduates, classes 8, 10, 12 and 14, and assistant inspectors in classes 5 to 8','5-14','class','ID-KKP-3')
r('us-ms1','United States, Mississippi, marine law enforcement officer I, 2026: 45,000 to 46,700 a year; patrols by boat or vehicle on coast, marsh and sea; commercial and leisure catches, processing, transport, sale, hygiene of seafood, litter, boat safety; 10 to 12 hours a day in cycles of 28 days, nights, weekends and holidays; at least 21 years old; police academy within 12 months; familiar with the seafood business','45000; 46700; 10-12; 28; 21; 12','USD a year; hours; days; years; months','US-MS-LEO1')
r('us-ms2','United States, the same, officer II (corporal): 49,000; one to two years of experience in law enforcement','49000; 1-2','USD a year; years','US-MS-LEO2')
r('us-tasks','United States, fish and game wardens: patrol by car, boat, aircraft, horse or on foot; investigate; warnings, fines, arrests; seize gear; what happens to illegal fish or game; evidence for the courts; search and rescue; talks in schools and clubs; licences; counts of fish and wildlife; drones','list','text','US-ONET-3031')
r('us-ctx','United States, wardens: in a vehicle every day 93 %, conflicts every day 54 %, decisions every day 70 %, small cuts, bites or stings at least weekly 53 %; a week of 40 hours 81 %; 6,200 at work in 2025','93; 54; 70; 53; 81; 6200','%; persons','US-ONET-3031')
r('us-edu','United States, wardens: some posts ask for a bachelor\'s degree, others for a high-school diploma or a certificate after it','list','text','US-ONET-3031')
r('nl-ctrl','Netherlands, sea and coastal fishing: inspectors of the food authority (NVWA) and the Wadden unit check on the spot, on board too; permits can be withdrawn; up to 12 penalty points at one inspection, the same in the whole European Union: 7 for fishing without a valid licence; illegal nets have to be removed or are removed at the owner\'s cost; from 2027 fines without a judge','12; 7','points','NL-RVO-CTRL')
r('nl-new','European Union: control regulation in force since January 2024; from 2026 a common list of serious offences, more data in the electronic logbook, sea anglers register certain catches in an app','2024; 2026','years','NL-RVO-VERORD')
r('nl-digi','Netherlands: catch data are checked by computer all the time','rule','text','NL-RVO-CTRL')
four(c,'fr',(1897.35,1897.35,1944,2171),'month',12,2026,'EEEE',('minw:fr-smic emd:fr-grid',)*2+('emd:fr-grid',)*2,'Technicians of the environment ministry; second grade of category B, index pay without bonuses.',('minimum wage replaces a lower step','minimum wage replaces a lower step','step 4 assumed','step 7 assumed'),desc=('second grade of category B, first steps below the legal minimum, which replaces them (minw:fr-smic)','the same','step 4 (emd:fr-grid), the scale of another corps of the same grade','step 7 (emd:fr-grid), the same'),src='FR-ECO-TSPDD',unit='EUR a month')
four(c,'nl',(3333.81,(3496.31,3579.02),3741.48,4457.77),'month',12,2026,'EEEE','scipay:nl-rijk','No pay of fisheries inspectors read; central government, 36 hours a week.','scale 8 assumed',desc='scale 8 of the central government (scipay:nl-rijk), one step a year, assumed for an inspector',src='NL-RVO-CTRL',unit='EUR a month')
four(c,'es',(23844.04,24430,24430,25601.92),'year','',2026,'EEEE','fisho:es-sum metr:es-sum','Degree posts of group A2 of the state, to which the inspectors belong; the supplement of the post is not included.',('level 20 assumed','level 20 with one seniority supplement','level 20 with one seniority supplement','level 20 with three seniority supplements'),desc=('base pay A2 and post level 20 (fisho:es-sum), level assumed','the same with one seniority supplement','the same with one seniority supplement','the same with three'),src='ES-BOE-16285',unit='EUR a year')
four(c,'pt',(1920.20,1920.20,1920.20,2137.05),'month',14,2026,'SSEE','fisho:pt-scale','Special career of fisheries inspection; graduates begin at the third position. A supplement of at least 125 a month is extra.',('','','third position kept','fourth position assumed'),desc=('','','third position of the career (fisho:pt-scale), kept','fourth position, assumed by the tenth year'),src='DGAEP-SRAP',unit='EUR a month')
four(c,'br',((9011,9736),(9686.60,10851),(10514,11360),(12288.40,13277)),'month',13,2026,'EEEE','scipay:br-ambns','Federal environment agencies, analyst with a degree, by performance points.','degree post of the environment agencies assumed',desc='analyst of the federal environment agencies (scipay:br-ambns), assumed for an officer who controls fishing',src='MGI-T91',unit='BRL a month')
four(c,'in',(35600,(37768,38901),41270,47844),'month',12,2025,'SEEE',('fisho:in-post','fisho:in-yr','fisho:in-yr','fisho:in-yr'),'Fisheries Officer of Kerala, start of the scale, basic pay.',('','3 % a year assumed','3 % a year assumed','3 % a year assumed'),desc=('','start of the scale of Kerala with 3 % a year (fisho:in-yr)','the same','the same'),src='IN-KPSC-FO',unit='INR a month')
four(c,'id',(2785700,(2873500,2964000),3089300,(3390500,3533900)),'month',12,2024,'SSEE','scipay:id-pns3 fisho:id-class','Civil service, fisheries inspector with a degree, basic pay; allowances are extra.',('','','grade III/b assumed','grades III/b to III/c assumed'),desc=('','','civil-service pay, grade III/b after four years (scipay:id-pns3), assumed','grades III/b to III/c after ten years, assumed'),src='ID-BKN-PP5',unit='IDR a month')
sa(c,'6','for an inspector with a diploma or a degree')
four(c,'us',((45000,46700),49000,(50990,74060),74060),'year','',2026,'SSEE',('fisho:us-ms1','fisho:us-ms2','scipay:us-333031','scipay:us-333031'),'Marine officers of Mississippi, 2026; then the national pay survey of fish and game wardens, May 2025.',('','','lowest tenth to median of wardens','median of wardens'),desc=('','','10th percentile to median of fish and game wardens (scipay:us-333031), assumed','median of fish and game wardens, assumed'),src='US-MNM',unit='USD a year')
four(c,'uk',(35042,(35042,38068),38068,(43835,48473)),'year','',2026,'SSEE',('fisho:uk-pay','fisho:uk-pay','fisho:uk-pay','fisho:uk-sen'),'Inshore fisheries authority of eastern England, with a supplement of 7.5 % for unsocial hours.',('','','top of the published range assumed','promotion to senior officer assumed'),desc=('','','top of the published range (fisho:uk-pay), assumed','senior officer of the same authority (fisho:uk-sen), promotion assumed'),src='UK-EIFCA-SEN',unit='GBP a year')
d=dict(slug=S,title='Fisheries officer',no=86,prefix=p,codes='O*NET-SOC 33-3031.00; ISCO-08 3359, 2132; SOC 2020 3581; ROME K1704; CBO 2140-10',art='a fisheries officer',plural='fisheries officers',
img='fisheries-officer-gauge',cap='Eight centimetres between the knots, or not?',
glance=[('The job','Checks boats, nets, catches and landings, and brings offences before the authorities.','fisho:uk-job, fisho:pt-job'),
('Route in','Competition or application to a public service; a degree in Spain, Portugal and India.','fisho:es-comp, fisho:pt-req, fisho:in-post, fisho:uk-req'),
('Licence','Appointment as an officer of the state; a medical certificate for work at sea.','fisho:uk-req, fisho:fr-req, fisho:pt-req'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 a week in England, early and late; 10 to 12 a day in Mississippi.','fisho:uk-pay, fisho:us-ms1'),
('Employers','Ministries, fisheries authorities, coastal services, environment agencies.','fisho:uk-sci, fisho:fr-job, fisho:id-class')],
job=[("How big is the mesh? How many boxes stand in the hold, and what does the logbook say? Fish that swim across borders are managed by rules, and somebody has to go on board and see whether the rules are kept.",'fisho:pt-job, fisho:nl-ctrl, fisho:nl-new'),
('At sea.',"The patrol boat comes alongside and the officers climb over. In Portugal the law itself calls this a dangerous manoeuvre, and pays for it.",'fisho:uk-job, fisho:pt-sup'),
('In port.',"Landings, lorries, cold stores, processors, importers and exporters are inspected as well. A fish can be followed from the net to the shop.",'fisho:pt-job, fisho:pt-sup'),
('On the screen.',"Catches are reported electronically, and in the Netherlands the figures are checked by computer without a pause.",'fisho:nl-digi, fisho:nl-new'),
('Gear.',"Nets, pots, dredges: type, size, place. Illegal nets have to go, if need be at the owner's cost.",'fisho:pt-job, fisho:nl-ctrl'),
('When something is wrong.',"Advice, a warning, or a case. The officer secures the evidence, interviews witnesses and suspects, writes the file and may have to repeat it all in court.",'fisho:uk-case, fisho:us-tasks'),
('Points.',"Skippers in the European Union collect penalty points. Fishing without a valid licence costs seven, and twelve is the most for one inspection.",'fisho:nl-ctrl'),
('Fines.',"A Dutch skipper can lose the permit. From 2027 the inspectors' authority may also fine without going to a judge.",'fisho:nl-ctrl'),
('Leisure fishing.',"Anglers too. Since 2026 sea anglers in the European Union have to register certain catches in an app.",'fisho:nl-new, fisho:pt-job'),
('Counting.',"Officers help with surveys, tow small trawls for science and count what is in them. The figures help to assess the stocks.",'fisho:uk-job, fisho:uk-case, fisho:uk-sci'),
('Talking.',"Good contact with the fishing industry and the villages on the coast stands in the English job description. American wardens also speak in schools and clubs.",'fisho:uk-job, fisho:us-tasks'),
('Helping.',"Search and rescue belong to the job of American wardens, and French coastal officers take part in saving people and boats.",'fisho:fr-job, fisho:us-tasks'),
('Development work.',"In Kerala the officer belongs to the fisheries department of the state. The department trains its own people: a staff course and an accounts test, within two years of probation.",'fisho:in-post')],
people='42/80/62, 50/88/70, 28/72/50, 36/72/54, 18/52/34',reason=(103,12,105,12),why='law, evidence and seamanship; near the park ranger and the nature conservation officer',
day=[('4.50.',"Harbour, dark. Engine warm. Three of us and a thermos.",'fisho:uk-job'),
('6.35.',"First boat. ``Morning. Permission to come aboard?'' A hand, a jump, wet boots.",'fisho:uk-job'),
('6.50.',"Gauge into the mesh. Fits. Next one. Fits.",'fisho:pt-job'),
('7.10.',"The hold. Twenty-two boxes of sole. Logbook: twenty-two. The skipper grins. Not our first meeting.",'fisho:pt-job, fisho:nl-new'),
('9.40.',"Pots without a tag, a long string of them. Hauled, photographed, position noted. Two lobsters go back.",'fisho:uk-case, fisho:us-tasks'),
('12.30.',"Ashore. Soup, dry socks. The buyer's receipts against the landing notes. One of them is a day out.",'fisho:pt-job'),
('14.45.',"Statement. Date, time, wind, what was said. Exactly what was said.",'fisho:uk-case'),
('16.00.',"School visit. ``Did you ever arrest a pirate?'' No. A canoeist, once.",'fisho:us-tasks')],
routes=[("The post is almost always a public one, so there is a competition, a notice or an application with a closing date. What is asked varies more than the work itself.",'fisho:es-comp, fisho:in-post, fisho:uk-req, fisho:fr-req'),
('Without a degree.',"Eastern England asks for good school English and mathematics, a driving licence and a medical certificate for seafarers. The rest is taught, up to the officer's warrant.",'fisho:uk-req'),
('France.',"Boulogne recruited a coastal officer in 2026 without a competition: a file, an interview, a check of the health. The higher corps wants two years of study and a competition.",'fisho:fr-req, fisho:fr-tech'),
('With a degree.',"Portugal took biologists and vets, but also lawyers, computer scientists and marine engineers.",'fisho:pt-req'),
('Swimming.',"In Spain 50 metres in a minute at most, then two runs. After that come three essays in four hours, a practical case and a course of up to three months.",'fisho:es-comp'),
('What has to be learned.',"The Spanish programme starts with the ship and how to calculate what fits into its hold. Then come frozen fish, sea charts and radar, winds and currents, fish stocks, safety and the law of the sea.",'fisho:es-syl'),
('Fisheries science.',"Kerala wants a degree in fisheries, aquaculture, marine biology or zoology, from candidates of 18 to 36.",'fisho:in-post'),
('Police academy.',"In Mississippi the officers are police. They must be 21 and finish the academy within a year.",'fisho:us-ms1'),
('From the boat.',"Experience on the water helps. Boat handling is welcome in England, and a new officer in Mississippi should know the seafood business well.",'fisho:uk-req, fisho:us-ms1'),
('Languages.',"English is a condition in Portugal, and the Spanish course cannot be passed without it.",'fisho:pt-req, fisho:es-comp')],
fig1=routes(['Secondary\\\\ school','Degree','Work at sea\\\\ or ashore','Competition,\\\\ training','Fisheries\\\\ officer','Skipper or\\\\ case officer','Head of a\\\\ district']),
fig1led='fisho:uk-req, fisho:es-comp, fisho:uk-sen',fig1cap='Usual routes to the post of fisheries officer.',
rt=dict(fr=("recruitment by file and interview; competition for technicians",'10 to 14 weeks of training','school; two years of study for technicians','fisho:fr-req, fisho:fr-tech'),
nl=("application to the food authority or the Wadden unit",'none found','none found','fisho:nl-ctrl'),
es=("competition for fisheries inspectors",'up to 3 months of course','degree, driving licence','fisho:es-comp'),
pt=("competition for the career of inspector",'after a degree of 3 years','degree, English, swimming','fisho:pt-req'),
br=("degree, then a public competition",'4 to 5 years','degree','scipay:br-ambns'),
**{'in':("degree in fisheries science, then the state competition",'4 years, 2 of probation','degree, age 18 to 36','fisho:in-post')},
id=("degree in fisheries, then the civil-service test",'4 years','diploma or degree','fisho:id-class'),
sa=("diploma or degree, then the civil service",'2 to 4 years','secondary school','scipay:sa-g6'),
us=("police academy after recruitment",'within 12 months','21 years old; diploma or degree','fisho:us-ms1, fisho:us-edu'),
uk=("training on the job to become a warranted officer",'learned at work','GCSE English and mathematics','fisho:uk-req')),
sel=[("Few posts, and they come one by one. England has ten inshore authorities, and all wardens of the United States together, on land and water, are 6,200.",'fisho:uk-sci, fisho:us-ctx'),
('Spain.',"65 open posts in one competition of 2025, shared between the special fields of the ministry. Fisheries inspection is one of them.",'fisho:es-comp'),
('Portugal.',"Eight posts in the last notice we have read, of 2023. It was open to staff who already worked for the state.",'fisho:pt-req, fisho:pt-open'),
('Kerala.',"The list of successful candidates stays valid for one to three years. Posts are offered from it as they fall vacant.",'fisho:in-list'),
('Health.',"In England, France, Portugal and Spain a doctor has to certify that the candidate is fit for the work. In France the check is repeated every year.",'fisho:uk-req, fisho:fr-req, fisho:pt-req, fisho:es-comp'),
('The past.',"English candidates go through a security check.",'fisho:uk-req')],
st=dict(fr=('State training centre in Valenciennes','--','fisho:fr-tech'),
nl=('Food authority and Wadden unit','--','fisho:nl-ctrl'),
es=('Course of the ministry','65 posts, several fields','fisho:es-comp'),
pt=('Universities','8 posts in 2023','fisho:pt-req'),
br=('Universities','--','scipay:br-ambns'),
**{'in':('Fisheries colleges','--','fisho:in-post')},
id=('Fisheries colleges','--','fisho:id-class'),
sa=('Universities','--','scipay:sa-g6'),
us=("State officers' academies",'--','fisho:us-ms1'),
uk=('The ten inshore authorities','--','fisho:uk-sci')),
meas="Pay before tax of officers in public service. Supplements for risk, nights and work at sea are left out where they are paid apart. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('England.',"An inshore officer in Lowestoft was offered \\gbp{35042} to \\gbp{38068} in 2026. The figure contains 7.5 per cent for early mornings, evenings, weekends and occasional work offshore.",'fisho:uk-pay'),
('Senior officers.',"\\gbp{43835} to \\gbp{48473}, with the command of a patrol vessel.",'fisho:uk-sen'),
('Portugal.',"Fisheries inspectors have a career of their own. Graduates begin at the third position with \\eur{1920.20} a month, and a supplement for risk and hardship comes on top: \\eur{125} and a share of base pay.",'fisho:pt-scale, fisho:pt-sup'),
('United States.',"Mississippi pays its marine officers \\usd{45000} to \\usd{46700} at the start and \\usd{49000} after one or two years. The median of all fish and game wardens is \\usd{74060}.",'fisho:us-ms1, fisho:us-ms2, scipay:us-333031'),
('Kerala.',"The scale goes from \\inr{35600} to \\inr{75400} a month.",'fisho:in-post'),
('France.',"The ministry promises technicians at least \\eur{2020} a month after deductions. The table shows index pay alone, before deductions and without bonuses.",'fisho:fr-tech'),
('Indonesia.',"Inspectors with a degree have four grades, from class 8 to class 14. An allowance by class comes on top of the basic pay shown here.",'fisho:id-class'),
('Weak spots.',"For the Netherlands, Brazil and Saudi Arabia we have read no pay for this post, and the general scales stand in. In Spain the supplement of the post is missing.",'scipay:nl-rijk, scipay:br-ambns, scipay:sa-g6, fisho:es-sum')],
cond=[('Weather and hours.',"Early mornings, evenings and weekends are normal, on the English coast with a supplement for them. Nights, weekends and holidays are part of the roster in Mississippi, with days of ten to twelve hours.",'fisho:us-ms1, fisho:uk-pay'),
('Danger.',"The Portuguese law lists it: from one deck to another on the open sea, down from an aircraft on to a vessel, work in cold stores below zero.",'fisho:pt-sup'),
('Conflict.',"More than half of American wardens deal with conflicts every day.",'fisho:us-ctx'),
('Uniform, sometimes armed.',"French coastal officers wear a uniform and may carry a weapon after training. In England the officer has a warrant.",'fisho:fr-job, fisho:uk-req'),
('Paper.',"Everything is written down, from the passage plan to the last statement. The record has to stand up in court.",'fisho:uk-case'),
('On the road.',"The officer in Lowestoft works along the coast of three counties, Lincolnshire, Norfolk and Suffolk.",'fisho:uk-job'),
('Knocks and cuts.',"Half of the wardens have small cuts, bites or stings at least once a week.",'fisho:us-ctx'),
('Driving.',"93 per cent of American wardens are in a vehicle every day.",'fisho:us-ctx')],
fig2=moves(['Officer','Case officer or\\\\ skipper','Senior officer','Head of a\\\\ district'],['Fisheries\\\\ science','Coastguard,\\\\ customs','Nature\\\\ protection','Fisheries\\\\ policy']),
fig2led='fisho:uk-sen, fisho:uk-sci, fisho:fr-tech',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Skipper.',"With a commercial certificate an officer can take command of the patrol boat, and of a small team.",'fisho:uk-sen'),
('Case officer.',"The officer in charge of a case leads it from the first statement to the court.",'fisho:uk-case'),
('Up the ladder.',"Four grades for graduates in Indonesia, fourteen positions in Portugal. In France technicians can become engineers by examination.",'fisho:id-class, fisho:pt-scale, fisho:fr-tech'),
('Science.',"The inshore authorities have science officers as well. They survey shores and stocks, draw maps and help to write the rules. In 2026 one such post in the north-west offered \\gbp{34811} to \\gbp{40444}.",'fisho:uk-sci'),
('Other services.',"French technicians stay about three years in their first post and may then move to another field or region.",'fisho:fr-tech')],
rel=[r"\textbf{Fisher} (\cref{ch:fisher}): on the other side of the logbook.",r"\textbf{Fish farmer} (\cref{ch:fish-farmer}): also inspected.",
r"\textbf{Marine biologist} (\cref{ch:marine-biologist}): counts the fish on which the rules rest.",r"\textbf{Nature conservation officer} (\cref{ch:nature-conservation-officer}): protected areas on land and coast.",
r"\textbf{Park ranger} (\cref{ch:park-ranger}): patrols on land."],
prompt="""A fisheries officer of about thirty, of South Indian appearance, a man in a plain dark waterproof jacket with an inflatable life jacket and boots, stands on the deck of a small fishing boat at first light and holds a flat measuring gauge in the mesh of a green net, a fisher in orange oilskins watching beside him, calm sea behind.
Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo, no badge or insignia.""")
r('pt-open','Portugal, the same notice: open to people who already have a permanent post in the public service','rule','text','PT-DGRM-8')
r('in-list','India, Kerala, the same notice: the ranked list is valid for at least one and at most three years; vacancies are filled from it as they are reported','1; 3','years','IN-KPSC-FO')
r('es-syl','Spain, the same competition, special programme for fisheries inspection: the ship, its owner and captain; volume of holds and tanks, conversion factors for fish products, engine power; handling, chilling and freezing on board; sea charts, radar, satellite positioning; sea bed; winds and currents; stocks and management; safety conventions; registers, ports, customs; law of the sea','list','text','ES-BOE-PESCA')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
