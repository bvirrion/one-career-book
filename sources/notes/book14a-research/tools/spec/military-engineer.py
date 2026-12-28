from offbase import *
slug='military-engineer';pfx='milieng';no=21;title='Military engineer'
caption='Engineers in uniform check the drawing of a bridge on a building site beside a river.'
codes='ISCO-08 0110; O*NET-SOC 55-1019.00; SOC 2020 1161; PCS 334A; CNO-11 0011; CBO 0102-05'
shared="Officers with an engineering degree or in the engineer corps; the soldiers of the corps are in combat-engineer. Pay counts from the first post as an officer. Shared rows: study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`)."
refused="army.mil, usace.army.mil (403); home.army.mil (certificate error); tniad.mil.id (robots.txt closed to this reader); joinindianarmy.nic.in, mod.gov.sa (no answer); defense.gouv.fr (empty page); reclutamiento.defensa.gob.es (robots.txt closed)."
W='https://werkenbijdefensie.nl/vacatures/militaire-vacatures/'
sources=[
('FR-SENG-INF','Armée de Terre, job page, officier sous contrat infrastructures','https://www.sengager.fr/tous-nos-postes/specialiste-genie-des-infrastructures-horizontales-et-verticales'),
('FR-SENG-6RG','Armée de Terre, the 6e régiment du génie','https://www.sengager.fr/tous-nos-regiments/6e-regiment-du-genie'),
('FR-GENIE-ECO','École du génie, courses','https://www.terre.defense.gouv.fr/ecole-du-genie/lecole/formations-lecole-du-genie'),
('FR-ENSTA-IETA','ENSTA, training of IETA students with military status','https://www.ensta.fr/en/programs/engineers/msc-engineering-defense-and-security/training-ieta-students-military-status'),
('NL-WBD-GEN','Defensie, vacancy Officier Genie (VWO)',W+'officier-genie-vwo-e16141'),
('NL-WBD-TD','Defensie, vacancy Officier Technische Dienst (VWO)',W+'officier-technische-dienst-vwo-e12341'),
('NL-WBD-ELE','Defensie, vacancy Officier Electronic Engineer (VWO)',W+'officier-electronic-engineer-vwo-e12394'),
('ES-BOE-8618','Boletín Oficial del Estado, BOE-A-2026-8618, entry to the engineer corps of the armed forces, April 2026','https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-8618'),
('ES-DEF-CIP','Ministerio de Defensa, Spain, curriculum of the officers of the Cuerpo de Ingenieros Politécnicos, May 2024','https://www.defensa.gob.es/Galerias/ministerio/organigramadocs/subdef/digerem/20240527-Memoria-Justificativa-CURRICULO-EOF-CIPET.pdf'),
('PT-AM-N26','Academia Militar, Portugal, rules of the competition 2026/2027','https://academiamilitar.pt/images/concurso_admissao_2026_-_2027/Normas_do_concurso_AM_26_27_alteracao_25Jun26.pdf'),
('PT-AFA-GUIA','Academia da Força Aérea, Portugal, guide for candidates','https://www.academiafa.edu.pt/paginas/352academiafa/ficheiros/Guia%20de%20Apoio%20ao%20Candidato%20-%20Vers%C3%A3o%20Alunos.pdf'),
('BR-IME-MAN','Instituto Militar de Engenharia, manual for candidates 2026','https://vestibular.ime.eb.br/documentos/Manual_do_Candidato_-_2026.pdf'),
('BR-IME-CFG','Instituto Militar de Engenharia, training courses for officers','https://vestibular.ime.eb.br/cfg/'),
('BR-IME-CFO','Instituto Militar de Engenharia, notice of the course for graduates, 2026','https://www.ime.eb.mil.br/images/arquivos/admissao/cfrm/2026-2027/CFORM%202026.pdf'),
('IN-PIB-TES','Press Information Bureau, India, Technical Entry Scheme course 37 at the College of Military Engineering','https://pib.gov.in/PressReleaseIframePage.aspx?PRID=1726479'),
('IN-PIB-TGC','Press Information Bureau, India, passing out parade of the Indian Military Academy, 13 June 2026','https://www.pib.gov.in/PressReleasePage.aspx?PRID=2272392&reg=48&lang=1'),
('US-ARMY-12A','U.S. Army, job page, Engineer Officer','https://www.goarmy.com/careers-and-jobs/career-match/mechanics-engineering/design-develop/12a-engineer-officer.html'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','UK-AFPRB26','IN-UPSC-NDA27','NL-AMB-DEF',
]
rows=[
('fr-inf','France, army, officer on contract for infrastructure: expert for building works in a specialised staff, the operations office of an engineer regiment or a design office; military training at Saint-Cyr Coëtquidan, then the engineer school in Angers; first posts at Besançon, Castelsarrasin or Istres; at least five years; 45 days of leave','5; 45','years; days','FR-SENG-INF'),
('fr-pay','France, army, officer on contract for infrastructure: 2,618 euros gross a month after the first year in the regiment, single, without bonuses; up to 2.5 times on operations abroad; 2,618 x 12 = 31,416','2618; 2.5; 31416','EUR a month; times; EUR a year','FR-SENG-INF'),
('fr-6rg','France, 6e régiment du génie, Angers: 1,200 people; officers on contract with at least three years of study','1200; 3','people; years','FR-SENG-6RG'),
('fr-school','France, engineer school in Angers: officers learn to lead a section','text','text','FR-GENIE-ECO'),
('fr-ieta','France, armament engineers with military status: definition and management of equipment programmes, evaluation and testing, link between the forces and industry; 40 sites, 19 centres of expertise and testing, more than 10,000 employees in the agency; temporary posts in industry or other ministries','40; 19; 10000','sites; centres; employees','FR-ENSTA-IETA'),
('fr-ieta2','France, armament engineers: contract of 12 years, four of study and at least eight of service; one year in the forces first (one week, three weeks and ten months), then three years of engineering at Brest and elsewhere; about 1,560 euros a month at first, 1,950 in the last year of study, 2,030 in the first post (amounts of October 2023); French nationality','12; 4; 8; 10; 3; 1560; 1950; 2030','years; months; EUR a month','FR-ENSTA-IETA'),
('nl-gen','Netherlands, officer of the engineers: leads about 40 soldiers who build bridges, airfields, shelters and camps, drill wells in dry areas, clear mines and protect troops from dangerous substances; bachelor in Breda, then technical course in Vught; platoon commander in Wezep, Oirschot or Schaarsbergen; 4,200 to 5,600 euros a month advertised','40; 4200; 5600','soldiers; EUR a month','NL-WBD-GEN'),
('nl-ship','Netherlands, navy, technical officer: condition and maintenance of the installations on a ship, leads a team of specialists, advises the command; training of five years and three months with a bachelor of three years; later design, purchase and maintenance of ships on land','5; 3; 3','years; months; years','NL-WBD-TD'),
('nl-elec','Netherlands, air force, electronic engineer officer: leads the maintenance of the electronics of aircraft, helicopters and radar','text','text','NL-WBD-ELE'),
('es-places','Spain 2026, engineer corps, officers: 101 places, 59 of them direct, 42 by promotion; army direct 6 armament, 4 construction, 5 telecommunications and electronics; degrees such as aeronautical, civil, naval or telecommunications engineer, architect, computer engineer; no age limit for the career places, 30 on contract','101; 59; 42; 6; 4; 5; 30','places; age','ES-BOE-8618'),
('es-year','Spain, officers of the engineer corps of the army: course of one year with 63 credits and 14 weeks of military practice; then lieutenant; designs and directs the construction of buildings and equipment, manages test centres and maintenance','1; 63; 14','year; credits; weeks','ES-DEF-CIP'),
('pt-am','Portugal, military academy, engineering group: military, electrical and mechanical engineering; the branch is chosen after the first year by grades; degree after four years, then a master; entrance grade of at least 120 of 200 in physics and chemistry and mathematics; under 22','4; 120; 200; 22','years; points; age','PT-AM-N26'),
('pt-field','Portugal, air force, airfield engineers: studies, projects, building and maintenance of the runways and buildings of the bases, documents for tenders and control of the works; six years','6','years','PT-AFA-GUIA'),
('br-ime','Brazil, military institute of engineering in Rio de Janeiro: five years after secondary school; food, housing, medical care and pay; first lieutenant from the fifth year; captain, major and higher ranks by promotion; whoever leaves within three years pays back the cost','5; 3','years','BR-IME-MAN'),
('br-places','Brazil, military institute of engineering, 2026: 70 places for a military career and 30 for the reserve','70; 30','places','BR-IME-MAN'),
('br-spec','Brazil, military institute of engineering: civil, electronic, communications, electrical, mechanical (weapons or vehicles), materials, chemical, cartographic and computer engineering; age 16 to 22; Brazilians by birth','16; 22','age','BR-IME-CFG'),
('br-grad','Brazil, military institute of engineering, course for graduate engineers, 2026: 30 places, among them 4 for computer engineers and 7 in another field; at most 26 years; first lieutenant during the course','30; 26','places; age','BR-IME-CFO'),
('in-tes','India, College of Military Engineering in Pune, June 2021: 33 cadets of the technical entry became officers, three of them from Bhutan and two from Sri Lanka','33; 3; 2','cadets','IN-PIB-TES'),
('in-tgc','India, June 2026: the 141st technical graduate course finished at the Indian Military Academy','141','course','IN-PIB-TGC'),
('in-tech','India, technical allowance of officers: 3,000 rupees a month (tier I) or 4,500 (tier II); with the lower one and acaapay:in-off-calc: 74,600; 79,800 and 81,600; 85,500; 96,600','3000; 4500; 74600; 79800; 81600; 85500; 96600','INR a month','IN-UPSC-NDA27'),
('us-tasks','United States Army, engineer officer: manages projects such as roads, bridges and bases, disaster relief, rescue of civilians and technology research; develops civil engineering programmes','text','text','US-ARMY-12A'),
('uk-award','Britain, engineer professional recognition awards 2026, paid once: army 1,000 to 3,000 pounds, navy 2,000 or 3,000, air force 2,000 to 5,000','1000; 3000; 2000; 5000','GBP','UK-AFPRB26'),
('nl-ship2','Netherlands, navy, technical officer: 4,200 to 5,600 euros a month advertised','4200; 5600','EUR a month','NL-WBD-TD'),
('fr-prog','France, armament engineers: programmes such as future aircraft carriers, a future combat air system and new submarines','text','text','FR-ENSTA-IETA'),
('br-exam','Brazil, military institute of engineering, examination of 2026: first phase with questions in mathematics, physics and chemistry','text','text','BR-IME-CFG'),
('br-choice','Brazil, military institute of engineering: graduates choose their place of service in the order of their results','text','text','BR-IME-MAN'),
('br-top','Brazil, military engineers: promotion up to general of division','text','text','BR-IME-MAN'),
('sa-gap','Saudi Arabia: no official page on the training or pay of military engineers could be read','none','text','SA-PSAU-GEN'),
('id-gap','Indonesia: the website of the army is closed to automated reading; no page on the training of engineer officers was read','none','text','ID-PP6'),
]
pay=off()
pay['fr']=("Pay the army publishes for the job; then junior officers of all forces, with bonuses, placed on years of service.",[y((31416,),2026,'S','base','milieng:fr-pay')]+[y((v,),2024,'E','total',F,a,a+' of the junior officers','FR-HCECM25') for v,a in [(43058,'lowest tenth'),(52736,'lowest quarter'),(61873,'median')]])
pay['nl']=("Pay in the vacancies; then one step a year as a lieutenant, and captain; the personal budget of 16.33~\\% left out.",[p((4200,5600),2026,'S','milieng:nl-gen airoff:nl-elec'),p((4332.64,4485.72),2026,'S','acaapay:nl-mil-off'),p((4836.12,),2026,'S','acaapay:nl-mil-off'),p((5404.11,5606.50),2026,'E','acaapay:nl-mil-capt','captain, third to fifth step assumed','captain with three to five years in the rank assumed','NL-AMB-DEF')])
pay['br']=("\\loc{Soldo} by rank: first lieutenant from the start, then captain and major; supplements left out.",[pm((9004,),13,2026,'S','base',B+' milieng:br-ime'),pm((9004,),13,2026,'S','base',B+' milieng:br-ime'),pm((9976,),13,2026,'E','base',B,'rank of captain assumed','rank of captain assumed','BR-L15167'),pm((9976,12108),13,2026,'E','base',B,'rank of captain or major assumed','rank of captain or major assumed','BR-L15167')])
IP='milieng:in-tech acaapay:in-off-calc acaapay:in-prom'
pay['in']=("Basic pay with military service pay and the lower technical allowance; dearness allowance left out.",[p(v,2026,'S',IP) for v in [(74600,),(79800,81600),(85500,),(96600,)]])
people=('military engineers','practical and exact, good with numbers and plans; used to deciding with little time and material','38/78/58, 60/89/76, 34/74/54, 31/69/49, 13/48/28',118,12,110,12)
prompt=('military-engineer-bridge-drawing','On a muddy building site beside a wide brown river under a cloudy sky, a woman in her thirties of West African appearance and a man in his late twenties of Latin American appearance, both in plain green work uniforms and white helmets, study a large paper drawing on a wooden table. Behind them a half-finished steel bridge and a crane; a third person of East Asian appearance measures a beam with a tape. Concentrated, friendly faces. No weapons, no lettering, no numbers, no flags, no emblems.')
