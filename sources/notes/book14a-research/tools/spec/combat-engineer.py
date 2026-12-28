from enlbase import *
slug='combat-engineer';pfx='combeng';no=27;title='Combat engineer'
caption='Combat engineers join the parts of a temporary bridge over a small river.'
codes='ISCO-08 0310; O*NET-SOC 55-3019.00; SOC 2020 3311; PCS 532; CNO-11 0021; CBO 0212-05'
shared="Enlisted members of the engineer corps; the officers with a degree are in military-engineer. Only public recruitment, course and pay pages; no methods. Pay counts from the end of the training. Shared rows: study-14a-pay.md (`acaapay`), study-sciences-pay.md (`scipay`), soldier.md."
refused="nationalguard.com (403); goarmy.com page of the job (only its first sentence is in the page); dnit.gov.br old site, army.mod.uk (time out, 403); comum.rcaap.pt (robots.txt closed); joinindianarmy.nic.in (no answer)."
W='https://werkenbijdefensie.nl/vacatures/militaire-vacatures/'
S='https://www.sengager.fr/tous-nos-postes/'
sources=[
('FR-SENG-CGE','Armée de Terre, sengager.fr, Combattant du génie',S+'combattant-du-genie'),
('FR-SENG-CGG','Armée de Terre, sengager.fr, Chef de groupe de combat du génie',S+'chef-de-groupe-de-combat-du-genie'),
('FR-SENG-PLG','Armée de Terre, sengager.fr, Plongeur de combat du génie',S+'plongeur-de-combat-du-genie'),
('FR-SENG-PLC','Armée de Terre, sengager.fr, Chef de groupe plongeurs du génie',S+'chef-de-groupe-plongeurs-du-genie'),
('NL-WBD-GGE','Defensie, vacancy Soldaat Genie Gevechtsondersteuning',W+'soldaat-genie-gevechtsondersteuning-e15723'),
('NL-WBD-GBO','Defensie, vacancy Soldaat Genie Bouw',W+'soldaat-genie-bouw-e15822'),
('NL-WBD-GOO','Defensie, vacancy Onderofficier Genie Gevechtsondersteuning',W+'onderofficier-genie-gevechtsondersteuning-e19781'),
('NL-WBD-GCB','Defensie, vacancy Soldaat Genie Chemische Middelen',W+'soldaat-genie-chemische-middelen-e15821'),
('ES-BOE-22247','Boletín Oficial del Estado, BOE-A-2025-22247, curriculum of the soldiers of the army, November 2025','https://boe.es/boe/dias/2025/11/04/pdfs/BOE-A-2025-22247.pdf'),
('PT-EX-PAMEEX','Exército Português, plan for military support in emergencies','https://assets.exercito.pt/SiteAssets/GabCEME/RCRPP/Documentos/Plano%20de%20Apoio%20Militar%20de%20Emerg%C3%AAncia%20do%20Ex%C3%A9rcito.pdf'),
('BR-GOV-ESA','Governo do Brasil, service page: entering the schools for career sergeants of the army','https://www.gov.br/pt-br/servicos/ingressar-na-escola-de-formacao-de-sargentos-de-carreira'),
('IN-HCI-SB','High Commission of India, Colombo, assistance under Operation Sagar Bandhu','https://www.hcicolombo.gov.in/section/press-releases/india-s-multidimensional-assistance-under-operation-sagar-bandhu/'),
('IN-AIR-BB','Akashvani, public radio of India, third Bailey bridge in Sri Lanka, 21 January 2026','https://www.newsonair.gov.in/india-completes-third-bailey-bridge-in-sri-lanka-under-usd-450-million-post-cyclone-ditwah-assistance'),
('ID-KDM-ZIP','Kodam Iskandar Muda, Indonesian army, bridge in Aceh Tengah, 18 January 2026','https://kodamim-tniad.mil.id/2026/01/18/yonzipur-16-da-rampungkan-pembangunan-jembatan-bailey-rusip-antara-aceh-tengah/'),
('US-GOARMY-12B','U.S. Army, Combat Engineer','https://www.goarmy.com/careers-and-jobs/mechanics-engineering/design-develop/12b-combat-engineer'),
('US-ACT-12B','Hawaii Army National Guard, career map of the combat engineer','https://dod.hawaii.gov/hiarng/files/2026/01/ACT-Career-Maps-Enlisted-12B.pdf'),
('US-UCCS-BR','Army ROTC, University of Colorado Colorado Springs, branch information','https://armyrotc.uccs.edu/about/branch-information'),
('UK-OFS-25','Ofsted, United Kingdom, Welfare and duty of care in armed forces initial training, 2024 to 2025','https://www.gov.uk/government/publications/welfare-and-duty-of-care-in-armed-forces-initial-training/welfare-and-duty-of-care-in-armed-forces-initial-training-2024-to-2025'),
('UK-SKE-0414','Skills England, Military engineering construction technician, standard ST0414 version 1.0','https://skillsengland.education.gov.uk/apprenticeships/st0414-v1-0'),
'FR-HCECM25','PT-SRAP','BR-L15167','ID-PP6','SA-PSAU-GEN','US-AK-PAY','NL-AMB-DEF','IN-PIB-DA26',
]
sources.append(('BR-DNIT-367','DNIT, Brazil, army and DNIT pave the BR-367 road, 2 December 2026','https://www.gov.br/dnit/pt-br/assuntos/noticias/parceria-entre-dnit-e-exercito-impulsiona-pavimentacao-na-br-367-mg'))
rows=[
('fr-job','France, army, combattant du génie: helps other troops to move and protects them, for example by clearing roads of mines; drives special vehicles such as floating bridges; no diploma; nine weeks of basic training at Saint-Maixent, then two months in the regiment','9; 2','weeks; months','FR-SENG-CGE'),
('fr-pay','France, army, combattant du génie: 1,982 euros gross a month after the first year of service, single, without bonuses; up to 2.5 times on operations abroad','1982; 2.5','EUR a month; times','FR-SENG-CGE'),
('fr-chief','France, army, group leader of the engineers: baccalauréat; leads and trains 6 to 10 people; responsible for their safety and equipment; six months at the school for non-commissioned officers in Saint-Maixent, six months at the engineer school in Angers; 2,134 euros gross a month after the first year','6--10; 6; 6; 2134','people; months; EUR a month','FR-SENG-CGG'),
('fr-diver','France, army, diver of the engineers: works under water in rivers and lakes, helps with crossings, searches; nine weeks of basic training, two months in the regiment','9; 2','weeks; months','FR-SENG-PLG'),
('fr-divec','France, army, leader of 4 to 8 divers of the engineers: six months at Saint-Maixent, six to seven months at the diving school in Saint-Mandrier','4--8; 6--7','people; months','FR-SENG-PLC'),
('nl-field','Netherlands, army, soldier of the armoured engineers: builds bridges, looks for mines, examines the route, makes obstacles and defensive works; helps police and security services to enter buildings; vocational diploma of level 2 or lower secondary school with a technical course; exercises every year in Norway and the United States; Oirschot or Havelte; 3,000 to 3,400 euros a month advertised','2; 3000; 3400','level; EUR a month','NL-WBD-GGE'),
('nl-build','Netherlands, army, soldier of the construction engineers: bridges, roads, airfields, shelters, lookout posts and whole camps with excavators, bulldozers and cranes; care of tools and sport on ordinary days; basic training at Ermelo, then the engineer training centre in Vught with a choice of installation, electricity, building or civil works; battalion in Wezep or Hedel, bridge company in Den Bosch','4','directions','NL-WBD-GBO'),
('nl-chief','Netherlands, army, non-commissioned officer of the engineers: leads about ten people and is responsible for their training; training at Ermelo, then Vught; driving course where needed; 3,400 to 4,250 euros a month advertised','10; 3400; 4250','people; EUR a month','NL-WBD-GOO'),
('nl-clean','Netherlands, army, soldier for protection against chemical, biological and radioactive substances: cleans people, vehicles and areas; fixed safety procedures and protective clothing; training in Canada','text','text','NL-WBD-GCB'),
('es-course','Spain, army, soldiers of the operational specialities, engineers among them: two weeks of adaptation, eight weeks of general training with 280 hours, ten weeks for the speciality with 295 hours','2; 8; 280; 10; 295','weeks; hours','ES-BOE-22247'),
('es-task','Spain, army, contents of the course for engineers: vehicles, bridges and machines of the corps, building works, carpentry and masonry, chain saw, generator, safety with explosives','text','text','ES-BOE-22247'),
('pt-help','Portugal, army, plan for emergencies: engineer machines in the fight against forest fires and the repair of roads and buildings with military engineers','text','text','PT-EX-PAMEEX'),
('br-road','Brazil, December 2026: the army builds and paves 15 km of the BR-367 road in Minas Gerais for the federal road agency; 4.28 km finished; planned cost 97 million reais','15; 4.28; 97','km; BRL million','BR-DNIT-367'),
('br-esa','Brazil, army, career sergeants: 17 to 24 years, completed upper secondary school, written examination, medical inspection, fitness test','17; 24','age','BR-GOV-ESA'),
('in-lanka','India, help for Sri Lanka after a cyclone: 185 tonnes of bridge parts flown in with 44 engineers','185; 44','tonnes; engineers','IN-HCI-SB'),
('in-bridge','India, January 2026: the Corps of Engineers built a third Bailey bridge in Sri Lanka, 120 feet long, between Kandy and Ragala','120; 3','feet; bridges','IN-AIR-BB'),
('id-bridge','Indonesia, January 2026: an engineer battalion built a bridge in Aceh Tengah in 12 working days; it carries 15 tonnes and links two districts; steps: preparation, putting the frame together, placing, final test','12; 15','days; tonnes','ID-KDM-ZIP'),
('us-goal','United States Army, combat engineer: helps soldiers through rough ground and past obstacles, builds obstacles and defensive positions, finds dangers','text','text','US-GOARMY-12B'),
('us-ranks','United States Army, career map: 0 to 4 years private to specialist, 4 to 8 sergeant and team leader, 8 to 12 squad leader, 12 to 18 platoon sergeant; posts as driver of heavy vehicles, operator of bridge vehicles, instructor','4; 8; 12; 18','years','US-ACT-12B'),
('us-kinds','United States Army, engineer units: combat engineers, construction engineers for roads, airfields and buildings, topographic engineers for maps and terrain','3','kinds','US-UCCS-BR'),
('uk-course','Britain, army: 12 weeks of combat engineering at Minley after basic training: building bridges, demolitions, water supply; about 400 trainees at the time of the inspection','12; 400','weeks; trainees','UK-OFS-25'),
('uk-lift','Britain, trainee engineers at Minley learn to lift bridge sections safely into place so that people and heavy vehicles can cross','text','text','UK-OFS-25'),
('uk-math','Britain, inspection of Minley: trainees make good progress and are supported very well; recommended: more trainees who pass mathematics, more activities for those who recover from an injury','text','text','UK-OFS-25'),
('fr-diverq','France, army, diver of the engineers: calm, able to live with little comfort, physical resistance','text','text','FR-SENG-PLG'),
('nl-check','Netherlands, army, engineers: psychological test, medical examination and security check before the start','text','text','NL-WBD-GOO'),
('uk-trade','Britain, apprenticeship for soldiers who are combat engineers and tradespeople: level 3, 18 to 24 months; carpenter and joiner, bricklayer and concreter or building finisher; reading drawings, amounts of material, safety on the site, first aid; the skills can be used in civilian building; later versions exist','3; 18--24; 3','level; months; options','UK-SKE-0414'),
('sa-gap','Saudi Arabia: no official page on the training or pay of combat engineers could be read','none','text','SA-PSAU-GEN'),
('id-gap','Indonesia: no official page on the course of the engineer soldiers was read; the entry of soldiers in general is in soldier.md','none','text','ID-PP6'),
]
A='acaapay:in-reg-calc acaapay:in-msp acaapay:in-da scipay:in-l3'
pay=dict(enl())
pay.update({
'fr':fr('combeng:fr-pay'),
'nl':("Pay in the vacancy; then the scale of a soldier, one step a year, up to its top; the personal budget of 16.33~\\% left out.",[p((3000,3400),2026,'S','combeng:nl-field')]+[p(v,2026,'S','acaapay:nl-mil-ranks') for v in [(3075.23,3138.48),(3266.25,),(3392.74,)]]),
'pt':("Base pay by rank with the supplement for military conditions: soldier, corporal after two years, \\loc{cabo-adjunto} after five.",[pm(v,14,2026,'S','total',PT+' soldie:pt-rc') for v in [(1697.47,),(1764.86,1828.02),(1954.34,)]]+[pm((2080.66,),14,2026,'E','total',PT+' soldie:pt-rce','third position of a \\loc{cabo-adjunto} assumed','third pay position of a cabo-adjunto on a special contract assumed','PT-SRAP')]),
'br':("\\loc{Soldo} of an engaged soldier, then with a speciality course, then corporal; the year of compulsory service before it and bonuses left out.",[pm((1927,),13,2026,'S','base','acaapay:br-mil-sold'),pm((2103,),13,2026,'S','base','acaapay:br-mil-sold'),pm((2869,),13,2026,'E','base','acaapay:br-mil-sold','corporal assumed','rank of corporal assumed','BR-L15167'),pm((2869,),13,2026,'E','base','acaapay:br-mil-sold','corporal assumed','rank of corporal kept','BR-L15167')]),
'in':("\\loc{Agniveer} in the first four years, 30~\\% of it paid into a fund; then a regular soldier with military service pay and dearness allowance.",[p((30000,),2026,'S','acaapay:in-agni'),p((36500,40000),2026,'S','acaapay:in-agni')]+[p((v,),2026,'E',A,a,a+', with allowances of 5,200 rupees and 63 per cent','IN-PIB-DA26') for v,a in [(43847,'first cell of level 3 assumed'),(49552,'sixth cell of level 3 assumed')]]),
'id':("Basic pay by rank; allowances left out.",[p((1775000,),2024,'S','acaapay:id-mil'),p((1830900,1888200),2024,'S','acaapay:id-mil'),p((1947800,),2024,'E','acaapay:id-mil','second rank assumed','second rank with 4 years assumed','ID-PP6'),p((2204800,),2024,'E','acaapay:id-mil','third rank assumed','third rank with 10 years assumed','ID-PP6')]),
})
people=('combat engineers','practical, strong and handy; at home on a building site, careful with rules on safety','18/56/36, 46/80/63, 36/74/55, 28/64/46, 15/51/33',101,12,97,12)
prompt=('combat-engineers-temporary-bridge','Beside a small river on an overcast autumn day, five people in plain olive-green work clothing, plain grey helmets and work gloves put together the steel frame of a temporary bridge. In front, a woman of Central Asian appearance and a man of Polynesian appearance carry a steel panel together; a young man of Eastern European appearance knocks in a pin with a wooden mallet; an older man of West African appearance checks the level; a woman of South American appearance on the other bank holds a measuring tape. Muddy boots, wet grass, a plain dark green lorry with a small crane behind. Concentrated, friendly faces. No weapons, no explosives, no lettering, no numbers, no licence plates, no flags, no emblems.')
