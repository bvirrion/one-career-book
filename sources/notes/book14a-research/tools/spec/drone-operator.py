from enlbase import *
slug='drone-operator';pfx='dronoper';no=29;title='Drone operator'
caption='A two-person drone crew of the armed forces follows a search flight from a field station.'
codes='ISCO-08 0310; O*NET-SOC 55-3014.00; SOC 2020 3311; PCS 532C; CNO-11 0020; CBO 0201-05'
shared="Shared rows: study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`), soldier.md (`soldie`), military-pilot.md (`milipil`)."
refused="agencia.marinha.mil.br, ead.33bimec.eb.mil.br (refused); goarmy.com gives only one line on its drone jobs; af.mil (403)."
W='https://werkenbijdefensie.nl/vacatures/militaire-vacatures/'
S='https://www.sengager.fr/tous-nos-postes/'
sources=[
('FR-SENG-TDR',"Armée de Terre, job page, opérateur drones",S+'technicien-drones'),
('FR-SENG-TEL',"Armée de Terre, job page, technicien télépilote drones",S+'telepilote-de-drones'),
('FR-AAE-DRO',"Armée de l'Air et de l'Espace, job page, pilote de drone",'https://devenir-aviateur.gouv.fr/choisir-votre-metier/tous-nos-domaines-et-metiers/pilote-et-navigateur/pilote-de-drone'),
('NL-WBD-MQ9','Defensie, vacancy Officier Vlieger MQ-9, April 2026',W+'officier-vlieger-mq-9-e26624'),
('NL-WBD-MDO','Defensie, vacancy Matroos Drone Operaties',W+'matroos-drone-operaties-e51808'),
('NL-WBD-ODO','Defensie, vacancy Onderofficier Drone Operaties, April 2026',W+'onderofficier-drone-operaties-e74085'),
('NL-WBD-UAS','Defensie, vacancy Soldaat Junior UAS Operator, June 2026',W+'soldaat-junior-uas-operator-boordschutter-e77395'),
('ES-RED-439','Revista Española de Defensa 439, June 2026, the drone school in Matacán','https://www.defensa.gob.es/Galerias/gabinete/red/2026/06/p-24-28-red-439-matacan.pdf'),
('ES-ET-RPA','Ejército de Tierra, June 2022, course for drones on building sites','https://ejercito.defensa.gob.es/noticias/2022/06/9010-curso-pilotaje-rpa.html'),
('PT-CRFA-972','Força Aérea Portuguesa, recruitment centre, jobs of sergeants','https://crfa.emfa.pt/p-972-especialidades'),
('PT-FAP-TS26','Força Aérea Portuguesa, 18 May 2026, exercise TITAN SKY 2026','https://emfa.pt/noticia-5669-forca-aerea-iniciou-exercicio-multinacional-titan-sky-2026'),
('BR-IND-DR','Prefeitura de Indaiatuba, Brazil, June 2026, drone course for soldiers of the army','https://www.indaiatuba.sp.gov.br/comunicacao/imprensa/noticias/35696/'),
('IN-AIR-BZ','News On AIR, India, 22 August 2026, first drone battalion of the army','https://newsonair.gov.in/indian-army-raises-first-baaz-battalion-of-sophisticated-drones-in-punjab/'),
('ID-AL-UAV','TNI AL, Indonesia, 6 July 2026, course for drone operators of the marines','https://www.tnial.mil.id/berita/91488/'),
('ID-MAR-UAV','Korps Marinir, Indonesia, 13 July 2026, end of the course for drone operators','https://marinir.tnial.mil.id/public/detail-berita/askomlek-pangkormar-pimpin-upacara-penutupan-pelatihan-teknis-operator-uav-korps-marinir-ta-2026'),
('US-AF-SEN','United States Air Force, careers, sensor operator for remotely piloted aircraft','https://www.airforce.com/careers/aviation-and-flight/remotely-piloted-aircraft-rpa-sensor-operator'),
('US-AF-RPA','United States Air Force, careers, remotely piloted aircraft pilot','https://www.airforce.com/careers/aviation-and-flight/pilot/remotely-piloted-aircraft-pilot'),
('US-GOARMY-15X','United States Army, careers, tactical unmanned aircraft system specialist','https://www.goarmy.com/careers-and-jobs/aviation/repairing-aircraft/15x-tactical-unmanned-aircraft-system-specialist'),
('UK-MOD-DEG','Ministry of Defence, Britain, 21 January 2026, drone degree','https://www.gov.uk/government/news/cutting-edge-drone-degree-to-train-military-forces-of-the-future-unveiled'),
('UK-NCS-DR','National Careers Service, Britain, drone pilot','https://nationalcareers.service.gov.uk/job-profiles/drone-pilot'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','NL-AMB-DEF','IN-PIB-DA26',
]
rows=[
('fr-job','France, army, drone operator: launches and flies small drones, helps to prepare and set up the control stations of larger ones and to keep them safe; upkeep of the drones; field exercises, missions at home and abroad; no diploma; nine weeks of basic training at Verdun, then 3.5 months at the drone regiment in Chaumont','9; 3.5','weeks; months','FR-SENG-TDR'),
('fr-pay','France, army, gross pay a month after the first year, single, without bonuses: drone operator (soldier) 1,982 euros; technician and remote pilot (non-commissioned officer) 2,134 euros; up to 2.5 times on operations abroad','1982; 2134; 2.5','EUR a month; times','FR-SENG-TDR'),
('fr-want','France, army, drone operator: able to learn, to analyse and to work on their own','text','text','FR-SENG-TDR'),
('fr-tech','France, army, technician and remote pilot: baccalauréat; prepares and flies the drone, supervises the upkeep, trains a section; six months at the school for non-commissioned officers in Saint-Maixent, then training in Chaumont and at the school of army aviation; 45 days of leave a year','6; 45','months; days','FR-SENG-TEL'),
('fr-offi','France, air force, pilot of large drones: officer; surveillance and intelligence flights, also armed; baccalauréat, French nationality, under 27; training at Salon-de-Provence with flights in a small aeroplane, then six months in Cognac for the drone; contract of ten years; net pay of 1,328 euros a month as a student to 2,636 as a second lieutenant','27; 6; 1328; 2636','age; months; EUR a month','FR-AAE-DRO'),
('nl-offi','Netherlands, air force, pilot of the MQ-9: officer who steers the aircraft from a control station in Leeuwarden, thousands of kilometres away from it; a sensor operator sits beside the pilot, analysts are on the line; collects information and can support troops, also with weapons; a discussion with the whole team after each flight; 4,200 to 5,600 euros a month','4200; 5600','EUR a month','NL-WBD-MQ9'),
('nl-train','Netherlands, pilot of the MQ-9: short officers\' course in Breda, flying training with the United States Navy in Pensacola and Corpus Christi, then the drone course at Holloman','3','places','NL-WBD-MQ9'),
('nl-navy','Netherlands, navy, sailor for drone operations: searches for sea mines with unmanned boats and drones, reads sonar images, steers and looks after the equipment, works on deck and stands watch; fixed crew of 33 and up to 30 specialists; home port Den Helder, training mostly in Belgium; 3,200 to 3,800 euros a month','33; 30; 3200; 3800','people; EUR a month','NL-WBD-MDO'),
('nl-corp','Netherlands, navy, corporal for drone operations: the same work and lead of a small team; 3,400 to 4,250 euros a month','3400; 4250','EUR a month','NL-WBD-ODO'),
('nl-army','Netherlands, army, soldier and junior drone operator in a combat unit: lower secondary school or vocational level 2, age 17 to 28 years and 11 months, able to swim; glasses are no problem; general military training, then a course for the function; corporal after some years; 3,000 to 3,400 euros a month','17--28; 3000; 3400','age; EUR a month','NL-WBD-UAS'),
('es-school','Spain, drone school in Matacán near Salamanca, opened in 2012: basic training for all forces, also for police, intelligence service and foreign soldiers; six courses; 2,829 pilots and operators trained since the start and 1,284 more in the school year 2025/26','2012; 6; 2829; 1284','year; courses; people','ES-RED-439'),
('es-micro','Spain, course for micro drones: only online, about 1,200 students this year in three rounds; drones from 33 grams','1200; 33','students; grams','ES-RED-439'),
('es-mini','Spain, course for drones up to 15 kg: three weeks at a distance and two weeks at the school with theory, simulator and real flights; 160 students in the last round; work in pairs','15; 3; 2; 160','kg; weeks; students','ES-RED-439'),
('es-small','Spain, course for drones of 15 to 150 kg: the five weeks for the smaller class and three more at the school; 20 students this year','15--150; 5; 3; 20','kg; weeks; students','ES-RED-439'),
('es-tact','Spain, course for drones of 150 to 600 kg: nine weeks at a distance and 11 at the school; ten students this year','150--600; 9; 11; 10','kg; weeks; students','ES-RED-439'),
('es-large','Spain, licence for drones above 600 kg: open to trained military pilots, one month, ten students this year; new speciality for officers of the air force academy since 2021/22, seven in the fifth group','600; 1; 10; 7; 2021','kg; month; students','ES-RED-439'),
('es-use','Spain, June 2026: the drones of the armed forces are used for surveillance and reconnaissance, no combat drones in service; exercises on the simulator: search for a crashed aircraft, watching a boat with smuggled drugs; one new type flies 3 hours and 60 km instead of 50 minutes and 10 km','3; 60; 50; 10','hours; km; minutes','ES-RED-439'),
('es-crew','Spain, simulator with ten consoles: students take turns as pilot and as operator of the cameras','10','consoles','ES-RED-439'),
('es-for','Spain, drone school: foreign soldiers from Portugal, Chile, Argentina, Mali and Uruguay have been trained there','5','countries','ES-RED-439'),
('es-teach','Spain, drone school: the first teachers came from the neighbouring school for transport pilots; sergeants and a corporal are among the instructors','text','text','ES-RED-439'),
('es-civil','Spain, army, 2022: 25 soldiers finished a course for professional drone flights on building sites with certificates of the civil aviation agency; meant to help temporary soldiers to a civilian job','25','soldiers','ES-ET-RPA'),
('pt-ops','Portugal, air force, sergeants for air operations: one of four branches is the operation of drones; 1,071 hours of training','1071; 4','hours; branches','PT-CRFA-972'),
('pt-titan','Portugal, May 2026: first multinational drone exercise, two weeks, with Belgium, Hungary and Spain','2','weeks','PT-FAP-TS26'),
('br-course','Brazil, June 2026: 12 soldiers of an infantry brigade and an officers\' school finished a three-day course on flying drones at a vocational school','12; 3','soldiers; days','BR-IND-DR'),
('in-baaz','India, August 2026: the army set up its first drone battalion, in Punjab, for observation from the air','1','battalion','IN-AIR-BZ'),
('id-course','Indonesia, July 2026: five-day course for drone operators of the marines in Jakarta, with instructors of the navy and of an association of drone pilots; flying and upkeep','5','days','ID-AL-UAV'),
('id-share','Indonesia: the participants are to keep practising, look after the drones and pass on the knowledge in their units','text','text','ID-MAR-UAV'),
('us-sensor','United States Air Force, sensor operator: works the cameras and sensors of a large drone beside the pilot, helps with navigation and planning; age 17 to 42, citizen, entrance test, normal colour vision, security check; 7.5 weeks of basic training, 31 days of technical training','17--42; 7.5; 31','age; weeks; days','US-AF-SEN'),
('us-pilot',"United States Air Force, drone pilot: officer with a bachelor's degree; officer training school of 8.5 weeks; pilot training begun before the 42nd birthday",'8.5; 42','weeks; age','US-AF-RPA'),
('us-army','United States Army, drone specialist: operates and repairs drone systems, gives information about the opponent','text','text','US-GOARMY-15X'),
('uk-degree','Britain: three-year degree in drone technology in Hereford from September 2026, 15 civilian students and up to five soldiers a year, 240,000 pounds from the army','3; 15; 5; 240000','years; students; soldiers; GBP','UK-MOD-DEG'),
('uk-civil','Britain, drone pilot outside the forces: most employers want 40 hours of recorded flying; courses of two to four days; people in the armed forces or police may train there; 39 to 41 hours a week; work on a film set, a building site or in a control room','40; 2--4; 39--41','hours; days; hours a week','UK-NCS-DR'),
('sa-gap','Saudi Arabia: no official page on the training or pay of drone operators could be read','none','text','SA-PSAU-GEN'),
]
A='acaapay:in-reg-calc acaapay:in-msp acaapay:in-da scipay:in-l3'
pay=dict(enl())
f=fr('dronoper:fr-pay')
pay.update({
'fr':('Pay the army publishes for the operator and for the technician who is a remote pilot, after one year, without bonuses; then enlisted members of all forces, 2024, bonuses included.',[p((1982,2134),2026,'S','dronoper:fr-pay')]+f[1][1:]),
'nl':("Pay in the vacancies of army and navy; then the scale of a soldier, one step a year, up to its top; the personal budget of 16.33~\\% left out.",[p((3000,3800),2026,'S','dronoper:nl-army dronoper:nl-navy')]+[p(v,2026,'S','acaapay:nl-mil-ranks') for v in [(3075.23,3138.48),(3266.25,),(3392.74,)]]),
'pt':("Base pay by rank with the supplement for military conditions: soldier, corporal after two years, \\loc{cabo-adjunto} after five.",[pm(v,14,2026,'S','total',PT+' soldie:pt-rc') for v in [(1697.47,),(1764.86,1828.02),(1954.34,)]]+[pm((2080.66,),14,2026,'E','total',PT+' soldie:pt-rce','third position of a \\loc{cabo-adjunto} assumed','third pay position of a cabo-adjunto on a special contract assumed','PT-SRAP')]),
'br':("\\loc{Soldo} of an engaged soldier, then with a speciality course, then corporal; the year of compulsory service before it and bonuses left out.",[pm((1927,),13,2026,'S','base','acaapay:br-mil-sold'),pm((2103,),13,2026,'S','base','acaapay:br-mil-sold'),pm((2869,),13,2026,'E','base','acaapay:br-mil-sold','corporal assumed','rank of corporal assumed','BR-L15167'),pm((2869,),13,2026,'E','base','acaapay:br-mil-sold','corporal assumed','rank of corporal kept','BR-L15167')]),
'in':("\\loc{Agniveer} in the first four years, 30~\\% of it paid into a fund; then a regular soldier with military service pay and dearness allowance.",[p((30000,),2026,'S','acaapay:in-agni'),p((36500,40000),2026,'S','acaapay:in-agni')]+[p((v,),2026,'E',A,a,a+', with allowances of 5,200 rupees and 63 per cent','IN-PIB-DA26') for v,a in [(43847,'first cell of level 3 assumed'),(49552,'sixth cell of level 3 assumed')]]),
'id':("Basic pay by rank; allowances left out.",[p((1775000,),2024,'S','acaapay:id-mil'),p((1830900,1888200),2024,'S','acaapay:id-mil'),p((1947800,),2024,'E','acaapay:id-mil','second rank assumed','second rank with 4 years assumed','ID-PP6'),p((2204800,),2024,'E','acaapay:id-mil','third rank assumed','third rank with 10 years assumed','ID-PP6')]),
})
people=('drone operators','patient and exact, good with technology; able to watch a screen for hours without losing attention','32/72/52, 52/84/69, 24/64/43, 32/68/50, 13/47/29',106,12,101,12)
prompt=('drone-operator-field-station','On the edge of a pine forest in soft evening light, a two-person crew in plain olive-green work clothing without any emblems sits at a folding table under a simple grey canopy. A woman of East African appearance looks at a rugged laptop that shows only a blurred green landscape, both hands on a small control unit with two levers; beside her a man of South Asian appearance with glasses points at the screen and holds a radio. A small plain grey fixed-wing drone without markings stands on the grass in front, and a third person, a young man of Northern European appearance, checks its propeller with care. Backpacks, a folding chair, a plain dark lorry behind. Quiet, concentrated mood. No weapons, no readable text on the screen, no lettering, no numbers, no flags, no emblems.')
