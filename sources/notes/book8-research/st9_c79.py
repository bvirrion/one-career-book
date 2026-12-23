from h import *
from fin import fin
from uu import U
S='agricultural-adviser'; p='agadv'
c=C(S,p,'agricultural adviser',79,intro="Pay counts from the first paid year as an adviser. Shared rows: `farmp`, `scipay`, `indpay`.\nCodes (not printed): O*NET-SOC 25-9021.00; ISCO-08 2132; SOC 2020 2439; ROME A1301; CBO 2221-10, 3211.\nNot read: thescottishfarmer.co.uk (robots.txt bars AI readers), plumpton.ac.uk (browser check), findajob.dwp.gov.uk (error page), jobs.aghires.com (verification page), ppid.pertanian.go.id and berkas.dpr.go.id (403), peraturan.go.id (no connection), eight withdrawn posts in France, Britain and the Netherlands.")
s=c.src; r=c.row
s('FR-LAV-CONS','L\'Aventure du vivant, job page, farm adviser',U['lm-conseiller-agricole'])
s('NL-AGRIF-AKK','Magnet.me, Agrifirm, adviser for arable farming in Friesland, April 2026 (archived)',U['av-fri'])
s('NL-AGRIF-VER','Magnet.me, Agrifirm, junior adviser for permits at Meppel, June 2026 (archived)',U['av-ver'])
s('PT-AGROBIO','Agroportal, post of an adviser at Agrobio, Lisbon, December 2026',U['av-agb'])
s('BR-EMATER26','EMATER-MG, notice of competition 01/2026',U['emat'])
s('IN-SKUAST-SMS','SKUAST-Kashmir, notice no. 06 of 2026, subject matter specialists in farm science centres',U['av-sms'])
s('ID-INFRA-PPPK','Ministry for infrastructure coordination, Indonesia, legal documentation: Presidential Regulation 11/2024 on the pay of contract staff of the state',U['av-pk2'])
s('US-UADA-CO','University of Arkansas, Cooperative Extension Service, county agent compensation, 2023',U['uada'])
s('US-ONET-FHM','O*NET OnLine, 25-9021.00, farm and home management educators',U['on-9021'])
s('UK-SRUC-TR','s1jobs, SRUC, trainee agricultural consultant, Edinburgh, 2026 (expired)',U['av-s1'])
s('UK-HSE-PPP','Health and Safety Executive, guidance on the Plant Protection Products (Sustainable Use) Regulations 2012',U['av-hse'])
r('fr-job','France, farm adviser: mostly in a chamber of agriculture, also farm bodies, cooperatives, associations; whole-farm advice (young farmer\'s start, enlargement, investment, diagnosis, plan for improvement); technical advice on one production (vines, livestock, arable); groups, training, trials, local references, markets; joint projects such as machine cooperatives','list','text','FR-LAV-CONS')
r('fr-cond','France, farm adviser: many trips inside one department; organises the day alone; rhythm of the seasons; takes part in shows; listening, analysis, computers; next: specialist, head of service, trade, training, management','list','text','FR-LAV-CONS')
r('nl-akk','Netherlands, cooperative, adviser for arable farming, 2026: 3,196 to 5,800 a month; up to three years of practice; higher professional level; plans crops, crop protection, fertilisers and seed, follows the field through the season; reports to a regional sales manager; region Friesland','3196; 5800; 3','EUR a month; years','NL-AGRIF-AKK')
r('nl-ver','Netherlands, the same cooperative, junior adviser for permits, 2026: 3,000 to 5,000 a month; calculations of nitrogen and odour, reports, contacts with towns and provinces; degree in livestock or environment; about 36 days off; a buddy at the start; team of about 20','3000; 5000; 36; 20','EUR a month; days; persons','NL-AGRIF-VER')
r('nl-coop','Netherlands: the cooperative joins more than 10,000 farmers and growers','10000','farmers','NL-AGRIF-VER')
r('nl-yr','Calculation from agadv:nl-akk, even growth over ten years, 260.40 a year: after two to three years 3,716.80 to 3,977.20; after five 4,498','3716.80; 3977.20; 4498','EUR a month','NL-AGRIF-AKK')
r('pt-job','Portugal, association for organic farming, December 2026: adviser with a degree in farm sciences; visits to farmers, collecting technical information, projects, events and webinars, reports, databases; driving licence, field trips on several days a week; Portuguese and English','list','text','PT-AGROBIO')
r('br-pay','Brazil, extension service of Minas Gerais, notice 01/2026, 40 hours: technician (extensionista agropecuário I) 3,753.04 a month; agronomist, vet or animal scientist (II) 5,516.72','3753.04; 5516.72','BRL a month','BR-EMATER26')
r('br-ex','Brazil, the same notice: 86 posts for technicians, 13 for agronomists, 1 for a vet, 1 for an animal scientist; written test of 29 November 2026, four answers to choose from, at least 60 % of the points and no subject at zero; registration with the professional council, driving licence, work anywhere in the state, town given only at hiring','86; 13; 1; 1; 60','posts; %','BR-EMATER26')
r('br-yr','Calculation: 5,516.72 times the growth of the degree posts of the federal universities (scipay:br-pcce: 5,651.82, 5,883.55, 6,375.89 and 7,794.61 over 5,215.39)','5978.40; 6223.53; 6744.34; 8245.05','BRL a month','BR-EMATER26')
r('in-sms','India, Kashmir, June 2026: 21 posts of subject matter specialist in farm science centres, level 10, 56,100 to 1,77,500; extension 3, agronomy 4, food and home science 5, plant protection 2, animal science 4, soil 1, fruit 1, flowers 1; master\'s degree in the subject; age 18 to 40; fee 1,000','21; 56100-177500; 3; 4; 5; 2; 4; 1; 18-40; 1000','posts; INR a month; years; INR','IN-SKUAST-SMS')
r('in-kvk','India, farm science centres: bring new farming methods to the farmers of a district, test them there and train people; paid by the national farm research council','rule','text','IN-SKUAST-SMS')
r('id-ix','Indonesia, contract staff of the state, class IX (degree), no service counted: 3,203,600 a month since January 2024','3203600','IDR a month','ID-INFRA-PPPK')
q=[round(3203600*x,-2) for x in (1.0315,1.0640,1.1677)]
r('id-yr','Calculation from agadv:id-ix times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,.0f}' for x in q),'; '.join(f'{x:.0f}' for x in q),'IDR a month','ID-INFRA-PPPK')
r('us-ark','United States, Arkansas, county extension agents: without practice 41,000 a year with a bachelor and 46,000 with a master; one rise for a master earned later; head of a county office 3,000 to 9,000 a year more, by the number of agents','41000; 46000; 3000-9000','USD a year','US-UADA-CO')
r('us-onet','United States, farm and home management educators: tasks: shows techniques of feeding, health of livestock, growing and harvest, financial planning; lectures; finds causes of production problems with farmers; field demonstrations; regular visits; leaflets; records of the advice given and its effect; soil and forage samples; county fairs','list','text','US-ONET-FHM')
r('us-ctx','United States, the same: e-mail every day 100 %, telephone every day 89 %, a lot of freedom to decide 74 %; a master is required of a new entrant by 70 % of those asked, a bachelor by 15 %; median wage 2025 60,220 a year','100; 89; 74; 70; 15; 60220','%; USD a year','US-ONET-FHM')
r('uk-tr','United Kingdom, Scottish college of farming, trainee consultant, 2026: 29,383 to 33,168 a year; promotes, sells and delivers services to farmers; crops, livestock, business and finance; government contracts; meetings, press articles, technical notes; time sheets, fees; full-time, remote work possible','29383; 33168','GBP a year','UK-SRUC-TR')
r('uk-basis','Great Britain: those who take part in the sale and supply of professional pesticides, advisers included, need the BASIS certificate for sale and supply','rule','text','UK-HSE-PPP')
four(c,'fr',((26000,27999),(30000,34999),(30000,34999),(35000,39999)),'year','',2023,'EEEE',('scipay:fr-471a',)*4,'Most frequent pay band of 2023, technicians for study and advice in farming and forestry.',('band at 19 to 22 years','band at 23 to 26 years','band at 27 to 30 years','band at 35 to 38 years'),desc=('band of advisers aged 19 to 22 (scipay:fr-471a), age taken for experience','band at 23 to 26','band at 27 to 30','band at 35 to 38'),src='INSEE-BTS2023',unit='EUR a year')
four(c,'nl',((3000,3196),(3716.80,3977.20),4498,5800),'month',12,2026,'SEEE',('agadv:nl-akk agadv:nl-ver','agadv:nl-yr','agadv:nl-yr','agadv:nl-akk'),'Two posts of one cooperative; then even growth to the top of the arable adviser\'s range.',('','even growth in the range assumed','even growth in the range assumed','top of the range assumed'),desc=('','even growth over ten years assumed (agadv:nl-yr)','even growth over ten years assumed (agadv:nl-yr)','top of the published range (agadv:nl-akk), assumed after ten years'),src='NL-AGRIF-AKK',unit='EUR a month')
four(c,'es',(21885.22,21885.22,22979.48,24073.74),'year','',2026,'EEEE',('farmp:es-av',)*2+('agadv:es-yr farmp:es-av',)*2,'Farm agreement of Ávila, group 2 of the graduates; no adviser is named in it.',('group 2 assumed','group 2 assumed','group 2 with one supplement assumed','group 2 with two supplements assumed'),desc=('group 2 of the farm agreement of Ávila (farmp:es-av), assumed for a graduate in advice','the same','the same with one supplement of 5 % (agadv:es-yr)','the same with two supplements (agadv:es-yr)'),src='ES-AVILA-CAMPO',unit='EUR a year')
r('es-yr','Calculation from farmp:es-av, group 2: 21,885.22 with one supplement of 5 % after four years and two after eight','22979.48; 24073.74','EUR a year','ES-AVILA-CAMPO')
four(c,'pt',(1077,1077,1086.50,1096),'month',14,2026,'EEEE','farmp:pt-al','Agreement of the farmers of Baixo Alentejo, graduates; no agreement names an adviser.',('graduates assumed','graduates assumed','graduates with one supplement assumed','graduates with two supplements assumed'),desc=('graduates of the farm agreement of Baixo Alentejo (farmp:pt-al), assumed','the same','the same with one supplement of 9.50','the same with two supplements'),src='PT-BTE26',unit='EUR a month')
four(c,'br',(5516.72,(5978.40,6223.53),6744.34,8245.05),'month',13,2026,'SEEE',('agadv:br-pay',)+('agadv:br-yr scipay:br-pcce',)*3,'Extension service of Minas Gerais, agronomist, 40 hours.',('',)+('entry pay times the growth of a federal scale',)*3,desc=('',)+('entry pay of the service times the growth of the degree posts of the federal universities (agadv:br-yr)',)*3,src='BR-EMATER26',unit='BRL a month')
four(c,'in',INM['10'],'month',12,2026,'SSSS','agadv:in-sms scipay:in-l10','Subject matter specialist in a farm science centre, level 10, basic pay, one cell a year.')
four(c,'id',(3203600,)+tuple(q),'month',12,2024,'EEEE',('agadv:id-ix',)+('agadv:id-yr indpay:id-sen',)*3,'Contract staff of the state, class IX for a degree; allowances left out.',('class IX assumed',)+('class IX with the seniority of the civil service',)*3,desc=('class IX of contract staff (agadv:id-ix), assumed for an extension worker',)+('the same times the seniority growth of the civil service (agadv:id-yr)',)*3,src='ID-INFRA-PPPK',unit='IDR a month')
sa(c,'9','for a graduate of the farm ministry')
four(c,'us',((41000,46000),(46000,60220),60220,(60220,69220)),'year','',2025,'SEEE',('agadv:us-ark','agadv:us-ark agadv:us-ctx','agadv:us-ctx','agadv:us-ctx agadv:us-ark'),'County agents in Arkansas; then the national median of extension educators.',('','from the entry pay to the national median','national median','national median, with up to the supplement of a county head'),desc=('','from the entry pay with a master (agadv:us-ark) to the national median (agadv:us-ctx)','national median (agadv:us-ctx)','national median, and the same with the highest supplement of a county head, 9,000 (agadv:us-ark)'),src='US-ONET-FHM',unit='USD a year')
four(c,'uk',((29383,33168),(33000,41892),41892,50883),'year','',2026,'SEEE',('agadv:uk-tr','scipay:uk-2152','scipay:uk-2152','scipay:uk-2152'),'Trainee of a farming college in Scotland; then environment professionals in the earnings survey of 2025.',('','lower quarter to median of environment professionals','median of environment professionals','upper quarter of environment professionals'),desc=('','25th percentile to median of environment professionals (scipay:uk-2152), assumed','median of environment professionals, assumed','75th percentile of environment professionals, assumed'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Agricultural adviser',no=79,prefix=p,codes='O*NET-SOC 25-9021.00; ISCO-08 2132; SOC 2020 2439; ROME A1301; CBO 2221-10',art='an agricultural adviser',plural='agricultural advisers',
img='agricultural-adviser-yard',cap='Much of the advice is given standing up.',
glance=[('The job','Visits farms and helps farmers with crops, animals, money and rules.','agadv:fr-job, agadv:us-onet'),
('Route in','Two to five years of study in agriculture; practice on farms helps.','agadv:nl-akk, agadv:in-sms'),
('Licence','None in most countries; registration for agronomists in Brazil, a certificate for pesticide advice in Britain.','agadv:br-ex, agadv:uk-basis'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Full-time, much of it on the road; busier when crops grow.','agadv:br-pay, agadv:fr-cond'),
('Employers','Chambers of agriculture, public services, cooperatives, consultancies.','agadv:fr-job, agadv:br-pay, agadv:uk-tr')],
job=[("A farmer who has to decide about a new barn, a new crop or a sick field can ask somebody who knows many farms and has nothing to do but think about this one for a morning. The adviser comes to the yard, looks, asks and compares.",'agadv:fr-job, agadv:nl-akk'),
('The whole farm.',"A young farmer takes over, an old barn is too small, a field is for sale. The adviser goes through accounts, land, buildings and people, and draws up a plan with the family.",'agadv:fr-job'),
('One crop, one herd.',"Many specialise: vines, livestock, cereals. They walk the field or the shed, look for the cause of a poor result and propose what to change.",'agadv:fr-job, agadv:us-onet'),
('Seeing it done.',"Strips of two varieties side by side, a new machine at work, a sample of soil or hay sent to the laboratory. A leaflet goes with it.",'agadv:us-onet'),
('Groups.',"Evening meetings, courses, visits: ten farmers compare their figures and the adviser keeps the talk going.",'agadv:fr-job, agadv:us-onet'),
('Rules and forms.',"New regulations are explained, permits calculated. For a new barn in the Netherlands that means nitrogen, smells, and letters to a town and a province.",'agadv:fr-job, agadv:nl-ver'),
('From research to field.',"Indian farm science centres test new methods under the conditions of one district and train the people who will use them.",'agadv:in-kvk'),
('In the paper.',"Advisers write: technical notes, an article for the farming press, a report on the year's trials for the region.",'agadv:uk-tr, agadv:fr-job'),
('Speaking for farmers.',"American county agents also stand up for farmers in public, and find out what a district needs before they plan a programme.",'agadv:us-onet2'),
('Joint projects.',"Several farms buy one harvester together, or employ one worker between them. Somebody has to call the first meeting.",'agadv:fr-job'),
('Writing down.',"Each visit leaves a record: what was advised, and later, what came of it.",'agadv:us-onet'),
('Two kinds of adviser.',"One is paid by a public service or by the farmer. The other works for a firm or cooperative that also sells seed, feed and fertiliser, and reports to the sales side.",'agadv:br-pay, agadv:uk-tr, agadv:nl-akk')],
people='40/76/58, 42/80/62, 46/84/66, 46/82/66, 20/56/36',reason=(104,12,105,12),why='farm knowledge, figures and talking with people; near the forester, below the research scientist',
day=[('7.45.',"Car. Soil auger, boots, laptop, two flasks of coffee. One is for the farmer.",'agadv:us-onet, agadv:nl-akk'),
('8.30.',"Wheat with yellow stripes, dead straight. ``Disease?'' No. Disease does not drive a tractor.",'agadv:us-onet'),
('8.50.',"The spreader, then. Every second pass got too little nitrogen. Relief on one face, arithmetic on the other.",'agadv:nl-akk'),
('10.30.',"Dairy farm. The daughter wants to take over, the father wants to stay. The figures are the easy part.",'agadv:fr-job'),
('12.30.',"Sandwich in a lay-by. Eleven e-mails, three about the same form.",'agadv:us-ctx'),
('14.00.',"Trial plots. Twelve varieties, twelve signs, a wind that has taken two of them.",'agadv:us-onet, agadv:fr-job'),
('16.15.',"Notes into the system while they are still warm.",'agadv:us-onet'),
('20.00.',"Village hall. Fourteen farmers, one projector. The best question comes at the coat rack.",'agadv:fr-job, agadv:us-onet')],
routes=[("An adviser must know the farmers' words as well as the theory behind them. Study comes first, and a liking for farms with it.",'agadv:fr-cond, agadv:nl-akk'),
('Two or three years after school.',"In France farm colleges teach advice and farm business. The job page names two diplomas and counts 57 schools for them.",'agadv:fr-sch'),
('Professional degree.',"Dutch cooperatives ask for a degree from a university of applied sciences and a real interest in arable farming or livestock.",'agadv:nl-akk, agadv:nl-ver'),
('Agronomist, vet or animal scientist.',"Brazil's public services hire graduates of all three, and technicians from farm schools for the posts below them.",'agadv:br-pay, agadv:br-ex'),
('A master\'s degree.',"Necessary for the specialists of India's farm science centres. In the United States 70 per cent of those who know the job say that a newcomer needs one.",'agadv:in-sms, agadv:us-ctx'),
('Trainee consultant.',"The Scottish farming college takes trainees who learn beside experienced colleagues how to advise, and how to charge for it.",'agadv:uk-tr'),
('With a buddy.',"A new Dutch adviser is given a colleague for the first months.",'agadv:nl-ver'),
('Pesticides.',"In Britain an adviser who has a part in selling them needs the certificate for sale and supply. French advisers need their own certificate too.",'agadv:uk-basis, farmst:fr-certi'),
('What is learned.',"Soils, crops, animals, farm accounts, law, statistics of trials, how to run a meeting, and how to listen before speaking.",'agadv:fr-cond, agadv:us-onet')],
fig1=routes(['Secondary\\\\ school','Farm college\\\\ or degree','Work on\\\\ farms','Master\'s\\\\ degree','Junior\\\\ adviser','Specialist or\\\\ farm-business\\\\ adviser','Head of\\\\ service']),
fig1led='agadv:nl-akk, agadv:in-sms, agadv:fr-cond',fig1cap='Usual routes to advising farmers.',
rt=dict(fr=("farm-college diploma or bachelor in advice",'2 to 3 years','secondary-school diploma','agadv:fr-sch'),
nl=("professional degree in agriculture or livestock",'4 years','secondary school','agadv:nl-akk'),
es=("degree in agricultural engineering",'4 years','secondary school and entrance exam','farmp:es-av'),
pt=("degree in farm sciences",'3 years','secondary school','agadv:pt-job'),
br=("degree in agronomy, or a farm technician's course",'5 years; 2 years','secondary school','agadv:br-pay'),
**{'in':("master's degree in extension or a farm subject",'6 years in all','science subjects; entrance test','agadv:in-sms')},
id=("degree in agriculture",'4 years','secondary school','agadv:id-ix'),
sa=("degree in agriculture",'4 years','secondary school','scipay:sa-g9'),
us=("Bachelor's, often a master's degree",'4 to 6 years','secondary school','agadv:us-ark'),
uk=("degree in agriculture; trainee post",'3 to 4 years','A levels or equivalent','agadv:uk-tr')),
sel=[("Public services choose by examination or by degree. Firms ask for a degree and an ease with people.",'agadv:br-ex, agadv:nl-akk'),
('Minas Gerais.',"The notice of 2026 has 13 posts for agronomists and 86 for farm technicians. The test asks for at least 60 per cent of the points, and no subject may end at zero.",'agadv:br-ex'),
('Any town of the state.',"Whoever passes there agrees to work in any town of the state, and learns its name on the day of hiring.",'agadv:br-ex2'),
('Kashmir.',"21 specialists were wanted in June 2026, from agronomy and plant protection to flowers. One post in fruit science, one in soils.",'agadv:in-sms'),
('Arkansas.',"A bachelor's degree opens the door. Whoever adds a master's degree later gets a rise, once.",'agadv:us-ark'),
('Netherlands.',"The arable post was open to people with up to three years of practice. It asks for enthusiasm, independence and a sober manner, and experience in advice or sales is only a bonus.",'agadv:nl-akk'),
('Portugal.',"The organic farming association wants a degree, a driving licence, English, and readiness for field trips on several days a week.",'agadv:pt-job')],
st=dict(fr=('Farm colleges','57 schools for two diplomas','agadv:fr-sch'),
nl=('Universities of applied sciences','degree asked','agadv:nl-akk'),
es=('Schools of agricultural engineering','--','farmp:es-av'),
pt=('Farm schools of the polytechnics','--','agadv:pt-job'),
br=('Extension service of Minas Gerais','60 per cent in the test','agadv:br-ex'),
**{'in':('Farm science centres, Kashmir','21 posts','agadv:in-sms')},
id=('Farm faculties','--','agadv:id-ix'),
sa=('Farm faculties','--','scipay:sa-g9'),
us=('County offices, Arkansas','degree, no practice needed','agadv:us-ark'),
uk=('Scottish farming college','trainee posts','agadv:uk-tr')),
meas="Pay before tax of employees who advise farmers. Commissions and company cars are not counted. The French row shows the most frequent band, read by age. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('United States.',"Arkansas prints what a county agent gets on the first day: \\usd{41000} with a bachelor's degree, \\usd{46000} with a master's. The national median is \\usd{60220}.",'agadv:us-ark, agadv:us-ctx'),
('Head of a county office.',"\\usd{3000} to \\usd{9000} a year on top, depending on the number of colleagues. The money goes when the task does.",'agadv:us-ark, agadv:us-chair'),
('The Netherlands.',"\\eur{3196} to \\eur{5800} a month for an adviser to arable farmers, \\eur{3000} to \\eur{5000} for a beginner in permits.",'agadv:nl-akk, agadv:nl-ver'),
('France.',"Half-way through a career most advisers are in the band from \\eur{35000} to \\eur{39999} a year; after 43 in the next one.",'scipay:fr-471a'),
('Brazil.',"\\brl{5516.72} a month for the graduate and \\brl{3753.04} for the technician, both for 40 hours.",'agadv:br-pay'),
('India.',"\\inr{56100} a month at the start for a specialist, the level at which scientists begin.",'agadv:in-sms'),
('United Kingdom.',"A trainee consultant in Scotland had \\gbp{29383} to \\gbp{33168} in 2026.",'agadv:uk-tr'),
('Weak spots.',"Spain and Portugal show the graduates of farm agreements that do not mention advisers. In Indonesia and Saudi Arabia only the general scales of the state are known.",'farmp:es-av, farmp:pt-al, agadv:id-ix, scipay:sa-g9')],
cond=[('On the road.',"A French adviser drives all over one department and plans the days alone.",'agadv:fr-cond'),
('Freedom.',"Three in four American advisers say they have a lot of freedom to decide. All of them answer e-mail every day, and nine in ten the telephone.",'agadv:us-ctx'),
('Seasons.',"The calendar is the farmers' calendar. Plans are made before sowing, and the field is followed until harvest.",'agadv:fr-cond, agadv:nl-akk'),
('Meetings and shows.',"Courses, group meetings, farm shows and county fairs belong to the post.",'agadv:us-onet, agadv:fr-cond'),
('Fees and hours.',"In a consultancy each hour is written down and charged to somebody. Part of the job is winning the next client.",'agadv:uk-tr'),
('Between two sides.',"An adviser who also sells must show that the advice is good for the farm. The Dutch post puts the customer's profit first in so many words.",'agadv:nl-akk'),
('Time off.',"About 36 days a year at the Dutch cooperative, and some days at home.",'agadv:nl-ver'),
('Young people and homes.',"American county offices also run youth clubs and teach households about budgets, food and care, together with nurses and social workers. In Minas Gerais the service hires graduates for family welfare beside its agronomists.",'agadv:us-home, agadv:br-ex3'),
('Fields and screens.',"Nitrogen models, trial statistics and customer files are all on the laptop. A good hand with computers is asked for in France too.",'agadv:nl-ver, agadv:fr-cond, agadv:pt-job')],
fig2=moves(['Trainee','Adviser','Specialist','Head of\\\\ service'],['Farm','Seed or feed\\\\ trade','Teaching','Farm\\\\ projects']),
fig2led='agadv:fr-cond, agadv:uk-tr, agadv:us-ark',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Specialist.',"One field in depth: a crop, livestock, soils, plant protection, or the business side of a farm.",'agadv:fr-cond, agadv:in-sms'),
('Team or service.',"Leading other advisers, with a budget and contracts from ministries.",'agadv:fr-cond, agadv:uk-tr'),
('Trade.',"Seed, feed and machinery firms look for people whom farmers already trust.",'agadv:fr-cond, agadv:nl-akk'),
('Teaching.',"From evening courses for farmers to a farm school.",'agadv:fr-cond'),
('Self-employed.',"In a consultancy the experienced manage their own circle of clients, set the fees and guide younger colleagues. That is also what independence takes.",'agadv:uk-tr'),
('Research.',"Trials in farmers' fields can lead back to a research station.",'agadv:in-kvk, agadv:us-onet')],
rel=[r"\textbf{Agronomist} (\cref{ch:agronomist}): soil, seed and yield in detail.",r"\textbf{Animal scientist} (\cref{ch:animal-scientist}): feed and breeding.",
r"\textbf{Farm manager} (\cref{ch:farm-manager}): decides and answers for the result.",r"\textbf{Soil scientist} (\cref{ch:soil-scientist}): what lies under the field.",
r"\textbf{Forester} (\cref{ch:forester}): the same talks with owners of woods."],
prompt="""An agricultural adviser of about thirty-five, of Latin American appearance, in a plain green outdoor jacket and rubber boots, stands beside a farmer in an open farmyard, both looking at a handful of soil, a small car and a barn behind, low morning sun.
Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo or brand.""")
r('fr-sch','France, farm adviser: the job page lists two courses, taught at 57 schools','2; 57','courses; schools','FR-LAV-CONS')
r('us-chair','United States, Arkansas: the supplement of the head of a county office ends when the task is given up','rule','text','US-UADA-CO')
r('br-ex2','Brazil, notice of Minas Gerais: the candidate must be ready to work in any municipality of the state; the place is fixed when the person comes to be hired','rule','text','BR-EMATER26')
r('us-home','United States, the same occupation: household budgets, meals and time management with social and health workers; youth clubs (4-H)','list','text','US-ONET-FHM')
r('us-onet2','United States, the same occupation: advocate for farmers and their groups; collects data on the needs of the community for its programmes','list','text','US-ONET-FHM')
r('br-ex3','Brazil, notice of Minas Gerais: posts of social welfare extension for graduates in social sciences, home economics, nutrition, teaching or social work','rule','text','BR-EMATER26')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
