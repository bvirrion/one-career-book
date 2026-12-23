from h import *
from fin import fin
S='stable-hand'; p='stabh'
c=C(S,p,'groom and stable hand',70,intro="Pay counts from the first paid year in a stable. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scipay`, `scist`.\nCodes (not printed): O*NET-SOC 39-2021.00, 39-2011.00; ISCO-08 5164, 9212; SOC 2020 6129; ROME A1501; CBO 6231.\nNot read: naors.co.uk (closed by robots.txt), jobs and pay pages behind forms.")
s=c.src; r=c.row
L='L\'Aventure du vivant (French Ministry of Agriculture), job page, '; U='https://www.laventureduvivant.fr/metiers/'
s('FR-LAV-LAD',L+'groom and stable hand',U+'soigneur-ou-lad-ou-palefrenier')
s('FR-LAV-ECU',L+'head of a stable',U+'responsable-decurie')
s('FR-LAV-EQUI',L+'worker on a stud farm',U+'agent-delevage-equin')
s('FR-JUR-EQ26','Juristique, minimum pay in riding centres from 1 February 2026 (amendment 6 of 20 January 2026, agreement IDCC 7026)','https://www.juristique.org/conventionnel/salaires-centres-equestres-2026')
s('FR-JUR-HI26','Juristique, minimum pay in racing stables and other horse businesses from 1 March 2026 (amendment 12 of 18 March 2026, IDCC 7026)','https://www.juristique.org/conventionnel/salaires-personnels-activites-hippiques-2026')
s('NL-DH08','Function profile DH.08, worker in a horse farm (LTO, FNV, CNV)','https://cnvstorageprd.blob.core.windows.net/media/documents/hwsbwf4vmedewerker_paardenhouderij.pdf')
s('UK-NCS-GROOM','National Careers Service, horse groom','https://nationalcareers.service.gov.uk/job-profiles/horse-groom')
s('UK-NCS-RTR','National Careers Service, racehorse trainer','https://nationalcareers.service.gov.uk/job-profiles/racehorse-trainer')
s('UK-NHC-GR','National Horseracing College, racing groom, pay, benefits and support','https://www.thenhc.co.uk/racing-groom-pay-benefits-and-support/')
s('ES-TODOFP-EQ','TodoFP (Spanish Ministry of Education), Técnico en Actividades Ecuestres','https://www.todofp.es/que-estudiar/familias-profesionales/agraria/actividades-ecuestres.html')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: farmers of Baixo Alentejo and SETAAB; ANEFA and SETAAB; farm cooperatives','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('SA-IRSHAD-HB','Human Resources Development Fund, careers guide, horse breeder','https://irshad.hrdf.org.sa/en/careers/search-job/4120')
s('IP-SA-WAGE','Ministry of Human Resources, pay table of government wage earners','https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-work','France, groom: employed in stud farms, riding centres, racing stables; looks after the stable and grounds, grooms, feeds, litter, usual health care, notices unusual behaviour, gives prescribed treatment, presents and transports horses, takes part in training and breaking in, receives the public and explains the safety rules','list','text','FR-LAV-LAD')
r('fr-work2','France, groom: upkeep of stable, harness, tractor, pastures and surroundings; watches the stocks, keeps the registers, reports; organises the work alone under a superior; identifies a horse by looks, build, gait, state, behaviour and faults; next steps: head of a breeding farm or breeder','list','text','FR-LAV-LAD')
r('fr-head','France, head of a stable: post open after seven years as a groom or with a recognised qualification; breaking in, share-out of the work, state of the buildings, care, stocks, medicine cupboard, guidance of beginners','7','years','FR-LAV-ECU')
r('fr-stud','France, stud farm worker: rations by type and work of the horse, daily check of health, parasites, boxes, watches the legs and shoes and calls the farrier, records; seasonal help at mating and foaling','list','text','FR-LAV-EQUI')
r('fr-pay','France, riding centres from February 2026, an hour: groom, coefficient 103, 12.10; rider and groom 12.13; groom in charge of the stable 12.73; teacher 13.90 and 15.87; director 20.38; the first figures lie below the legal minimum of 12.51, which applies instead','12.10; 12.13; 12.73; 13.90; 15.87; 20.38','EUR an hour','FR-JUR-EQ26')
r('fr-race','France, racing stables and other horse businesses from March 2026, an hour: from 12.04 (coefficient 100) to 12.71 (125), 13.20 (140), 14.16 (150), 19.42 (380)','12.04; 12.71; 13.20; 14.16; 19.42','EUR an hour','FR-JUR-HI26')
r('nl-dh08','Netherlands, worker in a horse farm, function group E: breaks in and trains young horses by schedule, walking in hand, lunging, getting them used to blanket and saddle; cleans and disinfects boxes, removes manure, leads and transports, feeds, helps with treatment, notices unusual behaviour; dust, smell, dirt, damp, changes of temperature, force; injuries by slipping, aggression, lifting, crushing, infection','E','group','NL-DH08')
r('uk-groom','United Kingdom, groom: 16,000 at the start to 28,000 with experience, 37 to 40 hours, evenings, weekends and holidays; feeding, mucking out, tacking up, brushing, clipping, cleaning tack; apprenticeships of level 2 and 3, one to two years; racing schools at Newmarket and Doncaster with courses of 6 to 18 weeks; some employers give housing; own transport may be needed','16000-28000; 37-40; 6-18','GBP a year; hours; weeks','UK-NCS-GROOM')
r('uk-race','United Kingdom, racing stables: 45 to 48 hours a week, early mornings; for a trainer\'s licence among other things five years in a racing yard and a diploma','45-48; 5','hours; years','UK-NCS-RTR')
r('uk-nhc','United Kingdom, racing grooms employed by licensed trainers: 40-hour week, overtime at time and a half; 30 days of leave with the eight public holidays in the first year, more after one and after five years; time off for Sundays and late returns; payments for Sunday racing, nights away and racing abroad; minimum rates by age, qualification and experience, renewed each 1 April by trainers and union; pool money, a share of prize money, paid each quarter; turned-out prizes of 30 to 300; workplace pension; deduction for housing limited; accident scheme; free occupational health service; round-the-clock support line','40; 1.5; 30; 30-300','hours; times; days; GBP','UK-NHC-GR')
r('es-eq','Spain, vocational course in riding activities: jobs as worker in horse breeding, in care and handling of horses and their stables, in breaking in colts, assistant farrier, camp instructor, guide on horseback','list','text','ES-TODOFP-EQ')
r('pt-eq','Portugal, Baixo Alentejo agreement: horse keeper and breaker, level 3, 975 a month; technician in horse management, level 2, 1,023; with 9.50 more after each five years: 984.50; 994','975; 1023; 984.50; 994','EUR a month','PT-BTE26')
r('sa-gr','Calculation from farmp:sa-crf and indpay:sa-b, indpay:sa-c, indpay:sa-d for a groom with five years of school: class B 3,560 at the start, 3,890 after two years; class C from the third year 4,280, after five years 4,690; class D from the sixth year 5,150, after ten years 6,130','3560; 3890; 4280; 4690; 6130','SAR a month','IP-SA-WAGE')
r('sa-hb','Saudi Arabia, careers guide of the state fund: horse breeder and stable worker as occupations of their own','text','text','SA-IRSHAD-HB')
a=2570000; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-ska','Calculation from indpay:id-jt-dist (minimum of the city of Surakarta, 2,570,000) and indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'2570000-{ids[2]}','IDR a month','IP-ID-JT')
four(c,'fr',(12.51,12.51,(12.51,12.73),12.73),'hour',1820,2026,'SSEA',('stabh:fr-pay minw:fr-smic','stabh:fr-pay minw:fr-smic','stabh:fr-pay','stabh:fr-pay stabh:fr-head'),'Agreement for riding centres, groom, raised to the legal minimum; after seven years in charge of the stable.',('','','legal minimum to head of the stable assumed',''),desc='legal minimum to groom in charge of the stable (stabh:fr-pay), assumed',src='FR-JUR-EQ26',unit='EUR an hour')
four(c,'nl',(2756.40,(2913.80,2992.60),3150.50,3150.50),'month',12,2026,'AAAA','farmp:nl-pd stabh:nl-dh08','Agreement for livestock farms, function "worker in a horse farm", group E; holiday allowance left out.')
four(c,'es',(17094,17094,17948.70,18803.40),'year','',2026,'AAEE','farmp:es-av farmp:es-avc','Farm agreement of the province of Ávila, stockman without qualification.',('','','supplement of 5 per cent after four years counted on top','two supplements counted on top'),desc=('','','group 6 with one supplement of 5 per cent on top of the legal minimum (farmp:es-avc)','group 6 with two supplements (farmp:es-avc)'),src='ES-AVILA-CAMPO',unit='EUR a year')
four(c,'pt',(975,975,984.50,994),'month',14,2026,'AAAA','farmp:pt-al stabh:pt-eq','Agreement of the farmers of Baixo Alentejo, horse keeper and breaker; 14 payments, meal allowance left out.')
four(c,'br',(1884.75,1884.75,2443,(2443,2972)),'month',13,2026,'SSEE',('farmp:br-rs','farmp:br-rs','farmp:br-cna','farmp:br-cna'),'Regional minimum of Rio Grande do Sul, which names riding establishments.',('','','mean of the self-employed in agribusiness','from the mean of the self-employed to that of employees'),desc=('','','mean of the self-employed in agribusiness (farmp:br-cna)','from the mean of the self-employed to that of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12636,13962),(12636,13962),(12896,15262),(12896,15262)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('unskilled class assumed','unskilled class assumed','semi-skilled class assumed','semi-skilled class assumed'),desc=('legal minimum of the unskilled class (farmp:in-month), assumed','the same','legal minimum of the semi-skilled class, assumed','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,*ids),'month',12,2026,'SEEE',('indpay:id-jt-dist','stabh:id-ska','stabh:id-ska','stabh:id-ska'),'Legal minimum of the city of Surakarta, first year of work.',('','minimum of the city times the seniority of the civil service','minimum of the city times the seniority of the civil service','minimum of the city times the seniority of the civil service'),desc='minimum of the city of Surakarta times the seniority growth of the civil-service scale (stabh:id-ska)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3560,(3890,4280),4690,6130),'month',12,2026,'SSSS','farmp:sa-crf stabh:sa-gr','Pay table of government wage earners, craftsmen, among whom the rules name grooms; for Saudi nationals only.')
four(c,'us',(27250,29820,35360,40050),'year','',2025,'EEEE',('farmp:us-w3',)*4,'National wages of animal caretakers, stable attendants included.',('10th percentile','25th percentile','median','75th percentile'),desc=('10th percentile of animal caretakers (farmp:us-w3)','25th percentile','median','75th percentile'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(25775.88,25775.88,27868,28000),'year','',2026,'SSEE',('minw:uk-nlw cropf:uk-basis','minw:uk-nlw cropf:uk-basis','scipay:uk-6129','stabh:uk-groom'),'Legal minimum for 39 hours a week, above the middle pay of animal care in 2025.',('','','75th percentile of animal care occupations, 2025','experienced, careers service'),desc=('','','75th percentile of SOC 6129, animal care services (scipay:uk-6129)','experienced groom by the careers service (stabh:uk-groom)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Groom and stable hand',no=70,prefix=p,codes='O*NET-SOC 39-2021.00, 39-2011.00; ISCO-08 5164, 9212; SOC 2020 6129; ROME A1501; CBO 6231',art='a groom',plural='grooms',
img='stable-hand-yard',cap='After morning feed. The horse waits, the floor does not.',
glance=[('The job','Looks after horses in stables, studs, riding centres and racing yards.','stabh:fr-work'),
('Route in','A yard that takes beginners, an apprenticeship, or a riding school course.','stabh:uk-groom, stabh:es-eq'),
('Licence','None for the job.','stabh:uk-groom'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 to 40 a week, 45 to 48 in racing; early, weekends included.','stabh:uk-groom, stabh:uk-race'),
('Extra','Housing at the yard is part of some posts.','stabh:uk-groom')],
job=[("A horse eats several times a day, dirties its box every night and cannot say where it hurts. The groom feeds, cleans and notices.",'stabh:fr-work, stabh:nl-dh08'),
('Feeding.',"Every animal has its own ration, by build and by work. A trotter in training gets something else than a mare with a foal.",'stabh:fr-stud'),
('Mucking out.',"Wet straw out, fresh straw in, box after box, with fork and barrow. Then the aisle is swept. Boxes and tools are disinfected when needed.",'stabh:nl-dh08, stabh:uk-groom'),
('Grooming.',"Brushing, picking out the feet, washing, clipping coats and trimming manes. The hands pass over the whole horse every day, and find the swelling on the leg before anybody else does.",'stabh:uk-groom, stabh:fr-work'),
('Health.',"Usual care, worming, prescribed treatment. A loose shoe means a call to the farrier; a horse that leaves its feed means a call to the vet.",'stabh:fr-stud, stabh:fr-work'),
('Work with the horse.',"Tacking up, walking in hand, lunging. On Dutch stud farms the worker breaks in young horses by a plan: first the blanket, then the girth, then the saddle.",'stabh:nl-dh08, stabh:uk-groom'),
('On the road.',"Horses travel to shows, races and mares. The groom loads them, goes along and presents them.",'stabh:fr-work'),
('Upkeep.',"Paddocks, the yard, the tractor, the harness room. The groom keeps them in order, watches the stocks and fills in the register.",'stabh:fr-work2'),
('People.',"In a riding centre the public comes in as well. Children learn from the groom where to stand, and why not behind the horse.",'stabh:fr-work, stabh:fr-head')],
people='28/64/44, 48/82/66, 26/64/44, 44/84/66, 24/58/40',reason=(92,13,97,12),why='reading an animal\'s behaviour, practical organisation; little desk work',
day=[('5.45.',"Racing yard, October. Nineteen heads over nineteen doors. They have heard the feed cart.",'stabh:uk-race, stabh:fr-work'),
('6.20.',"Fork, barrow, straw. Box 4 has not finished the oats. Hand on the neck, on the legs: the left one is warm.",'stabh:fr-work, stabh:nl-dh08'),
('7.00.',"Tack on, girth one hole looser. Riders up. Steam over the track.",'stabh:uk-groom'),
('8.30.',"The first lot is back. Hose the legs, sweat scraper, blanket, walk.",'stabh:uk-groom, stabh:nl-dh08'),
('10.15.',"The vet looks at box 4. A cold bandage, three days of walking. Write it on the board.",'stabh:fr-work, stabh:fr-stud'),
('11.40.',"Midday feed. Then the aisle, and a roll with cheese on an upturned bucket.",'stabh:uk-groom'),
('16.00.',"Second round. Water, hay, droppings out, clean saddles, count the bridles.",'stabh:uk-groom, stabh:nl-dh08'),
('18.10.',"Light off. In the dark nineteen mouths chew.",'stabh:fr-work')],
routes=[("Hardly anybody comes to this work by accident. Most have been hanging around horses since childhood, and the yards know it.",'stabh:uk-groom'),
('By helping.',"The British careers service advises volunteering or a season in a stable: it shows that somebody means it, and it brings contacts.",'stabh:uk-groom'),
('Apprenticeship.',"Britain has two, for grooms and for senior grooms, of one to two years. The racing schools at Newmarket and Doncaster start earlier, with courses of six to eighteen weeks for beginners.",'stabh:uk-groom'),
('Course.',"Spain trains for riding activities: care of horses and stables, breaking in colts, helping the farrier, guiding groups on horseback. Portugal has a two-year course after school on horses in leisure and therapy.",'stabh:es-eq, farmst:pt-esac'),
('Farm school.',"In France the farm schools teach horse breeding, and the riding and racing businesses share one collective agreement with its own ladder.",'stabh:fr-stud, stabh:fr-race'),
('The French post.',"The job description leaves room for decisions: grooms organise their own work, under a head but without somebody at their elbow. They must be able to read a horse's looks, gait, state and faults.",'stabh:fr-work2'),
('Riding.',"A groom need not be a rider. In racing yards and on stud farms riding or breaking in belongs to many posts, and pays a little more.",'stabh:fr-pay, stabh:nl-dh08')],
fig1=routes(['Any school\\\\ certificate','Apprenticeship or\\\\ riding course','Volunteer in\\\\ a stable','Racing school,\\\\ a few weeks','Groom','Head of\\\\ the stable','Rider or\\\\ trainer']),
fig1led='stabh:uk-groom, stabh:fr-head',fig1cap='Usual routes into a yard.',
rt=dict(fr=(r"\loc{CAPA} or practice",'2 years','lower secondary school','farmst:fr-len, stabh:fr-work'),
nl=(r"\loc{mbo} in horse care; practice",'2 to 4 years','school certificate, or none','stappr:nl-roa-bbl3-level, stabh:nl-dh08'),
es=(r"\loc{Técnico en Actividades Ecuestres}",'middle grade','lower secondary certificate or test','stabh:es-eq'),
pt=("technical course, horses in leisure and therapy",'2 years','secondary school, or test from 23','farmst:pt-esac'),
br=(r"practice; \loc{Técnico em Zootecnia}",'0 or 1,200 hours','secondary school for the course','farmst:br-senar'),
**{'in':("practice in a stable",'on the job','none','farmp:in-month')},
id=("practice; degree in animal science",'practice, or 4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("practice, with primary school",'on the job','fifth year of primary school, or 3 years in the craft','farmp:sa-crf'),
us=("practice in a stable",'weeks to months','none','bls:agricultural-workers'),
uk=("apprenticeship, or racing school",'1 to 2 years; 6 to 18 weeks','some GCSEs','stabh:uk-groom')),
sel=[("Yards choose by a day of trial work rather than by marks: does the person see the open door, the empty bucket, the lame step?",'stabh:uk-groom'),
('Coimbra.',"38 places a year in the course on horses, the largest of the college's farm courses named here. It needs at least 15 students to start.",'farmst:pt-esac'),
('France, animal production.',"There is no shortage of applicants for the general course in livestock at the better-known schools: 368 for 32 places at Le Robillard in Normandy, 398 for 32 at Pau-Montardon in 2026. At Saint-Cyran-du-Jambot 97 applied, and 92 could have had an offer.",'farmst:fr-er, farmst:fr-ep, farmst:fr-ec'),
('Brazil.',"Animal science at the São Paulo state university had 3.1 candidates a place.",'scist:br-unesp'),
('Indonesia.',"300 places a year in animal science at Universitas Gadjah Mada.",'scist:id-ugm'),
('Netherlands.',"The profile for horse farms asks for work by day plan, in agreement with colleagues, with somebody to ask on site. Results are judged by the quality of the trained horses and by order in the boxes.",'stabh:nl-dh08'),
('What yards expect.',"Fitness, care, an even temper, and somebody who can take criticism. Where there is no housing at the yard, own transport may be needed too.",'stabh:uk-groom')],
st=dict(fr=('Farm schools with a horse section','no figure found','stabh:fr-work'),
nl=(r'\loc{mbo} colleges','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'\loc{Actividades Ecuestres}, middle grade','no figure found','stabh:es-eq'),
pt=('Escola Superior Agrária de Coimbra','38 places, horses','farmst:pt-esac'),
br=('Unesp, animal science','48 places, 3.1 candidates a place','scist:br-unesp'),
**{'in':('On the job','--','farmp:in-month')},
id=('Universitas Gadjah Mada, animal science','300 places','scist:id-ugm'),
sa=('On the job','--','farmp:sa-crf'),
us=('On the job','--','bls:agricultural-workers'),
uk=('Racing schools, Newmarket and Doncaster','courses of 6 to 18 weeks','stabh:uk-groom')),
meas="Pay before tax of grooms, or of animal keepers where a country does not list grooms. Free or cheap housing at the yard is not counted. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Close to the floor.',"In most countries grooms start at the legal minimum. The French agreement for riding centres gives \\eur{12.10} an hour, less than the law allows, so the law's \\eur{12.51} counts.",'stabh:fr-pay, minw:fr-smic'),
('One step up.',"A groom who runs the stable gets at least \\eur{12.73} there. A riding teacher starts at \\eur{13.90}. In racing stables the French scale goes from \\eur{12.04} to \\eur{19.42}.",'stabh:fr-pay, stabh:fr-race'),
('Netherlands.',"The function handbook for livestock farms describes the worker in a horse farm and puts the post into group E, the same as an experienced milker: \\eur{2756.40} a month at the start in 2026.",'stabh:nl-dh08, farmp:nl-pd'),
('Portugal.',"A keeper and breaker of horses earns \\eur{975} a month in Baixo Alentejo, 55 more than a farm worker.",'stabh:pt-eq, farmp:pt-al'),
('Saudi Arabia.',"The rules for government workers count grooms among the craftsmen, above farm workers: \\sar{3560} a month with five years of school, for Saudi nationals.",'farmp:sa-crf, stabh:sa-gr'),
('United Kingdom.',"The careers service still names \\gbp{16000} for beginners, which a full-time adult may no longer be paid. With experience it gives \\gbp{28000}.",'stabh:uk-groom, cropf:uk-basis'),
('Prize money.',"When a horse of the yard wins in Britain, everybody who works there receives a share of the prize, paid out four times a year. There are extra payments for Sunday racing, for nights away and for races abroad, and prizes of \\gbp{30} to \\gbp{300} for the best turned-out horse.",'stabh:uk-nhc'),
('Who sets it.',"The British minimum rates for racing staff depend on age, qualification and experience. Trainers and union renew them every first of April.",'stabh:uk-nhc'),
('Spain.',"No agreement read here names grooms. The farm agreement of Ávila, used for the table, puts a stockman without a qualification at the legal minimum.",'farmp:es-av'),
('United States.',"Animal caretakers of all kinds earned \\usd{35360} in the middle in 2025, trainers of animals \\usd{39990}.",'farmp:us-w3')],
cond=[('Early and every day.',"Horses are fed on Sundays and at Christmas. Trainers in British racing count 45 to 48 hours a week with early mornings; their grooms have a week of 40 hours, and overtime at one and a half times the rate.",'stabh:uk-race, stabh:uk-groom, stabh:uk-nhc'),
('Leave.',"A racing groom in Britain has 30 days in the first year, the eight public holidays included, and more after one year and after five. Sundays off the rota and late returns from the races give time off in exchange.",'stabh:uk-nhc'),
('Risk.',"The Dutch function profile lists the dangers without decoration: slipping, aggressive animals, heavy lifting, being crushed, infection.",'stabh:nl-dh08'),
('Dust and damp.',"Hay, straw, ammonia, cold aisles in winter. The same profile names dust, smell, dirt, moisture and changes of temperature.",'stabh:nl-dh08'),
('Safety net.',"British racing has a scheme that supports staff who are hurt at work or on the way there, and a free health service of its own.",'stabh:uk-nhc'),
('Living at the yard.',"Some yards house their staff. British racing limits what an employer may take from the wages for it.",'stabh:uk-groom, stabh:uk-nhc'),
('Own order.',"French grooms organise their own work under a superior, keep the registers and watch the stocks. They also receive visitors and explain the safety rules to them.",'stabh:fr-work2, stabh:fr-work'),
('The bond.',"The groom is the person most constantly around the animal, which is why the job description makes that person the first observer. Records and stock lists are part of the same duty.",'stabh:fr-work')],
fig2=moves(['Stable\\\\ helper','Groom','Head of\\\\ the stable','Yard or stud\\\\ manager'],['Exercise\\\\ rider','Farrier','Riding\\\\ teacher','Animal care\\\\ elsewhere']),
fig2led='stabh:fr-head, stabh:uk-race, stabh:fr-pay',fig2cap='Common moves. Dashed: other work with horses and animals.',
lead=[('Head of the stable.',"In French riding centres the post opens after seven years as a groom, or with a qualification. It covers staff, stocks, the medicine cupboard and the first lessons of beginners.",'stabh:fr-head'),
('Trainer.',"A British trainer's licence asks for at least five years in a racing yard, a diploma and a course at one of the two racing schools. Most begin as assistant trainers.",'stabh:uk-race'),
('Breeder.',"The French job page names two next steps for a groom: head of a breeding farm, or breeder on one's own account.",'stabh:fr-work2'),
('Teacher or guide.',"With a further certificate grooms give lessons or lead rides. In the French scale the teacher stands well above the groom, from \\eur{13.90} to \\eur{17.66} an hour.",'stabh:fr-pay2, stabh:es-eq'),
('Farrier.',"Spanish courses train assistants to the farrier.",'stabh:es-eq')],
rel=[r"\textbf{Farrier} (\cref{ch:farrier}): looks after the feet and the shoes.",r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): cattle, sheep and pigs instead of horses.",
r"\textbf{Dairy farmer} (\cref{ch:dairy-farmer}): the same early hours, with a milk cheque.",r"Veterinary nurse (Book 5): treats animals under a vet.",
r"\textbf{Farm worker} (\cref{ch:farm-worker}): a mixed day, fewer animals with names."],
prompt="""A stable aisle in early morning light: a groom of about twenty-five, of Scandinavian appearance, in a plain jacket, breeches and rubber boots, sweeps straw from a brick floor with a broom while a brown horse looks over
the half door of its box; a wheelbarrow with a fork beside it. Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('fr-pay2','France, riding centres from February 2026, an hour: teacher and leader of activities 13.90, teacher of level 3 15.87, teacher of level 4 17.66','13.90; 15.87; 17.66','EUR an hour','FR-JUR-EQ26')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
