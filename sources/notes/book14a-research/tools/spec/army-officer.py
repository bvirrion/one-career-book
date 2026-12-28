from offbase import *
slug='army-officer';pfx='armyoff';no=16;title='Army officer'
caption='A lieutenant goes through the plan of an exercise with a sergeant and two corporals.'
codes='ISCO-08 0110; O*NET-SOC 55-1019.00; SOC 2020 1161; PCS 334A; CNO-11 0011; CBO 0102-05'
shared="Pay counts from the commission as second lieutenant or lieutenant, after the academy. Shared rows: study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`)."
refused="army.mod.uk, jobs.army.mod.uk, st-cyr.terre.defense.gouv.fr (403); reclutamiento.defensa.gob.es (robots.txt closed); espcex.eb.mil.br, joinindianarmy.nic.in, mod.gov.sa (no answer); Akmil publishes only the conditions of 2021."
sources=[
('UK-NCS-AOFF','National Careers Service (England), job profile, army officer','https://nationalcareers.service.gov.uk/job-profiles/army-officer'),
('UK-GOV-RMAS','UK Government, news on graduates of the Royal Military Academy Sandhurst','https://www.gov.uk/government/news/kosovo-security-force-officer-wins-overseas-award'),
('UK-GOV-RMASR','UK Government, Army Reserve cadets graduate from new Sandhurst course','https://www.gov.uk/government/news/army-reserve-cadets-graduate-from-new-sandhurst-course'),
('FR-SENG-DEV','Armée de Terre, sengager.fr, Devenir soldat (soldiers, non-commissioned officers and officers)','https://www.sengager.fr/editos/devenir-soldat'),
('FR-SENG-OSC','Armée de Terre, sengager.fr, officier sous contrat logistique et transport','https://www.sengager.fr/tous-nos-postes/officier-sous-contrat-dencadrement-logistique-transports'),
('FR-SENG-FAQ','Armée de Terre, sengager.fr, questions and answers','https://www.sengager.fr/editos/faq'),
('FR-SENG-EVOL','Armée de Terre, sengager.fr, Évolution et reconversion','https://www.sengager.fr/editos/evolution-reconversion'),
('PT-AM-FAQ','Academia Militar, questions on the admission','https://academiamilitar.pt/admissao/perguntas-frequentes.html'),
('PT-AM-ADM','Academia Militar, admission for 2026/2027','https://academiamilitar.pt/admissao/concurso-de-admissao-ano-letivo-2026-2027.html'),
('PT-AM-MI','Academia Militar, integrated master\'s courses','https://academiamilitar.pt/ensino/mestrados-integrados.html'),
('PT-AM-WHY','Academia Militar, Porquê escolher a Academia Militar','https://academiamilitar.pt/admissao/porque-escolher-a-academia-militar.html'),
('BR-MD-AMAN','Ministério da Defesa, graduation at the Academia Militar das Agulhas Negras, 30 November 2026','https://www.gov.br/defesa/pt-br/centrais-de-conteudo/noticias/ministro-jose-mucio-preside-cerimonia-de-formatura-de-aspirantes-da-aman'),
('ID-AKMIL-REG','Akademi Militer, conditions of admission for cadets (year 2021)','https://www.akmil.ac.id/pendaftaran-taruna-taruni-akmil'),
('ID-AKMIL-713','Akademi Militer, opening of the first year, 1 December 2025','https://www.akmil.ac.id/berita/gubernur-akmil-buka-pendidikan-713-taruna-tingkat-i-pratar.html'),
('US-GOARMY-OFF','U.S. Army, goarmy.com, army officers','https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers'),
('US-GOARMY-REQ','U.S. Army, goarmy.com, requirements to join','https://www.goarmy.com/how-to-join/requirements'),
('US-GOARMY-OCS','U.S. Army, goarmy.com, Officer Candidate School','https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/ocs'),
('US-GOARMY-WP','U.S. Army, goarmy.com, U.S. Military Academy at West Point','https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/military-academy'),
('US-GOARMY-ROTC','U.S. Army, goarmy.com, Reserve Officers\' Training Corps','https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','UK-AFPRB26','IN-UPSC-CDS27','NL-AMB-DEF',
]
rows=[
('uk-tasks','Britain, army officer, tasks by unit: command of soldiers on operations; care as doctor, nurse, dentist or veterinary officer; supplies for disaster relief and deployments; engineering projects from camps to bridges; planning; guidance for soldiers and families; at a base, overseas or in a war zone, outdoors in all weathers; physically and emotionally demanding; leadership and motivation of soldiers','list','text','UK-NCS-AOFF'),
('uk-entry','Britain: 17 years and 9 months to 28 years and 11 months; at least two A levels and GCSEs with English and mathematics; a degree is usual but not needed; assessment in two parts with medical and fitness tests; then Sandhurst; first engagement usually 12 years, but leaving is possible after three years','17.75; 28.9; 2; 12; 3','years; A levels','UK-NCS-AOFF'),
('uk-rmas','Britain: commissioning course of 44 weeks at Sandhurst, with leadership, character and professional training','44','weeks','UK-GOV-RMAS'),
('uk-res','Britain: a short course of eight weeks for officers of the reserve','8','weeks','UK-GOV-RMASR'),
('fr-sc','France, Saint-Cyr: 17.5 to 22 years, two years of study after the baccalauréat; military, academic and physical training; then lieutenant in a speciality school and in command of 15 to 30 people; about ten years of command of a section and then of a unit of more than 100, then planning posts in command or as an expert','17.5; 22; 15--30; 10; 100','years; people','FR-SENG-DEV'),
('fr-osc','France, officer on contract: 18 to 32 years; three years of study for most posts; one year of training at the academy of Saint-Cyr Coëtquidan, then the speciality; leads a section of 15 to 30 people and is responsible for their training','18; 32; 1; 15--30','years; people','FR-SENG-OSC'),
('fr-int','France: 51 % of the army officers are former soldiers or non-commissioned officers; officers on contract need a diploma of three years, pilots on contract the baccalauréat','51; 3','%; years','FR-SENG-FAQ'),
('fr-move','France: officers are moved about every four to six years, senior officers up to every two years; the army helps all ranks with the change to civilian work','4--6; 2','years','FR-SENG-EVOL'),
('pt-sel','Portugal, military academy, a separate competition in four phases: documents; fitness test, English test, medical and psychological examination; test of military aptitude; ranking and admission','4','phases','PT-AM-FAQ'),
('pt-life','Portugal: students live at the academy, with lessons, sport and research; weekends usually free','text','text','PT-AM-FAQ'),
('pt-date','Portugal, admission for 2026/2027: applications from 18 May to 3 July 2026, tests from 20 to 31 July, military aptitude from 31 August to 18 September, entry on 28 September','3','weeks','PT-AM-ADM'),
('pt-mi','Portugal: integrated master in military sciences for infantry, artillery or cavalry; practical traineeship in the last year','1','year','PT-AM-MI'),
('pt-free','Portugal: housing, food, a salary and no tuition fees during the course','text','text','PT-AM-WHY'),
('br-aman','Brazil, academy of Agulhas Negras, November 2026: 371 graduates, 340 men and 31 women, 15 of them from other countries; infantry 122, cavalry 59, artillery 56, supply 42, engineers 35, signals 30, equipment 27; five years of training with the preparatory school','371; 340; 31; 15; 122; 59; 56; 42; 35; 30; 27; 5','people; years','BR-MD-AMAN'),
('id-reg','Indonesia, military academy, conditions of 2021: 17 years and 9 months to 22 years, upper secondary school in sciences, at least 163 cm, unmarried until a year after the course, first engagement of ten years','17.75; 22; 163; 10','years; cm','ID-AKMIL-REG'),
('id-713','Indonesia, military academy: 713 cadets began the next stage of their first year on 1 December 2025','713','cadets','ID-AKMIL-713'),
('us-off','United States: lieutenants lead units of 16 to 44 soldiers, captains up to 190, lieutenant-colonels and colonels 300 to 3,200; divisions of 10,000 to 16,000; majors oversee personnel, supply and operations of brigades; colonels are often heads in the staff of a division; first lieutenant after 18 to 24 months','16--44; 190; 300--3200; 18--24','soldiers; months','US-GOARMY-OFF'),
('us-cit','United States: officers must be citizens and college graduates when they are commissioned, and at least 17 but under 31, or under 27 from West Point','17; 31; 27','years','US-GOARMY-REQ'),
('us-ocs','United States, Officer Candidate School: 12 weeks after ten weeks of basic training; bachelor\'s degree; 18 days of evaluation outdoors; about 65 % of the applicants are accepted; for serving soldiers at most six years of active service','12; 10; 18; 65; 6','weeks; days; %; years','US-GOARMY-OCS'),
('us-wp','United States, West Point: four years without fees, with a yearly payment of more than 10,000 dollars; nomination by a member of Congress or another approved source; then at least five years of active service and three in the reserve','4; 10000; 5; 3','years; USD','US-GOARMY-WP'),
('us-rotc','United States, training corps at more than 1,000 colleges, with scholarships up to the full fees and 420 dollars a month; summer camp of 35 days; four years of service after a scholarship of four years','1000; 420; 35; 4','colleges; USD a month; days; years','US-GOARMY-ROTC'),
('in-places','India, first graduates\' examination of 2027: 100 places at the Indian Military Academy and 275 for men at the Officers\' Training Academy','100; 275','places','IN-UPSC-CDS27'),
('sa-gap','Saudi Arabia: no official page on officers\' training or pay could be read','none','text','SA-PSAU-GEN'),
]
pay=off()
people=('army officers','leaders who plan carefully and decide under pressure; outgoing, dutiful, hard to unsettle','30/70/50, 62/90/78, 52/87/71, 28/66/46, 9/42/24',112,12,111,12)
prompt=('army-officer-map-briefing','On the bonnet of a plain green off-road vehicle at the edge of a pine wood in cool morning light, a woman in her mid-twenties of South Asian appearance, a lieutenant, points at a paper map while a sergeant in his forties of Black African appearance and two younger corporals, a man of Southern European appearance and a woman of Northern European appearance, lean in; one holds a pencil and a notebook. All wear plain green field clothing without badges. Attentive faces, breath visible in the cold. No weapons, no lettering, no flags, no emblems.')
