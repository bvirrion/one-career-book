from offbase import *
slug='fighter-pilot';pfx='fighpil';no=28;title='Fighter pilot'
caption='A fighter pilot and an instructor talk through a training flight beside a jet.'
codes='ISCO-08 0110; O*NET-SOC 55-1011.00; SOC 2020 1161; PCS 334A; CNO-11 0011; CBO 0101-05'
shared="Pay is that of military-pilot.md: no country publishes a scale of its own for fighter pilots. Shared rows: military-pilot.md (`milipil`), study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`)."
refused="af.mil, aetc.af.mil, fab.mil.br, questions-statements.parliament.uk, committees.parliament.uk (403); fab.gov.br, indianairforce.nic.in, eparlib.sansad.in (no answer)."
A='https://devenir-aviateur.gouv.fr/'
T='https://tni-au.mil.id/berita/detail/'
sources=[
('FR-AAE-CHA',"Armée de l'Air et de l'Espace, job page, pilote de chasse",A+'choisir-votre-metier/tous-nos-domaines-et-metiers/pilote-et-navigateur/pilote-de-chasse'),
('FR-AAE-CHV',"Armée de l'Air et de l'Espace, vacancy FM-PIL-CHA, pilote de chasse",A+'postes/pilote-de-chasse'),
('FR-AAE-NAV',"Armée de l'Air et de l'Espace, job page, navigateur",A+'choisir-votre-metier/tous-nos-domaines-et-metiers/pilote-et-navigateur/navigateur'),
('FR-AN-2048',"Assemblée nationale, opinion no. 2048 on the budget for 2026, air and space force",'https://www.assemblee-nationale.fr/dyn/opendata/AVISANR5L17B2048-tVI.html'),
('NL-DEF-VS','Defensie, the air force in the United States','https://www.defensie.nl/defensieonderdelen/koninklijke-luchtmacht/vliegbases-en-luchtmachtonderdelen/buitenland/verenigde-staten'),
('NL-DK-37','Defensiekrant 37, 18 September 2020, training of F-35 pilots','https://magazines.defensie.nl/defensiekrant/2020/37/02_f-35vliegers_37'),
('NL-DK-31','Defensiekrant 31, 13 August 2021, first new pilots on the F-35','https://magazines.defensie.nl/defensiekrant/2021/31/02_interview-spijkerbroek-dennis'),
('NL-DK-32','Defensiekrant 32, 20 August 2021, new pilot on the F-35','https://magazines.defensie.nl/defensiekrant/2021/32/04_interview-f-35-vlieger-nick'),
('NL-WBD-VLI','Defensie, vacancy Officier Vlieger (HAVO-WO)','https://werkenbijdefensie.nl/vacatures/militaire-vacatures/officier-vlieger-havo-wo-e26801'),
('ES-EA-110','Ejército del Aire y del Espacio, end of the 110th fighter course, Ala 23','https://ejercitodelaireydelespacio.defensa.gob.es/EA/ejercitodelaire/es/Actualidad/Noticias/Noticia/3d91b15e-1cf8-11ef-8b55-005056a2cb59/'),
('ES-MON-23','La Moncloa, 24 November 2023, visit to the fighter school Ala 23','https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/defensa/Paginas/2023/241123-robles-visita-ala13.aspx'),
('ES-RED-430','Revista Española de Defensa 430, September 2025, new training aircraft','https://www.defensa.gob.es/Galerias/gabinete/red/2025/09/p-40-42-red-430-entrenador.pdf'),
('PT-FAP-T38','Força Aérea Portuguesa, 2 March 2020, pilots qualify on the T-38C in the United States','https://www.emfa.pt/noticia-2891-pilotos-da-forca-aerea-portuguesa-qualificamse-em-t38c-nos-estados-unidos-america'),
('PT-CRFA-932','Força Aérea Portuguesa, recruitment centre, piloto aviador','https://crfa.emfa.pt/p-932-piloto-aviador'),
('BR-MD-39F','Ministério da Defesa, Brazil, 2 June 2026, first two-seat F-39F','https://www.gov.br/defesa/pt-br/centrais-de-conteudo/noticias/programa-gripen-avanca-com-apresentacao-do-f-39f-biposto-ao-ministro-da-defesa'),
('IN-PIB-218','Press Information Bureau, India, 12 December 2026, graduation parade of the air force academy','https://www.pib.gov.in/PressReleasePage.aspx?PRID=2348742'),
('ID-AU-XV','TNI AU, 14 April 2026, transition course XV on the T-50i',T+'kembangkan-kemampuan-tempur-danlanud-buka-pendidikan-transisi-xv-pesawat-t-50i-skadron-udara-15'),
('ID-AU-1000','TNI AU, 6 July 2026, badges for two pilots of squadron 15',T+'sematkan-badge-1000-jam-terbang-dan-badge-hawk-sierra-danlanud-iswahjudi-apresiasi-pencapaian-dua-penerbang-skadron-udara-15'),
('US-AF-FIG','United States Air Force, careers, fighter pilot','https://www.airforce.com/careers/aviation-and-flight/fighter-pilot'),
('UK-NAO-19','National Audit Office, investigation into military flying training, September 2019','https://www.nao.org.uk/wp-content/uploads/2019/09/Investigation-into-Military-flying-training.pdf'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','NL-AMB-DEF','UK-AFPRB26','IN-UPSC-NDA27',
]
rows=[
('fr-job','France, fighter pilot: officer who flies combat aircraft (Rafale, Mirage 2000) on surveillance, interception, support and escort; prepares each mission on the ground with study of the airspace and briefing; helps to train the squadron','text','text','FR-AAE-CHA'),
('fr-diff','France, fighter pilot compared with an airline pilot: armed aircraft at high speed and in extreme conditions; officer with duties of command; training continues through the whole career','text','text','FR-AAE-CHA'),
('fr-train','France, fighter pilot: French nationality, under 27 at the signature, baccalauréat; 12 weeks of military training at Salon-de-Provence, about three years of professional training; contract of ten years after the diploma','27; 12; 3; 10','age; weeks; years; years','FR-AAE-CHV'),
('fr-tests','France, fighter pilot: aptitude tests for logic, language and speed; English test; three fitness tests: endurance run, muscular endurance, strength; interview; military medical tests','3','fitness tests','FR-AAE-CHA'),
('fr-start','France, fighter pilot, net pay a month: student officer 1,328 euros; aspirant with 48 per cent of the flying pay 1,761; second lieutenant 2,636; 45 days of leave a year','1328; 1761; 2636; 45','EUR a month; days','FR-AAE-CHA'),
('fr-base','France, first posts of fighter pilots: Saint-Dizier, Orange, Luxeuil, Mont-de-Marsan, Nancy; later instructor, command of a squadron or staff','5','bases','FR-AAE-CHA'),
('fr-hours','France, planned flying hours of a fighter pilot: 180 a year by 2030, target of 147 in 2023; about 50 hours in the simulator','180; 147; 50','hours a year','FR-AN-2048'),
('fr-nav','France, navigator: officer who works beside the pilot in some fighters and other aircraft: navigation, weather, contact with other aircraft and the ground','text','text','FR-AAE-NAV'),
('fr-skill','France, fighter pilot: physical fitness, calm, precision, analysis, team sense, resistance to stress, quick decisions','text','text','FR-AAE-CHA'),
('nl-way','Netherlands, fighter pilots: elementary training in Woensdrecht, then Sheppard Air Force Base in Texas: T-6, T-38C jet trainer and introduction to fighter fundamentals; about 10 Dutch students at a time, 14 Dutch instructors on average; then the F-35 course at Luke Air Force Base in Arizona, with 8 Dutch aircraft','10; 14; 8','students; instructors; aircraft','NL-DEF-VS'),
('nl-f35','Netherlands, F-35 course: 9 months for new pilots, almost 5 months for experienced ones; starts with 6 weeks of theory and simulator; days of up to 12 hours; heat on the ground in summer; after it exercises to gain experience','9; 5; 6; 12','months; weeks; hours','NL-DK-37'),
('nl-solo','Netherlands, F-35: only one seat; on the first flight an instructor follows in a second aircraft; pilots discuss their own mistakes openly','1','seat','NL-DK-31'),
('nl-info','Netherlands, F-35 pilot: must sort a very large amount of information in flight; a period of service in return for the training','text','text','NL-DK-32'),
('nl-sel','Netherlands, selection of pilots at the Centre for Man and Aviation in Soesterberg; many candidates drop out','text','text','NL-DK-31'),
('nl-task','Netherlands: F-35 pilots guard the airspace of the Netherlands and of allies and support troops; about ground work and training see milipil:nl-tasks','text','text','NL-WBD-VLI'),
('es-course','Spain, 110th fighter course at Talavera la Real: 11 students in the last of five years at the academy, after elementary flying on the T-35 and basic flying on the C-101; two groups, July 2022 to May 2023 and September 2022 to June 2023; F-5M aircraft and simulator; then units with Eurofighter and F-18; lectures on leadership and crisis management','11; 5','students; years','ES-EA-110'),
('es-school','Spain, fighter school Ala 23: more than 2,000 students since the 1950s; the teaching is described as very individual, with close observation of progress','2000','students','ES-MON-23'),
('es-new','Spain: the F-5 trainers, in use since 1970, are to be replaced by a training aircraft based on the Turkish Hürjet','1970','year','ES-RED-430'),
('pt-us','Portugal, 2020: two pilots trained in the United States on the T-38C, in two stages: adaptation to jets, then introduction to fighter fundamentals; four more to follow the same year; afterwards F-16 squadrons at Monte Real','2; 4','pilots; stages','PT-FAP-T38'),
('pt-way','Portugal, pilot at the air force academy: six years, flying practice in the fifth year; the squadron is chosen by aptitude, wishes and needs; later command posts, embassies and international organisations','6; 5','years','PT-CRFA-932'),
('br-two','Brazil, June 2026: a two-seat version of the F-39 Gripen, developed so that instructors can fly with pilots in training','2','seats','BR-MD-39F'),
('in-218','India, December 2026: 252 officers graduated from the air force academy, 53 of them women; cadets from Kenya and Vietnam also received their pilot badges; trainers: PC-7 Mk II, Hawk, Kiran','252; 53','officers','IN-PIB-218'),
('id-three','Indonesia, April 2026: three young pilots, second lieutenants, began the transition course on the T-50i in squadron 15; the aircraft is much faster and reacts more quickly than the trainer flown before','3','pilots','ID-AU-XV'),
('id-solo','Indonesia, July 2026: one of the three had made the first solo flight on the T-50i, less than three months after the start; a captain of the squadron had reached 1,000 flying hours','3; 1000','months; hours','ID-AU-1000'),
('us-job',"United States Air Force, fighter pilot: reviews tasks, information and weather; makes sure that the aircraft is inspected and ready; supervises planning, flight plan and crew briefing; navigation and refuelling in flight; advises commanders",'text','text','US-AF-FIG'),
('us-entry',"United States Air Force, fighter pilot: bachelor's degree; officer training school of 8.5 weeks; security check; pilot training begun before the 33rd birthday; heights outside the usual range need an extra check",'8.5; 33','weeks; age','US-AF-FIG'),
('uk-time','Britain, July 2019: fast-jet pilots of the air force needed 7.1 years on average for the three phases of training, against a best time of 3.9 years; 145 students waited for phase 2 for about 90 weeks; in the meantime they do other work, for example in air traffic control','7.1; 3.9; 145; 90','years; students; weeks','UK-NAO-19'),
('sa-gap','Saudi Arabia: no official page on the training or pay of fighter pilots could be read','none','text','SA-PSAU-GEN'),
]
_n={}
exec(open('/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book14a-research/tools/spec/military-pilot.py').read().split('people=')[0],_n)
pay=_n['pay']
people=('fighter pilots','very quick in space and under pressure, competitive, disciplined and open about mistakes','36/76/56, 68/93/82, 46/84/66, 20/56/37, 5/31/16',118,11,111,12)
prompt=('fighter-pilot-debrief','On the wide concrete apron of an air base in bright morning light, a fighter pilot and a flying instructor stand beside a plain grey single-engine jet aircraft and talk about a training flight. The pilot, a woman of South Asian appearance in a plain olive flight suit with a plain white helmet under her arm, shows a turn with her flat hand; the instructor, an older man of Northern European appearance in the same plain suit, listens and holds a small notebook. A mechanic of Latin American appearance in dark overalls checks the front wheel in the background. The aircraft carries no weapons, nothing hangs under the wings, no markings, no numbers, no flags, no lettering, no emblems on the clothing. Calm, concentrated faces, clean sky with thin clouds.')
