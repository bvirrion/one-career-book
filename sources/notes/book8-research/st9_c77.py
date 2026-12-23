from h import *
from fin import fin
S='greenkeeper'; p='greenk'
c=C(S,p,'greenkeeper',77,intro="Pay counts from the first paid year on a golf course. Shared rows: `farmp`, `minw`, `indpay`, `veh`.\nCodes (not printed): O*NET-SOC 37-3011.00; ISCO-08 6113; SOC 2020 5114; ROME A1203; CBO 6220-10.\nNot read: legifrance.gouv.fr (403), legisocial.fr (certificate error on the first address, scrambled text on the second), legalnest.fr (robots.txt), monster.com, withdrawn golf posts in Riyadh and in Britain.")
s=c.src; r=c.row
s('FR-LAV-GOLF','L\'Aventure du vivant, job page, golf course gardener','https://www.laventureduvivant.fr/metiers/jardinier-de-golf')
s('FR-GOLF-CCN','Agreement of the golf branch (IDCC 2021), text with the table of classes','https://fiche-paie.fr/convention-collective/golf-2021/pdf')
s('FR-GOLF-PAY26','Golf (IDCC 2021), pay scale from 1 April 2026 (amendment 96 of 21 January 2026)','https://www.juristique.org/conventionnel/salaires-golf-2026')
s('FR-FC-39674','France compétences, RNCP39674, certificate of specialisation golf gardener and sports turf','https://www.francecompetences.fr/recherche/rncp/39674/')
s('FR-FC-41901','France compétences, RNCP41901, certificate of specialisation sports turf','https://www.francecompetences.fr/recherche/rncp/41901/')
s('NL-CAO-GOLF','Cao Golfbranche 2026--2027','https://zendesk.bcs.nl/hc/nl/article_attachments/33735463724562')
s('ES-MUR-GOLF','Agreement of golf courses and annexed services, Region of Murcia, 2023--2025','https://ccoo.app/')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: ANEFA and SETAAB','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('AS-CIG23','Asian Golf Industry Federation, first Certificate in Greenkeeping course in India, December 2023','https://agif.asia/2023/12/cigs-record-breaking-india-debut/')
s('AS-CIG24','Asian Golf Industry Federation, second course of the same class, May 2024','https://agif.asia/2024/05/certificate-in-greenkeepings-prestige-gathering/')
s('US-NAVY-GOLF','USAJOBS, greenskeeper at the golf course of Naval Base San Diego, October 2026','https://www.usajobs.gov/job/887454300')
s('US-SD-GREEN','City of San Diego, class specification, golf course greenskeeper, 2025','https://www.sandiego.gov/sites/default/files/2024-05/golf-course-greenskeeper.pdf')
s('US-SD-ASST','City of San Diego, class specification, assistant golf course superintendent, 2025','https://www.sandiego.gov/sites/default/files/2024-05/assist-golf-course-supt.pdf')
s('US-GCSAA25','GCSAA, Compensation and Benefits Report 2025, summary','https://test.gcsaa.org/career/compensation-report')
s('UK-BIGGA24','BIGGA, workforce salary survey 2024','https://www.bigga.org.uk/')
s('UK-NCS-GROUND','National Careers Service, groundsperson','https://nationalcareers.service.gov.uk/job-profiles/groundsperson')
s('VH-ID-KT','Government of East Kalimantan, minimum wages 2026, city of Balikpapan','')
D='/tmp/claude-1000/s/466890632937/scratchpad/book8/dl9/'
U={l.split('\t')[0]:l.split('\t')[2].strip() for l in open(D+'urls.txt') if l.count('\t')>=2}
c.S=[(k,t,{'UK-BIGGA24':U.get('k-uksurv',u),'ES-MUR-GOLF':U.get('k-murcia',u),'UK-NCS-GROUND':u}.get(k,u)) for k,t,u in c.S if k!='VH-ID-KT']
r('fr-job','France, golf gardener: machines (greens mower, spreader), mechanic, sprinkler technician; notions of agronomy; feeding; grass species by zone, fairway or green; weeds; holes for air in the soil; verticutting, which lifts the blades of grass; diseases and treatments; pests','list','text','FR-LAV-GOLF')
r('fr-cs','France, certificate golf gardener and sports turf, level 3: sowing and upkeep of grass, beds and pruning, machines; earthworks, drains, buried sprinklers, choice of grass mixtures, turf laid and lifted; works under the course manager (intendant); golf clubs, small courses of fewer than nine holes, landscape firms, towns','3; 9','level; holes','FR-FC-39674')
r('fr-cs2','France, certificate sports turf, level 4: plan of upkeep, current and special upkeep, renewal, water for natural and synthetic surfaces, laying a new pitch; entry with a landscape diploma of upper secondary level; also climate and drought','4','level','FR-FC-41901')
r('fr-class','France, golf agreement, classes: II holders of the golf gardener certificate; III confirmed skills; IV technicians, specialised golf gardener; V certified course manager (intendant de terrain de golf), who leads a service; VI and VII managers','II; III; IV; V; VI; VII','groups','FR-GOLF-CCN')
r('fr-pay','France, golf agreement, a month from 1 April 2026 for 35 hours: I 1,883; II 1,900; III 1,975; IV 2,137; V 2,380; VI 3,032; VII 3,586','1883; 1900; 1975; 2137; 2380; 3032; 3586','EUR a month','FR-GOLF-PAY26')
r('fr-hol','France, golf agreement: overtime of gardeners on a public holiday lasts from two to five hours and is paid double or given back as time off; the weekly rest may fall on another day than Sunday','2; 5','hours','FR-GOLF-CCN')
r('nl-def','Netherlands, golf agreement 2026--2027, groups: apprentice greenkeeper 2; greenkeeper 3; assistant head greenkeeper 4; head greenkeeper 5','2; 3; 4; 5','groups','NL-CAO-GOLF')
r('nl-pay','Netherlands, golf agreement, a month from 1 January 2026 for 40 hours, start and end: group 3 2,559.72 and 3,106.48; 4 2,659.68 and 3,749.20; 5 3,205.39 and 5,045.86; each year 2 % more for work at the level of the job, until the end amount','2559.72; 3106.48; 2659.68; 3749.20; 3205.39; 5045.86; 2','EUR a month; %','NL-CAO-GOLF')
r('nl-yr','Calculation from greenk:nl-pay: 2,559.72 with 2 % a year: after 2 years 2,663.13, after 3 2,716.40, after 5 2,826.14, after 10 the end amount 3,106.48; at the start the legal minimum of July 2026 for 40 hours, 14.99 x 40 x 52 / 12 = 2,598.27','2598.27; 2663.13; 2716.40; 2826.14; 3106.48','EUR a month','NL-CAO-GOLF')
r('nl-time','Netherlands, golf agreement: at least 17 free weekends a year; at most 60 hours a week; safety clothes, safety shoes and ear plugs are compulsory for the greenkeeper; a table of frost, snow and rain says when the course cannot be worked on','17; 60','weekends; hours','NL-CAO-GOLF')
r('es-pay','Spain, Region of Murcia, golf agreement 2025, a month: gardener 1,197.53; specialist gardener 1,216.77; first-class specialist gardener, mower and tractor driver 1,243.45; skilled maintenance specialist 1,269.00; course manager (jefe de campo) 1,609.28; three extra payments a year','1197.53; 1216.77; 1243.45; 1269.00; 1609.28; 3','EUR a month','ES-MUR-GOLF')
r('es-yr','Calculation from greenk:es-pay, 15 payments: 17,962.95; 18,251.55; 18,651.75; 19,035.00','17962.95; 18251.55; 18651.75; 19035.00','EUR a year','ES-MUR-GOLF')
r('as-cig','Asia, Certificate in Greenkeeping, first class in India, near Delhi, December 2023: 24 students instead of the usual 20 because of the demand, from 17 Indian clubs, one Sri Lankan and one Saudi club; three stages at three courses','24; 20; 17; 3','students; clubs; stages','AS-CIG23; AS-CIG24')
r('as-cig2','Asia, the same class at Bengaluru, May 2024: 23 students; lessons by agronomists of a turf institute; machines, fertilisers and chemicals; no rain there for more than five months, so water and growing degree days were discussed','23; 5','students; months','AS-CIG24')
r('us-navy','United States, golf course of Naval Base San Diego, October 2026: 21.32 to 23.11 an hour, 35 to 40 hours a week, permanent; tees, fairways, bunkers, greens, flags; helps to diagnose diseases of grass; must know soils, chemicals, machines, diseases and pests; guides less experienced staff','21.32-23.11; 35-40','USD an hour; hours','US-NAVY-GOLF')
r('us-yr','Calculation, 2,080 hours: 21.32 = 44,345.60; 23.11 = 48,068.80','44345.60; 48068.80','USD a year','US-NAVY-GOLF')
r('us-sd','United States, city of San Diego, golf greenskeeper: precise mowing, aerating, verticutting, top dressing, dragging; overseeding, feeding; sprays; builds and renews drains; repairs sprinklers; keeps simple records and the etiquette of the game; six months of practice on a golf course or a year in grounds maintenance','6; 1','months; years','US-SD-GREEN')
r('us-sdas','United States, city of San Diego, assistant superintendent: daily tour of the course, programmes for the sprinklers, rosters, estimates, orders, chemicals, preparation of tournaments; two years on a golf course, or one and two years elsewhere; state certificate for applying pesticides','2; 1; 2','years','US-SD-ASST')
r('us-gcsaa','United States 2025, averages of the superintendents\' association: superintendent 121,238, 10.6 % more than in 2023; assistant 62,184; equipment manager 68,154; superintendents are 47.1 years old and have held such a post for 15.9 years','121238; 10.6; 62184; 68154; 47.1; 15.9','USD a year; %; years','US-GCSAA25')
r('uk-pay','United Kingdom 2024, averages of the greenkeepers\' association survey: apprentice 20,447; unqualified 23,097; assistant 25,526; senior 28,287; first assistant 29,750; deputy 32,784; head greenkeeper 37,917; course manager 48,883; south of England the highest','20447; 23097; 25526; 28287; 29750; 32784; 37917; 48883','GBP a year','UK-BIGGA24')
r('uk-surv','United Kingdom 2024, same survey, 370 answers: 7.6 greenkeepers a course, 5.5 in 2019; 69 % short of staff; 25 % looked for staff in vain; 75 % hired somebody with less skill than wished; 73 % of clubs have a training budget; 55 % no mechanic of their own','370; 7.6; 5.5; 69; 25; 75; 73; 55','answers; persons; %','UK-BIGGA24')
r('uk-mood','United Kingdom 2024, same survey: 41 % feel positive about the future, 34 % stressed, 42 % too little appreciated; 41 % of those who lost applicants named more sociable hours elsewhere','41; 34; 42; 41','%','UK-BIGGA24')
r('uk-ncs','United Kingdom, groundsperson: 39 to 42 hours, evenings and weekends; degrees in turfgrass science or sports turf, colleges, apprenticeships sports turf operative and golf greenkeeper level 2, sports turf technician level 3, near two years; volunteering at a club; checks of criminal records where children play','39-42; 2; 3; 2','hours; level; years','UK-NCS-GROUND')
r('uk-ncs2','United Kingdom, groundsperson: sows, feeds, waters, mows; weeds, diseases, pests; repairs damage; racecourse turf, fences; marks lines, cuts holes, sets goals and flags; also hybrid and artificial pitches; next: supervisor, head, facility manager, repair or sale of machines','list','text','UK-NCS-GROUND')
r('uk-app','England, greenkeeper apprentices, two advertisements on the day of access: 16,224 and 16,640 a year','16224; 16640','GBP a year','UK-NCS-GROUND')
r('uk-min',f'Calculation from minw:uk-nlw, 40 hours a week and 52 weeks: 12.71 x 2,080',f'{12.71*2080:.2f}','GBP a year','UK-NCS-GROUND')
b=3856694; q=[round(b*x) for x in (1.0315,1.0640,1.1677)]
r('id-bpp',f'Calculation from refop:id-bpp, general minimum 2026 of the city of Balikpapan, {b:,}, times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,}' for x in q),f'{b}-{q[2]}','IDR a month','RF-ID-KALTIM')
r('in-l4','India, central matrix, level 4, first cell','25500','INR a month','IN-7CPC-NII')
four(c,'fr',(1900,1975,2137,2380),'month',12,2026,'AAAA','greenk:fr-pay greenk:fr-class','Golf agreement: groups II, III, IV and, after ten years, V, that of the certified course manager.')
four(c,'nl',(2598.27,(2663.13,2716.40),2826.14,3106.48),'month',12,2026,'SAAA','greenk:nl-yr greenk:nl-pay minw:nl-hour','Golf agreement, greenkeeper, group 3, 40 hours; at the start the legal minimum; holiday allowance left out.')
four(c,'es',(17962.95,18251.55,18651.75,19035),'year','',2025,'AAAA','greenk:es-yr greenk:es-pay','Golf agreement of the Region of Murcia 2025; no national one was found.')
four(c,'pt',(938,959,959,1011),'month',14,2026,'EEEE','greenk:pt-pay farmp:pt-anefa','Golf is not named in an agreement read; contractors for forestry, farming and environment.',('gardeners assumed','garden and machine operators assumed','garden and machine operators assumed','general foreman assumed'),desc=('class of gardeners (greenk:pt-pay), assumed','class of garden and machine operators, assumed','the same class, assumed','general foreman, assumed for a head greenkeeper'),src='PT-BTE26',unit='EUR a month')
r('pt-pay','Portugal, contractors for forestry, farming and environment 2026: gardeners 938; garden and machine operators 959; general foreman 1,011','938; 959; 1011','EUR a month','PT-BTE26')
four(c,'br',(1884.75,2105.34,2443,2972),'month',13,2026,'EEEE',('farmp:br-rs','farmp:br-pr','farmp:br-cna','farmp:br-cna'),'No pay of golf clubs found; regional minima and the mean in agribusiness.',('regional minimum of the south assumed','regional minimum of Paraná assumed','mean of the self-employed in agribusiness','mean of employees in agribusiness'),desc=('regional minimum of Rio Grande do Sul, group with farming and tourism (farmp:br-rs)','regional minimum of Paraná, farm workers (farmp:br-pr)','mean of the self-employed in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12896,15262),(13988,16562),(15262,18330),25500),'month',12,2026,'EEEE',('farmp:in-month',)*3+('greenk:in-l4',),'Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','skilled class assumed','highly skilled class assumed','level 4 of the central matrix assumed'),desc=('semi-skilled class of the farm minimum (farmp:in-month), assumed for a machine operator','skilled class, assumed','highly skilled class, assumed','level 4 of the central matrix, first cell (greenk:in-l4), assumed for a head greenkeeper of a public course'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(b,)+tuple(q),'month',12,2026,'SEEE',('refop:id-bpp',)+('greenk:id-bpp indpay:id-sen',)*3,'Legal minimum of the city of Balikpapan, first year of work.',('',)+('minimum of the city times the seniority of the civil service',)*3,desc=('',)+('minimum of the city times the seniority growth of the civil service (greenk:id-bpp)',)*3,src='RF-ID-KALTIM',unit='IDR a month')
four(c,'sa',((3000,3560),(3250,3890),(3560,4385),(4280,5305)),'month',12,2026,'EEEE',('indpay:sa-a indpay:sa-b farmp:sa-ord','indpay:sa-a indpay:sa-b farmp:sa-ord','indpay:sa-b farmp:sa-ord','indpay:sa-c farmp:sa-ord'),'Pay table of government wage earners, ordinary group and craftsmen; for Saudi nationals only.',('class A to class B at the start','the same after two years','class B, at the start to five years','class C, at the start to five years'),desc=('from class A (indpay:sa-a) to class B (indpay:sa-b), first step','the same two classes after two years','class B, first step to five years','class C, first step to five years'),src='IP-SA-WAGE',unit='SAR a month')
four(c,'us',(44345.60,48068.80,(48068.80,58430),62184),'year','',2026,'SSEG',('greenk:us-navy greenk:us-yr','greenk:us-navy greenk:us-yr','greenk:us-yr farmp:us-w3','greenk:us-gcsaa'),'One naval base near San Diego, then the average of assistant superintendents (2025).',('','','from the top of the navy post to the median of landscaping supervisors',''),desc=('','','from the top rate of the navy post (greenk:us-yr) to the median of landscaping supervisors (farmp:us-w3)',''),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(26436.80,28287,(29750,32784),37917),'year','',2024,'SGGG',('greenk:uk-min minw:uk-nlw','greenk:uk-pay','greenk:uk-pay','greenk:uk-pay'),'Legal minimum of 2026 for 40 hours; then senior, first assistant or deputy, and head greenkeeper in the survey of 2024.')
d=dict(slug=S,title='Greenkeeper',no=77,prefix=p,codes='O*NET-SOC 37-3011.00; ISCO-08 6113; SOC 2020 5114; ROME A1203; CBO 6220-10',art='a greenkeeper',plural='greenkeepers',
img='greenkeeper-dawn',cap='The greens are cut before the first players arrive.',
glance=[('The job','Grows and prepares turf for sport, above all on golf courses.','greenk:fr-job, greenk:us-sd'),
('Route in','A turf certificate or apprenticeship; some start as summer help.','greenk:fr-cs, greenk:uk-ncs'),
('Licence','None for the job; a certificate for spraying, compulsory for a deputy in San Diego.','greenk:us-sdas, farmst:fr-certi'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','35 to 42 a week, with weekends in turn.','greenk:us-navy, greenk:uk-ncs, greenk:nl-time'),
('Employers','Golf clubs, landscape firms, towns, sports clubs, racecourses.','greenk:fr-cs, greenk:uk-ncs2')],
job=[("Grass is a playing surface, and the greenkeeper makes it. On a golf course that means greens where a ball rolls true, tees that recover from the clubs, and fairways, bunkers, paths and trees around them.",'greenk:fr-job, greenk:us-navy, greenk:us-sd'),
('Mowing.',"Every zone has its own grass, machine and height. Greens are cut with a special mower that takes off very little.",'greenk:fr-job, greenk:us-sd'),
('Air for the roots.',"Players and mowers press the soil together. Machines punch holes into it, slit the turf upright and lift the blades that lie flat. Sand is then dragged over the surface.",'greenk:fr-job, greenk:us-sd'),
('Water.',"Buried sprinklers with a programme for each zone. The greenkeeper sets them, finds the leak and mends it.",'greenk:fr-cs, greenk:us-sdas, greenk:us-sd'),
('Disease.',"A patch that changes colour can be a disease, a pest or thirst. The crew learns to recognise what is wrong with the grass, and which treatment is allowed.",'greenk:us-navy, greenk:fr-job'),
('Building.',"Drains are dug, tees rebuilt, turf is cut out, moved and laid again.",'greenk:fr-cs, greenk:us-sd'),
('The game itself.',"Holes are cut at a new place, flags and markers moved, sand raked. On other grounds it is lines, goals and nets.",'greenk:uk-ncs2, greenk:us-navy'),
('Machines.',"Mowers, spreaders and sprayers need daily care. In more than half of the British clubs asked there is no mechanic, which leaves a good part of it to the crew.",'greenk:uk-surv, greenk:fr-job'),
('Before a tournament.',"The weeks before one are planned backwards from the first day of play. Schedules, supplies and the hardest tasks are then in the hands of the assistant superintendent.",'greenk:us-sdas'),
('Looking ahead.',"The newer French certificate for sports turf puts climate first: too much or too little water on a pitch, and more people who want to use it.",'greenk:fr-cs2c'),
('Other grounds.',"Football and rugby pitches, tennis, hockey, racecourses. Some surfaces today are half plastic or all plastic, and need care too.",'greenk:uk-ncs2'),
('The rest of the course.',"Flower beds, hedges, young trees, footpaths: a golf course is also a park.",'greenk:fr-cs, greenk:us-sd')],
people='30/66/46, 46/82/64, 28/64/44, 36/74/56, 22/58/40',reason=(94,13,97,12),why='spotting patterns in turf and keeping machines exact; close to the gardener and the arborist',
day=[('5.10.',"Dark, 6 degrees, dew. Head torch, coffee, the list on the shed wall: greens one to nine.",'greenk:us-sd, greenk:uk-ncs'),
('5.25.',"The mower hums out in straight lines, today from north to south. Yesterday it was east to west.",'greenk:us-sd'),
('6.40.',"Seventh green. A brown patch, a hand wide, soft at the edge. Knife, plug of turf, plastic bag.",'greenk:us-navy, greenk:fr-job'),
('7.15.',"New hole on the fourth, five paces from the edge. The old one is filled and pressed. In a week nobody will see it.",'greenk:uk-ncs2'),
('7.30.',"``Fore!'' First group. Engines off while they putt.",'greenk:us-sd'),
('9.30.',"Shed. A blade has met a stone. Grinding wheel, sparks, ear plugs.",'greenk:uk-surv, greenk:nl-time'),
('11.00.',"Sprinkler nineteen rains on the car park. The members' car park.",'greenk:us-sd, greenk:us-sdas'),
('13.30.',"The head greenkeeper bends over the brown patch and nods. No spraying yet. Look again tomorrow, at five.",'greenk:fr-class, greenk:us-navy')],
routes=[("A summer on a golf course is a common test for both sides. After it come certificates that are taught between the shed and the classroom.",'greenk:us-sd, greenk:uk-ncs, greenk:fr-cs'),
('Certificate for golf turf.',"The French one stands on the first rung of vocational diplomas and asks for an earlier certificate in gardening or landscape work. It places its holder in the second class of the golf agreement.",'greenk:fr-cs, greenk:fr-class'),
('One rung higher.',"A second French certificate, for all sports turf, follows upper secondary school in landscaping. It teaches planning, renewal of worn pitches and how to use less water.",'greenk:fr-cs2'),
('Apprenticeship.',"Britain has one named golf greenkeeper and two for sports turf. Each lasts about two years.",'greenk:uk-ncs'),
('Degree.',"Turfgrass science and sports turf management can be studied at British universities. They lead towards the post of course manager.",'greenk:uk-ncs'),
('Asia.',"A certificate in greenkeeping is taught in three stages at three different golf courses. The first Indian class met near Delhi in December 2023 and in Bengaluru five months later.",'greenk:as-cig, greenk:as-cig2'),
('From other work.',"San Diego takes a year of ordinary grounds maintenance in place of six months of golf.",'greenk:us-sd'),
('Volunteers.',"Small sports clubs are glad of help with lines and mowing. The British careers service suggests it as a beginning.",'greenk:uk-ncs'),
('What is learned.',"Grasses and their mixtures, soil and drainage, sprinklers, machines, diseases, and enough of the rules of golf not to walk across a line of putt.",'greenk:fr-cs, greenk:us-sd')],
fig1=routes(['Compulsory\\\\ school','Gardening\\\\ certificate','Season on\\\\ a course','Certificate in\\\\ golf turf','Greenkeeper','Deputy or\\\\ head','Course\\\\ manager']),
fig1led='greenk:fr-cs, greenk:fr-class, greenk:us-sd, greenk:us-sdas',fig1cap='Usual routes onto the course.',
rt=dict(fr=(r"\loc{Certificat de spécialisation Jardinier de golf}",'apprenticeship or adult course','a first gardening diploma','greenk:fr-cs'),
nl=("apprentice greenkeeper at a course",'in steps','lower secondary school','greenk:nl-def'),
es=(r"\loc{Técnico en Jardinería y Floristería}, also for sports fields",'2,000 hours','lower secondary certificate, or test from 17','gardn:es-tp'),
pt=("practice at a course or with a contractor",'on the job','compulsory school','greenk:pt-pay'),
br=("practice at a club",'on the job','none','farmp:br-rs'),
**{'in':("Certificate in Greenkeeping, for club staff",'three stages','a post at a club','greenk:as-cig')},
id=("practice at a course",'on the job','none','refop:id-bpp'),
sa=("practice; the Asian certificate, for club staff",'three stages','a post at a club','greenk:as-cig'),
us=("on-the-job training; turf courses",'6 months','none by law','greenk:us-sd'),
uk=("golf greenkeeper apprenticeship",'about 2 years','some GCSEs','greenk:uk-ncs')),
sel=[("Clubs look for people more often than people look for clubs. The training places in Asia are the exception.",'greenk:uk-surv, greenk:as-cig'),
('Britain.',"69 per cent of those asked in 2024 said their course was short of staff. One club in four had searched during the year and found nobody.",'greenk:uk-surv'),
('Taken with less.',"Three in four who hired took somebody with less skill than they had hoped for.",'greenk:uk-surv'),
('India.',"The first class was planned for 20. So many clubs applied that it was raised to 24, from 17 Indian clubs and one each in Sri Lanka and Saudi Arabia, and still not everybody got in.",'greenk:as-cig'),
('San Diego.',"Six months on a golf course for a greenkeeper. For the assistant superintendent two years, and a state certificate for applying pesticides.",'greenk:us-sd, greenk:us-sdas'),
('France.',"The sports-turf certificate is open to holders of a landscape diploma of upper secondary level.",'greenk:fr-cs2'),
('Where children play.',"British clubs and schools check the criminal record of ground staff first.",'greenk:uk-ncs')],
st=dict(fr=('Agricultural training centres','no figure found','greenk:fr-cs'),
nl=('Golf courses with a vocational college','--','greenk:nl-def'),
es=('Training centres','--','gardn:es-tp'),
pt=('none found','--','greenk:pt-pay'),
br=('none found','--','farmp:br-rs'),
**{'in':('Certificate in Greenkeeping, first class','24 students, more clubs than places','greenk:as-cig')},
id=('none found','--','refop:id-bpp'),
sa=('The same certificate','one Saudi club in the class of 2023','greenk:as-cig'),
us=('City golf courses, San Diego','6 months of practice','greenk:us-sd'),
uk=('Colleges and clubs','a quarter of clubs searched in vain','greenk:uk-surv')),
meas="Pay before tax of employees on golf courses. The Spanish row is one region, the first American ones a single naval base, and the British survey is from 2024. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('France.',"Golf has an agreement of its own with seven groups. A gardener with the golf certificate starts in the second, \\eur{1900} a month; the certified course manager stands in the fifth or above, from \\eur{2380}.",'greenk:fr-pay, greenk:fr-class'),
('The Netherlands.',"The greenkeeper's group starts under the legal minimum of July 2026 and grows by 2 per cent a year for good work, up to \\eur{3106.48} for 40 hours. A head greenkeeper can reach \\eur{5045.86}.",'greenk:nl-pay, greenk:nl-yr'),
('Murcia.',"A golf region with a table for golf alone. From the plain gardener to the skilled maintenance worker it is only 71 euros a month; the course manager has \\eur{1609.28}.",'greenk:es-pay, greenk:es-dif'),
('United Kingdom.',"Averages of 2024: assistant \\gbp{25526}, head greenkeeper \\gbp{37917}, course manager \\gbp{48883}. The south of England pays most.",'greenk:uk-pay'),
('United States.',"The average superintendent earned \\usd{121238} in 2025, a tenth more than two years before. An assistant had about half of that, and the person in charge of the machines \\usd{68154}.",'greenk:us-gcsaa'),
('At the naval base.',"\\usd{21.32} to \\usd{23.11} an hour for a permanent greenkeeper near San Diego.",'greenk:us-navy'),
('Learners.',"Two English golf clubs offered apprentices \\gbp{16224} and \\gbp{16640} a year on the day of access. The survey average for all apprentices was \\gbp{20447}.",'greenk:uk-app, greenk:uk-pay'),
('Weak spots.',"No golf pay was found for Portugal, Brazil, India, Indonesia and Saudi Arabia. The rows show gardening classes, regional minima and public tables.",'greenk:pt-pay, farmp:br-rs, farmp:in-month, refop:id-bpp, farmp:sa-ord')],
cond=[('Early.',"Work follows the players: evenings and weekends in Britain, and in France the weekly day of rest may fall on a weekday.",'greenk:uk-ncs, greenk:fr-hol'),
('Free weekends.',"At least 17 a year are guaranteed in the Netherlands.",'greenk:nl-time'),
('Weather.',"The Dutch agreement has a table of frost, snow and rain that decides when a course cannot be worked on.",'greenk:nl-time'),
('Holidays.',"French gardeners who work extra on a public holiday are paid double, or get the hours back twice over.",'greenk:fr-hol'),
('Protection.',"Safety clothes, safety shoes and ear plugs are compulsory on Dutch courses.",'greenk:nl-time'),
('Chemicals.',"Fertiliser and sprays are part of the job, and so are the rules for them.",'greenk:us-sd, greenk:us-sdas'),
('The team.',"A British course has 7.6 greenkeepers on average. In 2019 it was 5.5.",'greenk:uk-surv'),
('Mood.',"41 per cent of British greenkeepers are hopeful about the future, 34 per cent feel under stress, and 42 per cent think their work is not seen.",'greenk:uk-mood'),
('Drought.',"When the class met in Bengaluru, no rain had fallen there for five months. How to keep turf alive with little water was what the students asked about.",'greenk:as-cig2'),
('With whom.',"The greenkeeper answers to the course manager and mostly works in a team. A skilled one does a bit of everything: machines, plants, pipes.",'greenk:fr-cst'),
('Training.',"73 per cent of British clubs set money aside for it.",'greenk:uk-surv')],
fig2=moves(['Apprentice','Greenkeeper','Deputy','Head or course\\\\ manager'],['Machine\\\\ workshop','Turf and machine\\\\ sales','Landscape\\\\ firm','Stadium\\\\ pitches']),
fig2led='greenk:nl-def, greenk:uk-pay, greenk:uk-ncs2',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Deputy.',"Tours the course every day, plans rosters and sprinkler programmes, orders seed and sand, prepares tournaments.",'greenk:us-sdas'),
('Head greenkeeper or superintendent.',"American superintendents are 47 on average and have held such a post for almost 16 years.",'greenk:us-gcsaa'),
('Course manager.',"In France certified separately, with a place among the technicians or the managers of the agreement.",'greenk:fr-class'),
('Workshop.',"Whoever likes engines more than grass becomes the mechanic of a course, or repairs and sells mowers for a dealer.",'greenk:uk-ncs2, greenk:us-gcsaa'),
('Whole sports grounds.',"From one pitch to a sports centre with halls, staff and a budget.",'greenk:uk-ncs2'),
('Specialists.',"The French agreement has a place for the specialised golf gardener, among the technicians, two groups above the beginner.",'greenk:fr-class'),
('Building pitches.',"Landscape firms lay new pitches and courses, and hire people who know what will grow on them.",'greenk:fr-cs, greenk:fr-cs2')],
rel=[r"\textbf{Gardener and groundskeeper} (\cref{ch:gardener}): many plants instead of one.",r"\textbf{Landscape gardener} (\cref{ch:landscape-gardener}): builds the ground under the turf.",
r"\textbf{Agronomist} (\cref{ch:agronomist}): soil and feeding, on fields.",r"\textbf{Plant scientist} (\cref{ch:plant-scientist}): why grass falls ill, and what helps it.",
r"\textbf{Horticulturist} (\cref{ch:horticulturist}): plants beyond grass."],
prompt="""A greenkeeper of about twenty-eight, of East African appearance, in a plain grey fleece, work trousers and safety boots, walks behind a small cylinder mower across a golf green at dawn, straight stripes in the dew, a plain yellow flag, low mist and dark pines behind.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('es-dif','Calculation from greenk:es-pay: 1,269.00 less 1,197.53','71.47','EUR a month','ES-MUR-GOLF')
r('fr-cs2c','France, certificate sports turf, reasons for the new version: climate change, drought or excess of water on pitches, more people who practise sport','list','text','FR-FC-41901')
r('fr-cst','France, golf gardener: under the responsibility of the course manager, mostly in a team; a skilled one takes part in all activities','list','text','FR-FC-39674')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
