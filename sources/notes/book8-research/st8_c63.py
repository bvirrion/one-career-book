from h import *
from fin import fin
S='livestock-farmer'; p='lvst'
c=C(S,p,'livestock farmer',63,intro="Pay counts from the first job with farm animals. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6121, 6122, 9212; SOC 2020 5111, 9111; ROME A1403, A1410, A1411; CBO 6231, 3211-05.\nNot read: osha.gov (403), nass.usda.gov (closed by robots.txt).")
s=c.src; r=c.row
s('FR-LAV-PORC','L\'Aventure du vivant (French Ministry of Agriculture), job page, pig keeper','https://www.laventureduvivant.fr/metiers/agent-delevage-porcin')
s('FR-LAV-OVIN','L\'Aventure du vivant (French Ministry of Agriculture), job page, sheep keeper','https://www.laventureduvivant.fr/metiers/agent-delevage-ovin')
s('FR-LAV-BERG','L\'Aventure du vivant (French Ministry of Agriculture), job page, shepherd','https://www.laventureduvivant.fr/metiers/berger')
s('FR-LAV-RESP','L\'Aventure du vivant (French Ministry of Agriculture), job page, head of a herd','https://www.laventureduvivant.fr/metiers/responsable-delevage')
s('FR-LAV-TECH','L\'Aventure du vivant (French Ministry of Agriculture), job page, livestock technician','https://www.laventureduvivant.fr/metiers/technicien-delevage')
s('US-ONET-4529','O*NET OnLine, farmworkers, farm, ranch and aquacultural animals (45-2093)','https://www.onetonline.org/link/summary/45-2093.00')
s('NL-FH-DV1','Functions of the livestock agreement, stockperson I (CNV)','https://www.cnv.nl/documents/6212/6n4gw1srdierverzorger_I.pdf')
s('NL-FH-ADV1','Functions of the livestock agreement, all-round stockperson I (CNV)','https://www.cnv.nl/documents/6187/kxbs4z5vallround_dierverzorger_I.pdf')
s('SA-IRSHAD-SF','Human Resources Development Fund, careers guide, stock farmer (612102)','https://irshad.hrdf.org.sa/en/careers/search-job/4117')
r('fr-pig','France, pig keeper: receives and mills cereals, mixes the feed, hands out rations worked out by computer; washes sows, scrapes and cleans the pens; finds sows in heat, inseminates, fills in breeding records, plans the births; the same tasks all year, spread over a typical week','list','text','FR-LAV-PORC')
r('fr-sheep','France, sheep keeper: takes the flock to pasture, with or without a dog, judges the grass, hands out rations; weighs and sorts lambs, shears or helps the shearer; trims hooves, treats against parasites; helps at lambing and gives first care; fences, some field work; part-time or full-time depending on the number of ewes','list','text','FR-LAV-OVIN')
r('fr-shep','France, shepherd: leads and watches a flock on mountain or seasonal pasture for one or more owners; plans the route, records the grazing, treats wounds, protects the flock from predators; seasonal, often another job in winter, for example at a ski resort; many kilometres on foot','list','text','FR-LAV-BERG')
r('fr-resp','France, head of a herd: vaccination plan, choice of breeding animals, curves of feed, growth and fertility, temperature and ventilation, calls the vet, helps at births, draws up the rota for weekends and leave; works mostly indoors','list','text','FR-LAV-RESP')
r('fr-tech','France, livestock technician: works for one farm or for a group of farms, records and interprets results, advises the farmer; after experience head of a herd, adviser, trainer or farmer','list','text','FR-LAV-TECH')
r('us-tasks','United States, farm animal workers: feed and water, herd to pasture or scales, examine for illness, give medicines and vaccines or call the vet, mark with brands or tags, sort by weight and age, mend fences, clean stalls, help at births, protect herds from predators with trained dogs, patrol on horseback or by all-terrain vehicle, shear, keep records','list','text','US-ONET-4529')
r('us-cond','United States, farm animal workers, share of those asked: outdoors in all weathers every day 65 %; small cuts, bites or stings every day 48 %; more than 40 hours a week 42 %','65; 48; 42','%','US-ONET-4529')
r('us-n','United States, farm animal workers: 202,100 in 2025; decline of one per cent or more to 2035; 26,600 openings a year','202100; 26600','persons; openings','US-ONET-4529')
r('nl-dv','Netherlands, stockperson I: cleans and disinfects pens and tools, removes manure, reports defects; sorts and moves animals, feeds, routine handling such as ear-tagging, assists at medical treatment; drives slow vehicles','list','text','NL-FH-DV1')
r('nl-adv','Netherlands, all-round stockperson: finds heat and the right moment, inseminates; permitted operations on animals; watches behaviour, gives medicine or calls the vet; sets feeding, milking, climate and lighting systems and mends small faults; records','list','text','NL-FH-ADV1')
r('sa-sf','Saudi Arabia, careers guide of the state fund, stock farmer: breeding, feeding by computer, disease control, help at births, pasture, recycling of manure; intermediate school','list','text','SA-IRSHAD-SF')
r('uk-calc','Calculation from farmp:uk-sco, 39 hours x 52 weeks: 12.71 an hour 25,775.88; with a recognised qualification 14.62 an hour 29,649.36','14.62; 25775.88; 29649.36','GBP an hour; a year','UK-SRUC-AG2')
s('UK-SRUC-AG2','SAC Consulting, changes to agricultural wages in Scotland from 1 April 2026','https://www.sruc.ac.uk/all-sac-consulting-news-posts/what-s-changing-in-agricultural-wages/')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('id-ken','Calculation from indpay:id-jt-dist (district minimum of Kendal, 2,992,994) and indpay:id-sen: 3,087,273; 3,184,546; 3,494,919','2992994-3494919','IDR a month','IP-ID-JT')
four(c,'fr',((24000,25999),(26000,27999),(28000,29999),(30000,34999)),'year','',2023,'EEEE','farmp:fr-insee','Most frequent band of gross pay of workers with farm animals by age.',('band at the age of 23','band at the age of 27','band at the age of 31','band at the age of 39'),desc=('most frequent pay band of farm animal workers (farmp:fr-insee) at the age of 23','the same at the age of 27','the same at the age of 31','the same at the age of 39'),src='INSEE-BTS2023',unit='EUR a year')
four(c,'nl',(2694.20,(2853.60,2934.10),3091.50,3091.50),'month',12,2026,'AAAA','farmp:nl-pd farmp:nl-pdf','Agreement for livestock farms, stockperson I, one step a year up to the sixth year; holiday allowance left out.')
four(c,'es',(17094,17590.35,17590.35,17590.35),'year','',2026,'AAAA',('farmp:es-sal minw:es-smi','farmp:es-salc','farmp:es-salc','farmp:es-salc'),'Farm agreement of the province of Salamanca: labourer first, then shepherd or cowman, a qualified worker after two years of experience.')
four(c,'pt',(959,959,959,959),'month',14,2026,'AAAA','farmp:pt-anefa','Agreement of the contractors for farming and forestry, operator for livestock; 14 payments, no growth with the years; allowances left out.')
four(c,'br',(3181.39,(3447.61,3588.97),3889.29,4754.71),'month',13,2026,'SSSS','farmp:br-tae farmp:br-ufv farmp:br-step','Pay scale of the federal universities, farm technician for beef cattle, a step a year; allowances left out.')
four(c,'in',((12896,15262),(12896,15262),(13988,16562),(13988,16562)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','semi-skilled class assumed','skilled class assumed','skilled class assumed'),desc=('legal minimum of the semi-skilled class (farmp:in-month), assumed','the same','legal minimum of the skilled class (farmp:in-month), assumed','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(2992994,3087273,3184546,3494919),'month',12,2026,'SEEE',('indpay:id-jt-dist','lvst:id-ken','lvst:id-ken','lvst:id-ken'),'Legal minimum of the district of Kendal in Central Java, first year of work.',('','minimum of Kendal times the seniority of the civil service','minimum of Kendal times the seniority of the civil service','minimum of Kendal times the seniority of the civil service'),desc='minimum of Kendal times the seniority growth of the civil-service scale (lvst:id-ken)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'SSSS','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners, which names keepers of animals in its ordinary group; for Saudi nationals only.')
four(c,'us',(27360,(31020,36670),36670,45700),'year','',2025,'EEEE','farmp:us-anim','National wages of farm, ranch and aquaculture animal workers.',('10th percentile taken as entry pay','25th percentile to the median','median','75th percentile'),desc=('10th percentile (farmp:us-anim) taken as entry pay','from the 25th percentile to the median (farmp:us-anim)','median (farmp:us-anim)','75th percentile (farmp:us-anim)'),src='US-ONET-LW-4529',unit='USD a year')
four(c,'uk',(12.71,(12.71,14.62),14.62,14.62),'hour',2028,2026,'SSSS','farmp:uk-sco lvst:uk-calc','Legal farm wages of Scotland, 39 hours a week; the higher rate needs a recognised qualification.')
d=dict(slug=S,title='Livestock farmer',no=63,prefix=p,codes='O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6121, 6122, 9212; SOC 2020 5111, 9111; ROME A1403, A1410, A1411; CBO 6231, 3211-05',art='a livestock farmer',plural='livestock farmers',
img='livestock-farmer-ewes',cap='Counting the ewes through the gate. One of them is lame, and the farmer has already seen it.',
glance=[('The job','Raises cattle, sheep, goats or pigs for meat: feeding, health, breeding, housing, sale.','lvst:us-tasks, lvst:fr-resp'),
('Route in','Farm school, an apprenticeship, or practice from childhood. Experience with animals weighs most.','farmst:uk-gfw, farmst:es-tpa, farmst:eu-train'),
('Licence','None for the job. Tags, passports and medicine records are compulsory.','farmst:uk-calf, lvst:nl-adv'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','38 a week in the Dutch agreement. Animals eat on Sundays too.','farmp:nl-ot, farmst:fr-hrs'),
('Status','Self-employed on most family farms; employed on large units and by groups of owners.','lvst:fr-shep, lvst:fr-tech')],
job=[("Every morning begins with a look. Do all of them stand up? Do they come to the trough? A sick animal hides it as long as it can, and a good stockman or stockwoman sees it before it shows.",'lvst:fr-resp, lvst:us-tasks'),
('Feeding.',"Hay, silage, grass, milled grain with minerals. On pig farms the rations are worked out by computer. On a hill farm it is the grass itself that has to be judged: how much, how good, for how many days.",'lvst:fr-pig, lvst:fr-sheep'),
('Health.',"Hooves are trimmed, parasites treated, vaccines given. For anything harder the vet comes, and the farmer holds the animal.",'lvst:fr-sheep, lvst:us-tasks'),
('Breeding.',"Which cow to keep, which ram to buy? The keeper watches for heat, brings in the male or inseminates, and works out the date of birth.",'lvst:fr-pig, lvst:nl-adv, lvst:fr-resp'),
('Births.',"Lambs and calves come when they want, mostly at an awkward hour. The keeper watches, helps if necessary and gives the newborn its first care.",'lvst:fr-sheep, lvst:fr-resp'),
('Pens and sheds.',"Mucking out, washing, disinfecting. Fans, heating, light and feeding lines run by themselves until they stop, and small faults are mended on the spot.",'lvst:nl-dv, lvst:nl-adv'),
('Papers.',"In England a beef calf wears two ear tags before it is 21 days old, and its birth is registered by day 27. Otherwise it gets no passport and may never leave the farm.",'farmst:uk-calf'),
('Moving and selling.',"Animals are weighed, sorted by size and condition, loaded. The farmer decides when a group is ready, and the market decides what it is worth.",'lvst:us-tasks, lvst:fr-sheep'),
('Fields and fences.',"Behind every herd stand hectares of grass and kilometres of wire. Much of the summer goes into hay and silage for the winter.",'lvst:fr-sheep, farmst:uk-ncsfw2'),
('On the mountain.',"A French shepherd looks after the sheep of one or several owners on the summer pastures, plans the route from meadow to meadow, dresses wounds and guards against predators. In winter the same person may work at a ski resort.",'lvst:fr-shep')],
people='36/72/52, 34/70/48, 28/66/46, 44/82/66, 28/62/44',reason=(98,13,104,12),why='reading animals, staying calm, doing the same round well every day',
day=[('5.45.',"March, lambing shed. Torch on. Ewe 214 has twins, both on their feet, both dry. The one next to her is still pushing.",'lvst:fr-sheep'),
('6.20.',"The head and one leg. The other leg is folded back. Gel, sleeve, slowly. Then a wet yellow lamb lies in the straw and sneezes.",'lvst:fr-sheep, lvst:fr-resp'),
('8.00.',"Hay for the ewes, water, a bottle for three orphans. The dog waits at the door.",'lvst:us-tasks, lvst:fr-sheep'),
('10.00.',"Up to the cattle on the far field with the quad bike. Thirty-one, thirty-two. One bullock stands apart with its head down. It has a temperature.",'lvst:us-tasks'),
('11.30.',"A call to the vet. The dose and the date go into the medicine book, the ear number too.",'lvst:nl-adv, lvst:us-tasks'),
('14.00.',"Eighty lambs through the gate, one after another: tag, spray mark, weight.",'lvst:fr-sheep, lvst:us-tasks'),
('16.30.',"A post has rotted through. New wire, four staples in the mouth, hammer.",'lvst:us-tasks'),
('21.45.',"A last round in the shed. Two more by midnight, probably.",'lvst:fr-sheep')],
routes=[("Handling animals is learnt beside somebody who can do it. School courses include months on farms, and an apprentice in France signs a contract of two or three years with a farmer.",'farmst:uk-gfw, farmst:fr-len'),
('Apprenticeship.',"General farm workers in England may choose livestock as their option: 18 months on a farm, with routine health checks, births, feed, biosecurity and grassland.",'farmst:uk-gfw'),
('Vocational school.',"Spain's certificate for farm production names cattle, sheep and poultry farmers among its jobs. A higher course trains heads of livestock farms, people in charge of insemination and managers of studs.",'farmst:es-tpa, lvst:es-tgan'),
('Technical diploma.',"The Brazilian farm technician studies after or alongside secondary school. The Federal University of Viçosa hires such technicians for its beef herd by a public competition, with questions on breeds, breeding seasons, pasture and calving.",'farmst:br-senar, farmp:br-ufv, lvst:br-exam'),
('University.',"Animal science is a degree of its own. Graduates advise, run large units or go into feed and genetics.",'scist:br-unesp, scist:id-ugm, lvst:fr-tech'),
('Shepherding.',"Employers are owners, groups of owners, replacement services and communes. The work is seasonal and means long distances on foot. Some shepherds also make cheese.",'lvst:fr-shep'),
('Taking over.',"A farm of one's own needs land, buildings and a herd. France supports farmers under 41 with a grant, if they hold a farm diploma and a plan that adds up.",'farmst:fr-dja')],
fig1=routes(['Lower\\\\ secondary school','Livestock school,\\\\ 2 to 3 years','Apprenticeship\\\\ on a farm','Work with\\\\ one species','Livestock farmer','Head of\\\\ the herd','Technician or\\\\ adviser']),
fig1led='farmst:uk-gfw, farmst:es-tpa, lvst:fr-tech',fig1cap='Usual routes. Many people change species once and then stay with it.',
rt=dict(fr=(r"\loc{CAPA} or \loc{bac pro} in livestock",'2 to 3 years','lower secondary school','farmst:fr-len'),
nl=(r"\loc{mbo} in animal husbandry; practice",'2 to 4 years','school certificate, or none for assistants','farmp:nl-pdf, stappr:nl-roa-bbl3-level'),
es=(r"\loc{Producción Agropecuaria}; higher course in livestock",'2,000 hours for the first','lower secondary certificate or test','farmst:es-tpa'),
pt=("practice; course for operators",'months to 3 years','compulsory school','farmp:pt-anefa'),
br=(r"\loc{Técnico em Agropecuária}; degree in \loc{Zootecnia}",'1,400 hours; 4 to 5 years','secondary school','farmst:br-senar, scist:br-unesp'),
**{'in':("family herd; degree in animal husbandry",'practice, or 4 years','school; national test for the degree','farmst:in-icar')},
id=("family herd; degree in animal science",'practice, or 4 years','national or own test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate school, then practice",'none to 3 years','able to do the work','lvst:sa-sf, farmp:sa-ord'),
us=("practice on a ranch or farm",'months','no certificate','bls:agricultural-workers'),
uk=("apprenticeship or agricultural college",'18 months to 2 years','some GCSEs','farmst:uk-gfw, farmst:uk-ncsfw')),
sel=[("For work on a farm there is no contest. Some schools and degrees do choose.",'lvst:us-n, scist:fr-acse-ahun'),
('France.',"At Ahun in the Creuse 114 candidates applied for 19 places of the \\loc{BTSA} in farm management in 2026. All of them could have been offered one. 18 enrolled.",'scist:fr-acse-ahun'),
('Brazil.',"Animal science at the São Paulo state university had 48 places at one campus and 3.1 candidates for each.",'scist:br-unesp'),
('Indonesia.',"Gadjah Mada has 300 places a year in animal science, almost four times as many as in agronomy.",'scist:id-ugm'),
('Portugal.',"The farm college of Coimbra runs a two-year course in organic farming with 36 places.",'farmst:pt-esac'),
('United States.',"2,922 of 7,038 applicants were selected for agriculture, food and environment at Cal Poly in 2025, 41.5 per cent.",'scist:us-calpoly-agr'),
('Practice first.',"Seven in ten farm managers in the European Union never had formal farm training. Among the young ones one in five has had all of it.",'farmst:eu-train, lvst:eu-young')],
st=dict(fr=(r"Lycée agricole d'Ahun, \loc{BTSA}",'19 places; all 114 could be offered one (2026)','scist:fr-acse-ahun'),
nl=(r'\loc{mbo} colleges, animal husbandry','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=('Vocational schools, livestock and animal health','certificate or test','lvst:es-tgan'),
pt=('Escola Superior Agrária de Coimbra','36 places, organic farming','farmst:pt-esac'),
br=('UNESP, animal science','48 places; 3.1 applicants a place','scist:br-unesp'),
**{'in':('Agricultural universities, common test','6,002 places in 13 degrees (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, animal science','300 places','scist:id-ugm'),
sa=('Intermediate and vocational schools','no figure found','lvst:sa-sf'),
us=('Cal Poly, agriculture and environment','41.5 per cent selected (2025)','scist:us-calpoly-agr'),
uk=('Apprenticeship, general farm worker','18 months; livestock option','farmst:uk-gfw')),
meas="Pay before tax of people employed to look after farm animals, not the income of owners. The French row is the usual pay by age in 2023, the Brazilian one the scale of a university farm, the Saudi one that of government farms for citizens. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Owners.',"What is left for a farmer depends more on the species than on the hours. In England pig farms had an average income of \\gbp{146500} in 2025/26, lowland farms with grazing animals \\gbp{50600}, hill farms \\gbp{47300}.",'farmp:uk-fbi'),
('Pigs.',"They can also ruin a farm. Dutch pig farmers were expected to lose \\eur{114000} for each full-time family worker in 2026.",'farmp:nl-inc'),
('France.',"Beef farmers had \\eur{24700} for each full-time farmer in 2024, sheep farmers \\eur{17500}, goat farmers \\eur{26500}. Social contributions still had to be paid out of it.",'farmp:fr-rica'),
('Employees in Europe.',"A Dutch stockperson starts at \\eur{2694} a month and reaches the last step, \\eur{3092}, in the sixth year. The all-round grade above it ends at \\eur{3208}.",'farmp:nl-pd, farmp:nl-pdf'),
('Spain.',"Around Salamanca a cowman or shepherd counts as qualified after two years and gets \\eur{1172.69} fifteen times a year. A Sunday brings \\eur{24} more.",'farmp:es-sal, farmp:es-salc'),
('Scotland.',"A recognised certificate is worth \\gbp{1.91} an hour, by law.",'farmp:uk-sco'),
('United States.',"Workers with farm animals earned \\usd{36670} in the middle in 2025; the best-paid tenth had more than \\usd{54080}.",'farmp:us-anim')],
cond=[('Every day.',"Three in four French farmers had worked on a Sunday in the last month, 87 per cent on a Saturday. On larger farms a rota shares the weekends out.",'farmst:fr-hrs, lvst:fr-resp'),
('Kicks and bites.',"Nearly half of American animal workers have small cuts, bites or stings every day. A cow with a newborn calf is no pet, and animals belong to the main causes of death on British farms, with vehicles, falls and machines.",'lvst:us-cond, lvst:uk-kill'),
('Lifting.',"Bales, buckets, sheep to be turned over. In British farming muscles, joints and backs make up 68 per cent of the ill health.",'farmp:uk-hse'),
('Infections.',"Some diseases pass from animals to people. Orf comes from sheep and goats, ringworm from cattle; both sit on the skin and are seldom serious.",'farmst:uk-zoo'),
('Outdoors and indoors.',"Two in three American animal workers are out in all weathers every day. In pig units the work is indoors, the same all year, arranged in a fixed week: births, weaning, moving, washing.",'lvst:us-cond, lvst:fr-pig'),
('Hours.',"42 per cent of American farm animal workers put in more than 40 hours a week.",'lvst:us-cond'),
('Predators.',"On open range animals have to be protected. Trained dogs help; people patrol on horseback or on all-terrain vehicles.",'lvst:us-tasks')],
fig2=moves(['Helper on\\\\ a farm','Keeper of\\\\ a herd','Head of\\\\ the herd','Farmer in\\\\ partnership'],['Seasonal\\\\ shepherd','Livestock\\\\ technician','Feed or genetics\\\\ company','Livestock\\\\ trade']),
fig2led='lvst:fr-tech, lvst:fr-shep, lvst:fr-resp',fig2cap='Common moves. Dashed: away from one herd.',
lead=[('Head of the herd.',"On large farms one person plans vaccinations, reads the curves of growth and fertility, trains the others and answers to the owner.",'lvst:fr-resp'),
('Technician.',"Breeding cooperatives, feed groups, chambers of agriculture and research farms employ technicians who visit herds and compare results. They often become advisers or teachers later.",'lvst:fr-tech'),
('Specialist work.',"A shepherd can work as a shearer outside the season on the mountain, or as a keeper on a sheep farm. In Spain the higher course also leads to posts in charge of insemination.",'lvst:fr-shep, lvst:es-tgan'),
('Owner.',"The way to a herd of one's own leads through a partnership, a tenancy or the parents. A plan has to show that it will pay.",'farmst:fr-dja'),
('Numbers.',"The United States had 202,100 workers with farm animals in 2025.",'lvst:us-n')],
rel=[r"\textbf{Dairy farmer} (\cref{ch:dairy-farmer}): the cows are milked twice a day, and the milk cheque comes every month.",r"\textbf{Poultry farmer} (this book): thousands of birds, one climate computer.",
r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): grows what the animals eat.",r"\textbf{Animal scientist} (this book): studies feed, breeding and behaviour with figures.",
r"\textbf{Veterinarian} (Book 5): comes when care is no longer enough."],
prompt="""Early spring morning on a green hill farm: a farmer of about forty-five, of northern European appearance, in a worn waxed jacket and woollen cap, stands at an open wooden gate and counts white-faced
ewes with lambs as they walk through in a line; a black and white sheepdog lies flat in the grass, watching. Low stone walls and a few bare trees behind, soft grey light. Landscape format, realistic photograph
style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
s('ES-TODOFP-TGAN','TodoFP (Spanish Ministry of Education), Técnico Superior en Ganadería y Asistencia en Sanidad Animal','https://www.todofp.es/que-estudiar/familias-profesionales/agraria/ganaderia-asistencia-sanidad-animal.html')
r('es-tgan','Spain, higher vocational course in livestock and animal health: jobs as head of a livestock farm, in charge of insemination or of machines, manager of horse studs, sales visitor','list','text','ES-TODOFP-TGAN')
s('BR-UFV-0626','Universidade Federal de Viçosa, public competition 06/2026 for farm technicians','https://concursos.ufv.br/wp-content/uploads/2026/02/CPUFV_06.2026-Edital_DOU.pdf')
r('br-exam','Brazil, Viçosa, subjects of the test for the beef technician: breeds and choice of heifers, breeding season, heat, cows before and after calving, pasture, feeding, rearing and fattening','list','text','BR-UFV-0626')
s('EU-ESTAT-FARM','Eurostat, farmers and the agricultural labour force, data of 2023','https://ec.europa.eu/eurostat/statistics-explained/index.php/Farmers_and_the_agricultural_labour_force_-_statistics')
r('eu-young','European Union 2023: full agricultural training among young farm managers 20.1 %, among those over 65 4.1 %','20.1; 4.1','%','EU-ESTAT-FARM')
s('UK-HSE-PR26','Health and Safety Executive, press notice on farm safety week 2026','https://press.hse.gov.uk/?p=8328')
r('uk-kill','Great Britain 2025/26: vehicles, falling objects, falls from height, animals and machinery are the main causes of death in agriculture; vehicles eight lives','8','deaths','UK-HSE-PR26')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
