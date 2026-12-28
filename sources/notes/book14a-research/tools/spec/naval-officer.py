from offbase import *
slug='naval-officer';pfx='navaoff';no=18;title='Naval officer'
caption='The officer of the watch follows the traffic from the bridge of a naval ship.'
codes='ISCO-08 0110; O*NET-SOC 55-1019.00; SOC 2020 1161; PCS 334A; CNO-11 0011; CBO 0102-05'
shared="Pay counts from the commission as an officer, after the naval academy. Shared rows: study-14a-pay.md (`acaapay`), study-14a-schools.md (`acaasch`), study-sciences-pay.md (`scipay`)."
refused="royalnavy.mod.uk, navy.com, navy.mil, marinha.mil.br (403); usna.edu, reclutamiento.defensa.gob.es (robots.txt closed); joinindiannavy.gov.in, etremarin.fr, presidenri.go.id (no answer); mod.gov.sa (no answer)."
sources=[
('UK-NCS-NAVO','National Careers Service (England), job profile, Royal Navy officer','https://nationalcareers.service.gov.uk/job-profiles/royal-navy-officer'),
('NL-WBD-ZDT','Defensie, vacancy Officier Zeedienst Techniek (VWO)','https://werkenbijdefensie.nl/vacatures/militaire-vacatures/officier-zeedienst-mst-vwo-e12303'),
('NL-WBD-ZDV','Defensie, vacancy Officier Zeedienst Vaktechnisch (VWO)','https://werkenbijdefensie.nl/vacatures/militaire-vacatures/officier-zeedienst-vaktechnisch-vwo-e43688'),
('NL-WBD-ZDS','Defensie, Studiedeal Zeedienst','https://werkenbijdefensie.nl/vacatures/militaire-vacatures/studiedeal-zeedienst-e43460'),
('NL-DEF-KIM','Ministerie van Defensie, Koninklijk Instituut voor de Marine','https://www.defensie.nl/defensielocaties/koninklijk-instituut-voor-de-marine-kim'),
('FR-EN-CAR','École navale, course for career officers','https://www.ecole-navale.fr/formation/formations-officiers/cursus-officiers-de-carriere/'),
('FR-EN-OSC','École navale, officers on contract','https://www.ecole-navale.fr/formation/formations-officiers/officiers-sous-contrat/'),
('PT-EN-CUR','Escola Naval, Portugal, course for the class Marinha','https://escolanaval.marinha.pt/pt/ensino_web/mestradosintegrados/Paginas/marinha.aspx'),
('PT-EN-EDI','Escola Naval, Portugal, admission of cadets 2026/2027, notice','https://escolanaval.marinha.pt/pt/admissao_web/Documents/Edital%20Admiss%C3%A3o%20Cadetes%20%C3%A0%20Escola%20Naval%202026-27_a.pdf'),
('PT-EN-C26','Escola Naval, Portugal, competition of 2026','https://escolanaval.marinha.pt/pt/admissao_web/Paginas/Concurso2026.aspx'),
('BR-MD-GM26','Ministério da Defesa, Brazil, graduation of the Escola Naval, 12 December 2026','https://www.gov.br/defesa/pt-br/centrais-de-conteudo/noticias/jose-mucio-participa-de-cerimonia-que-reune-formatura-de-guardas-marinha-e-celebracao-do-dia-do-marinheiro'),
('ID-TNIAL-240','TNI Angkatan Laut, 240 young officers receive their degree, 21 May 2026','https://www.tnial.mil.id/berita/90562/KASAL-WISUDA-240-PERWIRA-REMAJA-AAL-ANGKATAN-KE-71-PROGRAM-SARJANA-TERAPAN-POLITEKNIK-ANGKATAN-LAUT-TA.-2026/'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','UK-AFPRB26','IN-UPSC-CDS27','NL-AMB-DEF',
('ES-BOE-8620','Boletín Oficial del Estado, BOE-A-2026-8620, direct entry to the officers\' schools of the armed forces, April 2026','https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-8620'),
]
rows=[
('uk-tasks','Britain, naval officer: navigate a ship or submarine; manage the maintenance of engines, weapon systems and communications; responsible for all personnel under command; work on a ship, at a base or in a war zone; ranks sub-lieutenant, lieutenant, commander','list','text','UK-NCS-NAVO'),
('uk-entry','Britain: two A levels, or a degree, in science or engineering for engineering officers; fitness and swimming tests; interviews; the process can take six months; then the college at Dartmouth; 36,000 to 65,000 pounds a year','2; 6; 36000; 65000','A levels; months; GBP a year','UK-NCS-NAVO'),
('nl-bridge','Netherlands, officer of the sea service: responsible for navigation, safety and communication of the ship, leads the bridge team, later works in the operations room; only these officers can command a ship','text','text','NL-WBD-ZDT'),
('nl-long','Netherlands: technical degree and naval training of five and a half years at the naval institute in Den Helder, with periods at sea; mathematics, physics, signal processing, radar and sonar, navigation; 4,200 to 5,600 euros a month advertised','5.5; 4200; 5600','years; EUR a month','NL-WBD-ZDT'),
('nl-fast','Netherlands: short route of two years after school; first years on a ship, then posts at sea and on land in turn; later a paid full-time degree, followed by at least six years of service','2; 6','years','NL-WBD-ZDV'),
('nl-deal','Netherlands: the navy pays the fees, books and laptop of students at a school for merchant officers who then join as officers','text','text','NL-WBD-ZDS'),
('nl-kim','Netherlands: almost 300 future officers are trained at the naval institute','300','students','NL-DEF-KIM'),
('fr-car','France, École navale, career officers: commitment of at least 27 years; two branches, operations and energy; the most suitable are trained as officers of the watch; voyage of 150 days at the end of the course; some spend two years in Germany; students of partner countries follow a master of three years; special branches after selection: pilot, mine-clearing diver, commando, submarines, radar, telecommunications','27; 150; 2','years; days','FR-EN-CAR'),
('fr-osc','France, naval officers on contract: at least three years of study, two terms at the school, then the long voyage; first contract of eight years','3; 2; 8','years; terms','FR-EN-OSC'),
('pt-jobs','Portugal, officers of the class Marinha: command of ships, officer of the watch, navigation, communications; hydrography, oceanography, protection of the sea and of fisheries; a master is required for the permanent ranks','text','text','PT-EN-CUR'),
('pt-course','Portugal, naval academy: bachelor of three years and master of two; engineers four and two; naval medicine six years; food, housing and monthly pay; for Portuguese citizens; not yet 23 at the end of the year','3; 2; 4; 6; 23','years','PT-EN-EDI'),
('pt-tests','Portugal, fitness tests: run of 2,400 m in 13 minutes for men and 14 and a half for women, pull-ups, jump; jump into the pool from 3 m, floating for one minute and 50 m of swimming','2400; 13; 14.5; 3; 1; 50','m; minutes','PT-EN-EDI'),
('pt-2026','Portugal, competition of 2026: documents until 22 July, tests until 14 August, military aptitude from 24 August to 9 September, then a voyage on navy ships from 12 to 20 September','8','days at sea','PT-EN-C26'),
('br-166','Brazil, naval academy: 166 graduates on 12 December 2026, for the fleet, the marines and the supply corps; then practical training that ends with a voyage on the training ship','166','graduates','BR-MD-GM26'),
('id-240','Indonesia, naval officers with a degree, May 2026: 240, of them 76 in naval defence, 44 in ship engines, 35 in ship electronics, 28 in logistics and finance, 57 for the marines','240; 76; 44; 35; 28; 57','graduates','ID-TNIAL-240'),
('in-train','India, naval cadets with a degree: orientation course of 44 weeks, six months of sea training, commission after about 18 months, technical course of 33 weeks, then six to nine months on board for the full watch-keeping certificate','44; 6; 18; 33; 6--9','weeks; months','IN-UPSC-CDS27'),
('es-71','Spain 2026, navy, direct entry of officers: 71 career places without a degree and 11 with one','71; 11','places','ES-BOE-8620'),
('fr-sea','France 2024, planned days at sea: 100 on average for combat crews, 110 for the large ships','100; 110','days a year','FR-HCECM25'),
('sa-gap','Saudi Arabia: no official page on the training or pay of naval officers could be read','none','text','SA-PSAU-GEN'),
]
pay=off()
pay['nl']=("Navy scale: lieutenant 2nd class, then the senior category of the rank; sea pay and the personal budget of 16.33~\\% left out.",[p(v,2026,'S','acaapay:nl-navy') for v in [(4027.79,),(4332.64,4485.72),(4836.12,)]]+[p((5606.50,6175.74),2026,'E','acaapay:nl-navy','lieutenant of the senior category assumed','lieutenant 2nd class of the senior category, fifth to tenth step, assumed','NL-AMB-DEF')])
pay['pt']=("Base pay by rank with the supplement for military conditions: \\loc{guarda-marinha}, then lieutenant; the supplement at sea left out.",[pm((2333.29,),14,2026,'S','total',PTC),pm((2396.45,),14,2026,'S','total',PTC),pm((2649.08,),14,2026,'E','total',PTC,'\\loc{segundo-tenente} assumed','segundo-tenente, second pay position, assumed','PT-SRAP'),pm((3037.52,),14,2026,'E','total',PTC,'\\loc{primeiro-tenente} assumed','primeiro-tenente, first pay position, assumed','PT-SRAP')])
pay['br']=("\\loc{Soldo} by rank: \\loc{guarda-marinha}, second and first lieutenant, \\loc{capitão-tenente}; supplements left out.",[pm((7988,),13,2026,'S','base',B),pm((8179,),13,2026,'S','base',B)]+[pm((v,),13,2026,'E','base',B,a,a,'BR-L15167') for v,a in [(9004,'rank of first lieutenant assumed'),(9976,'rank of \\loc{capitão-tenente} assumed')]])
people=('naval officers','calm leaders with a technical mind; precise, steady at night and under pressure','34/74/54, 62/90/78, 44/82/64, 28/66/46, 9/42/24',115,12,112,12)
prompt=('naval-officer-bridge-watch','On the wide bridge of a modern naval ship at dusk, a woman in her early thirties of Middle Eastern appearance, the officer of the watch, looks through binoculars over a calm orange sea. Beside her a young man of East Asian appearance steers at a console with soft green screens, and an older man of West African appearance marks a paper chart under a small red lamp. Plain dark-blue uniforms without badges. Quiet, attentive faces, a distant cargo ship on the horizon. No weapons, no lettering, no numbers, no flags, no emblems.')
