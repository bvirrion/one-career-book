slug='soldier';pfx='soldie';no=15;title='Soldier'
caption='Soldiers rest beside their packs after a march at a training area.'
codes='ISCO-08 0310; O*NET-SOC 55-3019.00; SOC 2020 3311; PCS 532C; CNO-11 0021; CBO 0212-10'
shared="Pay counts from the end of basic training in the lowest rank. Shared rows: study-14a-pay.md (`acaapay`), study-sciences-pay.md (`scipay`), `bls:military-*`."
refused="army.mod.uk, jobs.army.mod.uk, lagendarmerierecrute.fr (403); reclutamiento.defensa.gob.es, ppid.tniad.mil.id, rekrutmen-tni.mil.id (robots.txt closed); joinindianarmy.nic.in, mod.gov.sa and its recruitment sites (no answer); todaysmilitary.com (no answer); goarmy.com pages on daily life (404); werkenbijdefensie.nl serves no job text without a browser."
sources=[
('UK-NCS-SOLD','National Careers Service (England), job profile, soldier','https://nationalcareers.service.gov.uk/job-profiles/soldier'),
('FR-SENG-DEV','Armée de Terre, sengager.fr, Devenir soldat','https://www.sengager.fr/editos/devenir-soldat'),
('FR-SENG-FAQ','Armée de Terre, sengager.fr, questions and answers','https://www.sengager.fr/editos/faq'),
('FR-SENG-TEST','Armée de Terre, sengager.fr, Réussir ses tests de sélection','https://www.sengager.fr/editos/preparez-vous'),
('FR-SENG-EVOL','Armée de Terre, sengager.fr, Évolution et reconversion','https://www.sengager.fr/editos/evolution-reconversion'),
('NL-LAND-26','Koninklijke Landmacht, magazine Landmacht no. 7, 2026, article on training and exercises','https://www.defensie.nl/magazines/landmacht/2026/editie-7/06_opleiden-in-relatie-tot-oefenen'),
('PT-EX-RC','Exército Português, Regime de contrato e regime de voluntariado','https://www.exercito.pt/pt/junta-te/rc-rv'),
('PT-EX-RCE','Exército Português, Regime de contrato especial','https://www.exercito.pt/pt/junta-te/rce'),
('ID-TNIAD','TNI Angkatan Darat, admission of bintara and tamtama, first wave 2027','https://ad.rekrutmen-tni.mil.id/'),
('US-GOARMY-REQ','U.S. Army, goarmy.com, requirements to join','https://www.goarmy.com/how-to-join/requirements'),
('US-GOARMY-ENL','U.S. Army, goarmy.com, enlisted soldiers','https://www.goarmy.com/careers-and-jobs/find-your-path/enlisted-soldiers'),
('US-GOARMY-AIT','U.S. Army, goarmy.com, advanced individual training','https://www.goarmy.com/careers-and-jobs/job-training/advanced-individual-training'),
('US-GOARMY-FIT','U.S. Army, goarmy.com, fitness requirements','https://www.goarmy.com/how-to-join/requirements/fitness'),
'FR-HCECM25','PT-SRAP','BR-L15167','IN-PIB-DA26','ID-PP6','SA-PSAU-GEN','US-AK-PAY',
]
rows=[
('uk-tasks','Britain, soldier, tasks by unit: service and repair of lorries and other vehicles; refuelling of helicopters; setting up communications links; support of medical, veterinary or administrative services; training exercises, humanitarian and combat operations; work at a base, overseas or in a war zone, outdoors in all weathers','list','text','UK-NCS-SOLD'),
('uk-entry','Britain: 16 to 36 years; no qualifications except for technical roles; assessment of two days with medical and fitness tests; nationality and residence rules; security checks; first engagement of four years, then twelve months of notice','16; 36; 2; 4; 12','years; days; months','UK-NCS-SOLD'),
('uk-app','Britain: apprenticeship of the armed forces at level 2 in the army; reserve for people of 18 to 43 with at least 27 days a year','2; 18; 43; 27','level; years; days','UK-NCS-SOLD'),
('fr-entry','France, soldier: 17.5 to 29 years, with or without a diploma, French nationality, medical fitness; instruction centre with practical, physical and theoretical training and the law of armed conflict; then a regiment for the speciality; housing in the garrison guaranteed up to the rank of caporal-chef','17.5; 29','years','FR-SENG-DEV'),
('fr-spec','France, army: 16 fields with more than 100 specialities, among them infantry, transport and logistics, maintenance, engineering, health, catering, signals; same jobs for women and men; national service of ten months for people of 18 to 25; 51 % of the officers are former soldiers or non-commissioned officers; people of other nationalities can apply to the Foreign Legion','16; 100; 10; 51','fields; specialities; months; %','FR-SENG-FAQ'),
('fr-test','France, selection: 48 hours at a selection centre: tests of reasoning, logic, arithmetic and attention, an English test, a medical examination, sports tests and an interview of about an hour','48; 1','hours','FR-SENG-TEST'),
('fr-move','France: no obligation to move for soldiers; duration of a posting two to six years; help with the change to civilian work from four years of service','2--6; 4','years','FR-SENG-EVOL'),
('nl-bokl','Netherlands, army: basic course of 10 weeks instead of the 18 weeks of the former one; then step by step training in the unit','10; 18','weeks','NL-LAND-26'),
('nl-safe','Netherlands: two soldiers died in exercises in 2025; the safety board asked for a better balance between training and exercises','2','deaths','NL-LAND-26'),
('pt-rc','Portugal: voluntary service of 12 months, contract of two to six years renewed each year; 18 to 24 years with the 9th or 12th school year; applications all year round; soldier after the training, second corporal after the course for corporals, first corporal one year later, cabo-adjunto three years after that','12; 2--6; 18; 24; 1; 3','months; years','PT-EX-RC'),
('pt-rce','Portugal: special contract of four to fourteen years for functions that need longer training','4--14','years','PT-EX-RCE'),
('id-entry','Indonesia, army, soldier (tamtama): men of 17 years and 10 months to 26 years, at least 158 cm, upper secondary school; first engagement of at least ten years; selection and course free of charge','17; 26; 158; 10','years; cm','ID-TNIAD'),
('us-req','United States, army: citizen or permanent resident, minimum score in the entrance test, oldest age 42 on the page of December 2026; waist-to-height ratio below 0.55','42; 0.55','years; ratio','US-GOARMY-REQ'),
('us-rank','United States, army: more than 200 jobs; private first class after 12 months of service; specialist, corporal and sergeant by points; sergeant leads a small team, sergeant first class after more than ten years','200; 12; 10','jobs; months; years','US-GOARMY-ENL'),
('us-ait','United States, army: after basic training a school for the chosen job, of four to 52 weeks, 17 schools','4--52; 17','weeks; schools','US-GOARMY-AIT'),
('us-fit','United States, army: fitness test of five events, among them push-ups for two minutes and a run of two miles; at least 60 points in each event','5; 2; 60','events; miles; points','US-GOARMY-FIT'),
('sa-gap','Saudi Arabia: no official page on the recruitment or pay of soldiers could be read','none','text','SA-PSAU-GEN'),
]
def p(v,yy,k,led,*e): return (v[0],v[-1],'month',12,yy,k,'base',led)+e
def y(v,yy,k,b,led,*e): return (v[0],v[-1],'year','',yy,k,b,led)+e
F='acaapay:fr-hc-calc acaapay:fr-hc-net acaapay:fr-hc-gross'
C='acaapay:es-mil-calc acaapay:es-mil-emp acaapay:es-mil-gen'
pay={
'fr':('Enlisted members of all forces, 2024, placed on years of service; bonuses included, free housing left out.',[y(v,2024,'E','total',F,a,a+' of the enlisted','FR-HCECM25') for v,a in [((24565,),'lowest tenth'),((26974,),'lowest quarter'),((26974,31513),'lowest quarter to median'),((31513,37351),'median to highest quarter')]]),
'nl':("Soldier, one step a year, top of the scale after seven years; no promotion counted; the personal budget of 16.33~\\% left out.",[p(v,2026,'S','acaapay:nl-mil-ranks') for v in [(2922.16,),(3075.23,3138.48),(3266.25,),(3392.74,)]]),
'es':("Soldier in temporary service, with the supplement of the rank; the supplement of the post left out, no promotion counted.",[y((v,),2026,'S','total',C) for v in [20411.36,20411.36,20725.04,21352.40]]),
'pt':("Base pay by rank with the supplement for military conditions: soldier, corporal after two years, \\loc{cabo-adjunto} after five.",[(a,b,'month',14,2026,'S','total','acaapay:pt-nav-calc acaapay:pt-scm acaapay:pt-scm14 acaapay:pt-mil soldie:pt-rc') for a,b in [(1697.47,1697.47),(1764.86,1828.02),(1954.34,1954.34)]]+[(2080.66,2080.66,'month',14,2026,'E','total','acaapay:pt-nav-calc acaapay:pt-scm acaapay:pt-scm14 acaapay:pt-mil soldie:pt-rce','third position of a \\loc{cabo-adjunto} assumed','third pay position of a cabo-adjunto on a special contract assumed','PT-SRAP')]),
'br':("First year of military service, then engaged soldier and corporal; bonuses left out.",[(1177,1177,'month',13,2026,'S','base','acaapay:br-mil-sold'),(1927,1927,'month',13,2026,'S','base','acaapay:br-mil-sold acaapay:br-smy'),(2869,2869,'month',13,2026,'E','base','acaapay:br-mil-sold','corporal assumed','rank of corporal assumed','BR-L15167'),(2869,2869,'month',13,2026,'E','base','acaapay:br-mil-sold','corporal assumed','rank of corporal kept; most leave after eight years at the latest','BR-L15167')]),
'in':("\\loc{Agniveer} in the first four years, 30~\\% of it paid into a fund; then a regular soldier with military service pay and dearness allowance.",[p((30000,),2026,'S','acaapay:in-agni'),p((36500,40000),2026,'S','acaapay:in-agni')]+[p((v,),2026,'E','acaapay:in-reg-calc acaapay:in-msp acaapay:in-da scipay:in-l3',a,a+', with allowances of 5,200 rupees and 63 per cent','IN-PIB-DA26') for v,a in [(43847,'first cell of level 3 assumed'),(49552,'sixth cell of level 3 assumed')]]),
'id':("Basic pay by rank; allowances left out.",[p((1775000,),2024,'S','acaapay:id-mil'),p((1830900,1888200),2024,'S','acaapay:id-mil'),p((1947800,),2024,'E','acaapay:id-mil','second rank assumed','second rank with 4 years assumed','ID-PP6'),p((2204800,),2024,'E','acaapay:id-mil','third rank assumed','third rank with 10 years assumed','ID-PP6')]),
'sa':("General civil-service scale, assumed: no scale of the armed forces could be read; allowances left out.",[p(v,2025,'E','scipay:sa-g3','civil-service grade 3 assumed','grade 3 of the general scale assumed, step '+st,'SA-PSAU-GEN') for v,st in [((3945,),'1'),((4325,4515),'3 to 4'),((4895,),'6'),((5845,),'11')]]),
'us':("Basic pay by rank and years; housing, food and bonuses left out.",[p((2407.20,),2026,'S','acaapay:us-enl'),p((3015.00,3198.00),2026,'S','acaapay:us-enl soldie:us-rank'),p((3658.50,),2026,'E','acaapay:us-enl','rank E-4 assumed','rank E-4 with more than four years assumed','US-AK-PAY'),p((4395.30,),2026,'E','acaapay:us-enl','rank E-5 assumed','rank E-5 (sergeant) with more than ten years assumed','US-AK-PAY')]),
'uk':("Private, with the addition of 14.5~\\% for military life; one step a year to the top of the scale, no promotion counted.",[y(v,2026,'S','total','acaapay:uk-or') for v in [(27282,),(28001,29764),(31245,),(33823,)]]),
}
people=('soldiers','people who like physical work in a group and accept orders; practical, sociable, able to stand discomfort','20/58/38, 38/75/57, 44/82/64, 26/64/45, 18/56/37',99,13,98,13)
prompt=('soldier-march-rest','At the edge of a heath in pale autumn light, five soldiers in plain green field clothing without badges sit on their packs after a march: a young woman of East African appearance drinks from a bottle, a man in his twenties of South American appearance unlaces a boot, two others share bread and laugh, and an older man of Northern European appearance studies a folded map. Mud on the boots, mist over birch trees behind them. Tired, friendly faces. No weapons, no lettering, no flags, no emblems.')
