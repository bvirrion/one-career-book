from offbase import *
slug='air-force-officer';pfx='airoff';no=20;title='Air force officer'
caption='An officer plans the traffic of a military airfield with two controllers in the tower.'
codes='ISCO-08 0110; O*NET-SOC 55-1019.00; SOC 2020 1161; PCS 334A; CNO-11 0011; CBO 0101-15'
shared="Officers of the ground branches; pilots are in military-pilot. Pay counts from the first post after the training. Shared rows: study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`)."
refused="fab.mil.br, recruitment.raf.mod.uk (403); afcat.cdac.in, ingressonafab.fab.mil.br, mod.gov.sa (no answer); reclutamiento.defensa.gob.es (robots.txt closed)."
A='https://devenir-aviateur.gouv.fr/choisir-votre-metier/tous-nos-domaines-et-metiers/'
W='https://werkenbijdefensie.nl/vacatures/militaire-vacatures/'
sources=[
('FR-AAE-CTA',"Armée de l'Air et de l'Espace, job page, responsable contrôleur aérien",A+'operations-aeriennes/responsable-controleur-aerien'),
('FR-AAE-REN',"Armée de l'Air et de l'Espace, job page, officier renseignement",A+'renseignement/officier-renseignement'),
('FR-AAE-LOG',"Armée de l'Air et de l'Espace, job page, responsable logistique",A+'logistique/responsable-logistique'),
('FR-AAE-PRO',"Armée de l'Air et de l'Espace, profiles",'https://devenir-aviateur.gouv.fr/choisir-votre-metier/les-profils-pour-nous-rejoindre'),
('FR-AAE-SOL',"Armée de l'Air et de l'Espace, pay",'https://devenir-aviateur.gouv.fr/le-salaire-dans-l-armee-de-l-air-et-de-l-espace-grilles-evolution-carrieres'),
('NL-WBD-MET','Defensie, vacancy Officier Meteoroloog (HAVO-WO)',W+'officier-meteoroloog-havo-wo-e12383'),
('NL-WBD-INS','Defensie, vacancy Officier Intelligence & Security (HBO/WO)',W+'officier-intelligence-security-hbowo-e12276'),
('NL-WBD-ELE','Defensie, vacancy Officier Electronic Engineer (VWO)',W+'officier-electronic-engineer-vwo-e12394'),
('ES-DEF-PLAN','Ministerio de Defensa, Spain, study plan of the officers of the air force without a degree','https://www.defensa.gob.es/Galerias/ministerio/organigramadocs/subdef/digerem/plan-estudios-Oficiales-EA-Sin-titulacion-previa.pdf'),
('PT-AFA-V26','Academia da Força Aérea, Portugal, distribution of the places of 2026/2027','https://www.academiafa.edu.pt/paginas/352academiafa/ficheiros/20260923_despacho%20distribui%C3%A7%C3%A3o%20vagas%20QP%202026_CCMA_Anexo%20A.pdf'),
('PT-AFA-GUIA','Academia da Força Aérea, Portugal, guide for candidates','https://www.academiafa.edu.pt/paginas/352academiafa/ficheiros/Guia%20de%20Apoio%20ao%20Candidato%20-%20Vers%C3%A3o%20Alunos.pdf'),
('PT-AFA-ANN','Academia da Força Aérea, Portugal, notice of the competition 2026/2027','https://www.academiafa.edu.pt/paginas/352academiafa/ficheiros/Docs/Aviso%20Abertura%20Concurso%20CCNA2026-27.pdf'),
('BR-MD-AFA25','Ministério da Defesa, Brazil, graduation of the Academia da Força Aérea, 12 December 2025','https://www.gov.br/defesa/pt-br/centrais-de-conteudo/noticias/ministro-jose-mucio-preside-formatura-de-aspirantes-da-forca-aerea'),
('ID-AAU-DIK','Akademi Angkatan Udara, Indonesia, the course of the academy, 12 December 2024','https://aau.ac.id/dirdik-aau-berikan-pembekalan-kepada-taruna-tingkat-i-tekankan-pentingnya-semangat-dan-disiplin/'),
('ID-AAU-W26','Akademi Angkatan Udara, Indonesia, orientation of the cadets of 2026, 7 December 2026','https://aau.ac.id/gubernur-aau-buka-orientasi-taruna-w-2026-siapkan-generasi-perwira-tangguh-dan-profesional/'),
('US-AF-OTS','U.S. Air Force, Officer Training School','https://www.airforce.com/training/military-training/ots'),
('US-AF-AOO','U.S. Air Force, career page, Airfield Operations Officer','https://www.airforce.com/careers/logistics-and-administration/airfield-operations-officer'),
('US-AF-SFO','U.S. Air Force, career page, Security Forces Officer','https://www.airforce.com/careers/law-and-order/security-forces-officer'),
('US-AF-PIL','U.S. Air Force, career page, Pilot','https://www.airforce.com/careers/aviation-and-flight/pilot/pilot'),
('UK-NCS-RAFO','National Careers Service (England), job profile, RAF officer','https://nationalcareers.service.gov.uk/job-profiles/raf-officer'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','UK-AFPRB26','IN-UPSC-NDA27','NL-AMB-DEF',
]
rows=[
('fr-atc','France, officer in charge of air traffic control: organises and supervises the traffic of military aircraft from the towers and radar centres of the bases, authorises take-offs and landings, leads a team; 12 weeks of military training at Salon-de-Provence, then 40 weeks at Mont-de-Marsan','12; 40','weeks','FR-AAE-CTA'),
('fr-intel','France, intelligence officer: analyses information from sensors, takes part in the planning of operations and exercises, directs a team of specialists; 12 air bases and Strasbourg, Rennes and Paris as first posts','12','air bases','FR-AAE-REN'),
('fr-log','France, officer for logistics: stocks, equipment and transport of a base or of a mission abroad; leads a team of civilians, soldiers and contractors; follows the goods with computer tools','text','text','FR-AAE-LOG'),
('fr-entry','France, officers on contract of the ground branches: at least three years of study after the baccalauréat, under 30 at the signature, French nationality; aptitude tests, English test, three fitness tests, interview, medical examination; first contract of five years; 45 days of leave a year','3; 30; 5; 45','years; age; years; days','FR-AAE-CTA'),
('fr-pay','France, pay a month of an officer of the ground branches: aspirant 1,628 euros net; second lieutenant 1,812; lieutenant after one year 2,199 to 2,762; captain after four years as a lieutenant 2,932 to 3,280; gross 2,000 for the aspirant to 3,660 for the captain','1628; 1812; 2199; 2762; 2932; 3280; 2000; 3660','EUR a month','FR-AAE-CTA'),
('fr-pay-calc','France, gross a year: aspirant 2,000 x 12 = 24,000; captain 3,660 x 12 = 43,920; lieutenant 2,199 to 2,762 net x 1.172 (mean of the ratios 2,000/1,628 and 3,660/3,280) x 12 = 30,927 to 38,845; captain at the start 2,932 net x 1.116 x 12 = 39,265','24000; 43920; 30927; 38845; 39265','EUR a year','FR-AAE-CTA'),
('fr-same','France, air and space force: all captains receive the same pay whatever their job; bonuses differ, for example for pilots and air traffic controllers','text','text','FR-AAE-SOL'),
('fr-career','France: from second lieutenant deputy head of a division; captains can follow the general courses of levels 1 and 2, which open expert and leading posts','1; 2','levels','FR-AAE-CTA'),
('nl-met','Netherlands, meteorology officer: forecasts for the pilots of an air base, later forecasts of several days for exercises and operations anywhere in the world; training of 1 year and 5 months: short officers\' course of 5 months, 6 to 7 months in Woensdrecht, 4 months at an air base; 4,200 to 5,600 euros a month advertised','17; 5; 6--7; 4; 4200; 5600','months; EUR a month','NL-WBD-MET'),
('nl-intel','Netherlands, officer for intelligence and security: informs crews before missions and debriefs them afterwards; security officers analyse risks and advise on the protection of people, aircraft and information; posts at Eindhoven, Gilze-Rijen, Leeuwarden, Volkel or Woensdrecht; 4,200 to 5,600 euros a month advertised','4200; 5600','EUR a month','NL-WBD-INS'),
('nl-elec','Netherlands, electronic engineer officer: leads the maintenance of the electronics of helicopters, aircraft and radar systems; also staff manager; bachelor\'s degree of four years at the academy in Breda and a course of some months; 4,200 to 5,600 euros a month advertised','4; 4200; 5600','years; EUR a month','NL-WBD-ELE'),
('es-dca','Spain, officers for air defence and control: five years, the last one with 27 weeks at the school of command and control and 10 weeks at the school for security and defence','5; 27; 10','years; weeks','ES-DEF-PLAN'),
('pt-places','Portugal, air force academy 2026/2027: 43 of 73 places for other branches than pilots: 10 aeronautical engineers, 5 airfield engineers, 12 electrical engineers, 6 doctors, 10 administration','73; 43; 10; 5; 12; 6; 10','places','PT-AFA-V26'),
('pt-adm','Portugal, administration officers: manage the money and supplies of the air force; two or three years at the academy, then at the school of economics and management in Lisbon','2--3','years','PT-AFA-GUIA'),
('pt-eng','Portugal, airfield engineers: six years, the first two or three at the academy, then at the technical university in Lisbon; runways and buildings of the air bases','6; 2--3','years','PT-AFA-GUIA'),
('pt-age','Portugal, admission to the air force academy 2026/2027: Portuguese nationality; under 22 on 31 December 2026','22','age','PT-AFA-ANN'),
('br-ground','Brazil, air force academy, December 2025: 163 graduates, of them 43 supply officers and 27 infantry officers beside 88 pilots','163; 43; 27; 88','graduates','BR-MD-AFA25'),
('id-aau','Indonesia, air force academy: eight semesters (four years), one of them together with the other forces; programmes in aeronautics, electronics, industrial management and defence with cyber and space; applied bachelor\'s degree','8; 4; 1','semesters; years; semester','ID-AAU-DIK'),
('id-269','Indonesia, air force academy: 269 cadets of the first year, December 2026','269','cadets','ID-AAU-W26'),
('us-ots','United States Air Force, Officer Training School: 8.5 weeks in Montgomery, Alabama; a college degree in any subject; aptitude test for officers; health screening; exercise from Monday to Friday; doctors, lawyers and ministers follow a course of five weeks','8.5; 5','weeks','US-AF-OTS'),
('us-field','United States Air Force, airfield operations officer: safe take-off and landing, navigation aids, inspections, contact with air traffic control; age 18 to under 42','18; 42','age','US-AF-AOO'),
('us-sec','United States Air Force, security forces officer: leads the teams that protect bases, people and equipment; emergencies; degree in criminology, sociology or a related subject; posts across the country and abroad','text','text','US-AF-SFO'),
('us-four','United States Air Force: typical commitment of officers other than pilots and navigators: four years','4','years','US-AF-PIL'),
('uk-tasks','Britain, air force officer: catering or logistics services, aircraft ready to take off, watch over cyberspace, secure airfields; ranks from flying officer to air commodore; at a base or in a war zone; evenings, weekends and bank holidays away from home','text','text','UK-NCS-RAFO'),
('uk-entry','Britain, air force officer: five GCSEs and two A levels, over 17.5 years, UK citizen; aptitude test, one day of selection at Cranwell, interview, medical examination; 36,000 to 65,000 pounds','5; 2; 17.5; 36000; 65000','GCSEs; A levels; age; GBP a year','UK-NCS-RAFO'),
('uk-res','Britain, air force reserve: from 18 to 54, at least 27 days a year and a course of two weeks','18; 54; 27; 2','age; days; weeks','UK-NCS-RAFO'),
('in-prob','India, ground duties branch cadets: permanent commission on probation as flying officer for six months after the training','6','months','IN-UPSC-NDA27'),
('us-grade','United States Air Force, Officer Training School: no required grade average or subject; higher grades and degrees in science and technology preferred','text','text','US-AF-OTS'),
('uk-check','Britain, air force officer: medical check, enhanced background checks and security checks','text','text','UK-NCS-RAFO'),
('fr-move','France, air and space force: members accept to move in France or abroad with missions and posts','text','text','FR-AAE-PRO'),
('sa-gap','Saudi Arabia: no official page on the training or pay of air force officers could be read','none','text','SA-PSAU-GEN'),
]
pay=off()
X='airoff:fr-pay airoff:fr-pay-calc'
pay['fr']=("Published pay of the ground branches by rank: aspirant, lieutenant and captain; bonuses for posts and missions left out.",[y((24000,),2026,'S','base',X),y((30927,38845),2026,'E','base',X,'published net pay converted to gross','net pay of a lieutenant converted with the ratio of gross to net on the same page','FR-AAE-CTA'),y((39265,),2026,'E','base',X,'published net pay converted to gross','net pay of a new captain converted with the ratio of gross to net on the same page','FR-AAE-CTA'),y((43920,),2026,'S','base',X)])
pay['nl']=("Pay in the vacancies; then one step a year as a lieutenant, and captain; the personal budget of 16.33~\\% left out.",[p((4200,5600),2026,'S','airoff:nl-intel airoff:nl-elec'),p((4332.64,4485.72),2026,'S','acaapay:nl-mil-off'),p((4836.12,),2026,'S','acaapay:nl-mil-off'),p((5404.11,5606.50),2026,'E','acaapay:nl-mil-capt','captain, third to fifth step assumed','captain with three to five years in the rank assumed','NL-AMB-DEF')])
people=('air force officers','organised and technical, at ease with radar, computers and rules; calm when plans change','36/76/56, 60/89/76, 40/80/60, 32/70/50, 11/45/26',114,12,113,12)
prompt=('air-force-officer-airfield-tower','High in the glass control tower of a military airfield on a grey morning, a man in his early thirties of South American appearance in a plain blue-grey shirt points at a paper plan of the runways on a desk. Beside him a woman of East African appearance wears a headset and looks out over the wet runway, and an older man of East Asian appearance writes notes in front of dim radar screens. Two grey transport aircraft stand far away. Attentive, friendly faces. No weapons, no lettering, no numbers, no flags, no emblems.')
