from h import *
from fin import fin
from uu import U
S='agronomist'; p='agron'
c=C(S,p,'agronomist',80,intro="Pay counts from the first paid year as an agronomist. Shared rows: `scipay`, `soils`, `indpay`.\nCodes (not printed): O*NET-SOC 19-1013.00; ISCO-08 2132; SOC 2020 2112; ROME A1303; CBO 2221-10.\nNot read: confea.org.br and agri.odisha.gov.in (no connection), careers.ahdb.org.uk (post withdrawn), werkzoeken.nl (403), findajob.dwp.gov.uk (error page).")
s=c.src; r=c.row
s('US-ONET-SPS','O*NET OnLine, 19-1013.00, soil and plant scientists',U['on-1013'])
s('UK-NCS-AGRON','National Careers Service, agronomist',U['ncs-agron'])
s('UK-CAFRE-BASIS','CAFRE, BASIS crop protection course, Northern Ireland',U['av-caf'])
s('UK-AFJ-TRAIN','Agricultural and Farming Jobs, trainee agronomist, vacancy 39400',U['ag-fj'])
s('NL-FARMFRITES','Magnet.me, Farm Frites, junior agronomist, November 2026',U['ag-nlj'])
s('ES-BOE-AGRON','Official gazette of Spain, 22 December 2025, competition for the corps of state agronomists',U['ag-boe2'])
s('PT-PORTO-AGR','Agroportal, City of Porto, técnico superior, May 2026',U['ag-porto'])
s('PT-ISA-AGR','Agroportal, Instituto Superior de Agronomia, técnico superior',U['ag-isa'])
s('BR-SERASA-PISO','Serasa Experian, minimum pay by profession, 2026',U['ag-serasa'])
s('BR-EMATER26','EMATER-MG, notice of competition 01/2026',U['emat'])
s('IN-KPSC-506','Kerala Public Service Commission, category 506/2024, Agricultural Officer',U['ag-ker'])
s('ID-AGRINAS','Pojoksatu, posts of the state palm company Agrinas Palma Nusantara, 2026',U['ag-agrin'])
r('us-tasks','United States, soil and plant scientists: advise farmers on land use, growth and erosion; experiments on yield, quality, resistance; responses of soils to management; control of weeds, diseases, pests; best methods of planting, spraying, harvest, storage; soil sampling devices; reports, seminars; standards for land reclamation; composting; soil problems on building sites','list','text','US-ONET-SPS')
r('us-ctx','United States, the same: more than 40 hours a week 48 %, 40 hours 52 %; e-mail every day 81 %; outdoors in all weathers every day 20 %, at least once a week 55 %; a lot of freedom to decide 52 %; indoors every day 33 %; exactness very or extremely important 76 %','48; 52; 81; 20; 55; 52; 33; 76','%','US-ONET-SPS')
r('us-edu','United States, the same: education required of a new entrant, answers: master 29 %, bachelor 24 %, doctorate 19 %','29; 24; 19','%','US-ONET-SPS')
r('uk-ncs','United Kingdom, careers service: 27,000 at the start to 60,000 with experience; 37 to 40 hours; travels often; protective clothing; advises on soil health, disease, crop quality; treatment plans; field trials; satellite and drone images; driving licence','27000; 60000; 37-40','GBP a year; hours a week','UK-NCS-AGRON')
r('uk-routes','United Kingdom, careers service: degree or higher diploma in agriculture, biology, crop science, ecology; graduate schemes of consultancies, seed and chemical firms, charities, government; crop technician apprenticeship of about two years; a foundation award in agronomy for newcomers','list','text','UK-NCS-AGRON')
r('uk-basis','United Kingdom: the BASIS certificate in crop protection is a legal requirement for those who advise on pesticides or sell them','rule','text','UK-NCS-AGRON')
r('uk-prog','United Kingdom, careers service: may specialise in precision farming, such as laser weeding, or in nutrition plans for fruit and vegetables; a master\'s and work as a consultant','list','text','UK-NCS-AGRON')
r('uk-course','Northern Ireland, farm college: certificate course of 16 days spread over an academic year; weeds, pests, diseases, crop growth, storage, safe use; ends with multiple-choice paper and identification of samples among other tests','16','days','UK-CAFRE-BASIS')
r('uk-train','United Kingdom, trainee agronomist with a dealer, advertisement of 2024: 28,000 to 30,000 a year; two years of training; no advice before the certificate, then one year under supervision; soil sampling, trials, open days, data; follows the product and pricing strategy of the firm; stays with label rules','28000; 30000; 2; 1','GBP a year; years','UK-AFJ-TRAIN')
r('nl-junior','Netherlands, potato processor, junior agronomist, November 2026: 3,728 to 4,859 a month at 40 hours, scale 7 of the company agreement; 8 % holiday allowance; 24 days off; degree; up to three years of practice; coordinates the research on varieties, trial fields, quality of seed potatoes; visits growers; home working possible','3728; 4859; 40; 24; 8','EUR a month; hours; days; %','NL-FARMFRITES')
r('nl-yr','Calculation from agron:nl-junior, even growth over ten years, 113.10 a year: 3,954.20 to 4,067.30 after two to three years; 4,293.50 after five','3954.20; 4067.30; 4293.50','EUR a month','NL-FARMFRITES')
r('es-corps','Spain, corps of state agronomists, notice of December 2025: open to graduates with the title that allows the profession of agronomist; examinations one after another, English at level B2; training course of up to 3 months with pay as a trainee civil servant; 44 places in the table for free entry (49 in the text), 35 for internal promotion','44; 35; 3','places; months','ES-BOE-AGRON')
r('es-26','Calculation from vphoff:es-a1, group A1 with level 26: 30,586.30 a year; with one three-year supplement of 706.60 31,292.90; with three 32,706.10','30586.30; 31292.90; 32706.10','EUR a year','ES-BOE-AGRON')
r('pt-porto','Portugal, City of Porto, May 2026: permanent post, técnico superior, for a degree in forest, agro-forest or agricultural engineering: 1,499.15 a month; studies, programmes, projects','1499.15','EUR a month','PT-PORTO-AGR')
r('pt-isa','Portugal, school of agronomy in Lisbon, fixed-term post in research support: 1,442.57 a month, 1,972.04 with a doctorate','1442.57; 1972.04','EUR a month','PT-ISA-AGR')
r('br-floor','Brazil, legal minimum pay of engineers, architects and agronomists (law 4.950-A of 1966): 7,272 a month for 6 hours a day, 10,302 for 8; frozen on the minimum wage of 2022 by the supreme court','7272; 10302','BRL a month','BR-SERASA-PISO')
r('br-reg','Brazil: agronomists must be registered with the regional council of their profession; the extension service of Minas Gerais asks for it','rule','text','BR-EMATER26')
r('br-public','Brazil, extension service of Minas Gerais 2026, agronomist: 5,516.72 a month for 40 hours, about half the legal minimum of the profession (5,516.72/10,302 = 0.54)','5516.72; 0.54','BRL a month; ratio','BR-EMATER26')
r('in-ker','India, Kerala, Agricultural Officer of the farm department, notification of December 2024: 55,200 to 1,15,300 a month; degree in agriculture or horticulture of four years after school; a higher degree does not replace it; age 20 to 37; posts of seed analyst and technical assistant filled from the same list','55200; 115300; 20-37','INR a month; years','IN-KPSC-506')
r('in-yr','Calculation from agron:in-ker, 3 % a year: 58,562 to 60,319; 63,992; 74,184','58562; 60319; 63992; 74184','INR a month','IN-KPSC-506')
r('id-palm','Indonesia, state palm company, 2026, field assistant for the crop: degree in farming, agronomy or plantations; two years of practice; coordinates 500 to 1,000 hectares; oil palms before and in bearing, replanting; budgets, administration, reports; no pay given','2; 500-1000','years; hectares','ID-AGRINAS')
b=2773184
q=[round(b*x,2) for x in (1.0315,1.0640,1.1677)]
four(c,'fr',((30000,34999),(35000,39999),(40000,49999),(40000,49999)),'year','',2023,'EEEE',('scipay:fr-381b',)*4,'Most frequent pay band of 2023, engineers in farming, fisheries and forests.',('band at 23 to 26 years','band at 27 to 30 years','band at 31 to 34 years','band at 35 to 38 years'),desc=('band of engineers in farming aged 23 to 26 (scipay:fr-381b), age taken for experience','band at 27 to 30','band at 31 to 34','band at 35 to 38'),src='INSEE-BTS2023',unit='EUR a year')
four(c,'nl',(3728,(3954.20,4067.30),4293.50,4859),'month',12,2026,'SEEE',('agron:nl-junior','agron:nl-yr','agron:nl-yr','agron:nl-junior'),'Potato processor, scale 7 of its own agreement, 40 hours; the top assumed after ten years.',('','even growth in the scale assumed','even growth in the scale assumed','top of the scale assumed'),desc=('','even growth over ten years assumed (agron:nl-yr)','even growth over ten years assumed (agron:nl-yr)','top of the published scale (agron:nl-junior), assumed after ten years'),src='NL-FARMFRITES',unit='EUR a month')
four(c,'es',(30586.30,30586.30,31292.90,32706.10),'year','',2026,'EEEE','agron:es-26 vphoff:es-a1','Corps of state agronomists, group A1; the supplement of the post itself is not included.','level 26 assumed',desc='salary of group A1 with level 26 (agron:es-26), level assumed',src='ES-BOE-AGRON',unit='EUR a year')
pt_ts(c,'agron:pt-porto','City of Porto, post for a degree in agricultural or forest engineering, first position of the degree career.')
four(c,'br',(10302,10302,10921.33,11467.40),'month',13,2026,'SSEE',('agron:br-floor','agron:br-floor','soils:br-pay','agron:br-ana soils:br-pay'),'Legal minimum of the profession for eight hours a day; not binding on every public employer.',('','','pay of a research analyst assumed','pay of a research analyst assumed'),desc=('','','base pay of an analyst of the national farm research company (soils:br-pay), assumed','the same with one supplement of 5 % (agron:br-ana)'),src='BR-SERASA-PISO',unit='BRL a month')
r('br-ana','Calculation from soils:br-pay: 10,921.33 x 1.05','11467.40','BRL a month','BR-EMBRAPA-ED24')
four(c,'in',(55200,(58562,60319),63992,74184),'month',12,2024,'SEEE',('agron:in-ker',)+('agron:in-yr',)*3,'Agricultural Officer in Kerala, basic pay without allowances.',('',)+('entry pay with 3 per cent a year assumed',)*3,desc=('',)+('entry pay with 3 per cent a year (agron:in-yr), assumed',)*3,src='IN-KPSC-506',unit='INR a month')
idn(c,'','Civil service, basic pay of a graduate; no pay of plantation agronomists found.',kinds='EEEE',why='assumed for an agronomist')
sa(c,'8','for a graduate')
four(c,'us',((48680,61660),(61660,78850),78850,103740),'year','',2025,'EEEE',('farmp:us-w4',)*4,'National pay survey of soil and plant scientists, May 2025.',('lowest tenth to lower quarter','lower quarter to median','median assumed','upper quarter assumed'),desc=('10th to 25th percentile of soil and plant scientists (farmp:us-w4), assumed','25th percentile to median','median','75th percentile'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(27000,(28000,30000),(34000,43500),60000),'year','',2026,'GSEG',('agron:uk-ncs','agron:uk-train','agron:uk-yr','agron:uk-ncs'),'Careers service; the second figure is a trainee post with a dealer, advertised in 2024.',('','','from a third of the way to half of the way between start and experienced',''),desc=('','','from a third of the way to half of the way between 28,000 and 60,000 of agron:uk-ncs and agron:uk-train',''),src='UK-NCS-AGRON',unit='GBP a year')
r('uk-yr','Calculation between agron:uk-ncs (27,000 and 60,000): a fifth of the way 33,600, half of the way 43,500; rounded to 34,000 and 43,500','33600; 43500','GBP a year','UK-NCS-AGRON')
d=dict(slug=S,title='Agronomist',no=80,prefix=p,codes='O*NET-SOC 19-1013.00; ISCO-08 2132; SOC 2020 2112; ROME A1303; CBO 2221-10',art='an agronomist',plural='agronomists',
img='agronomist-field',cap='The answer to a yellow leaf often sits at its root.',
glance=[('The job','Finds out what a crop needs, by trials and by walking fields.','agron:us-tasks, agron:uk-ncs'),
('Route in','Degree in agronomy or plant science, four to five years.','agron:in-ker, agron:es-corps'),
('Licence','Registration in Brazil and a protected title in Spain; a certificate for pesticide advice in Britain.','agron:br-reg, agron:es-corps, agron:uk-basis'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 to 40 a week in Britain; half of American soil and plant scientists work more than 40.','agron:uk-ncs, agron:us-ctx'),
('Employers','Farm departments, food and seed firms, dealers, plantations, research.','agron:in-ker, agron:nl-junior, agron:id-palm, agron:uk-routes')],
job=[("An agronomist studies crops where they grow: why one part of a field yields less than another, which variety suits a soil, what a plant lacks and what is eating it. The findings go to people who have to sow again next season.",'agron:us-tasks'),
('Walking the crop.',"Leaves, stems, roots, weeds, insects. The agronomist counts plants, digs holes, takes samples of the soil and sends them away.",'agron:uk-ncs, agron:uk-train'),
('The plan.',"What to sow, when, how thick, with how much fertiliser, and how to deal with disease: chemical, biological or by doing nothing yet.",'agron:uk-ncs, agron:us-tasks'),
('Trials.',"Small plots compare varieties, doses and dates. The result depends on soil and climate, so trials are repeated in several places.",'agron:us-tasks, agron:nl-junior'),
('Numbers.',"Yields, analyses and weather go into tables. Trial results are worked out before anybody hears that one variety is better.",'agron:nl-junior, agron:us-tasks'),
('From above.',"Satellites and drones show where a field is thin. Somebody still has to go to that corner and look.",'agron:uk-ncs'),
('For the factory.',"A maker of chips needs potatoes of one size and one colour, year after year. Its agronomists test new varieties with the breeders and watch over the seed potatoes.",'agron:nl-junior'),
('On a plantation.',"An assistant in an Indonesian oil-palm company is responsible for 500 to 1,000 hectares: young trees, bearing trees, replanting, budget and reports.",'agron:id-palm'),
('For the state.',"An Agricultural Officer in Kerala belongs to the farm department. From the same list the state takes its seed analysts.",'agron:in-ker'),
('Soil that has suffered.',"Agronomists also work where land is polluted, washed away or dug up for building, and say how it can grow something again.",'agron:us-tasks'),
('Keeping the harvest.',"The work goes on after the combine: how best to plant, spray, cut, store and transport a crop are all questions for trials.",'agron:us-tasks'),
('Selling as well.',"British dealers offer a crop plan and deliver the products it names. Their agronomists sell both, and some help with applications for public money.",'agron:uk-train'),
('Telling people.',"Reports, leaflets, seminars, and a clear word at the field gate.",'agron:us-tasks')],
people='44/80/62, 46/82/64, 28/68/48, 38/76/58, 20/56/36',reason=(107,12,110,12),why='plant and soil science, trials and statistics; level with the forester, below the soil scientist',
day=[('6.30.',"Rubber boots, spade, a tablet in a plastic bag. Rain since four.",'agron:uk-ncs, agron:us-ctx'),
('7.15.',"Potatoes, field one. Every tenth plant gets turned over. Small brown spots, underside of the leaf.",'agron:uk-ncs'),
('7.40.',"Two leaves under the hand lens. Not the bad disease. The other one.",'agron:uk-ncs'),
('9.00.',"Trial field. Twenty-four varieties with numbers instead of names, so that nobody can have a favourite.",'agron:nl-junior'),
('11.30.',"Soil samples, eighteen bags. Bag eleven has no label. Back to the corner by the ditch.",'agron:uk-train'),
('13.30.',"Desk. The drone picture has a pale stripe exactly where the old farm track used to run.",'agron:uk-ncs'),
('15.00.',"Statistics. Variety 17 leads by four per cent. The error is five. So: no winner.",'agron:us-tasks, agron:nl-junior'),
('16.30.',"Call from a grower. ``Spray or wait?'' Wait. Look again on Thursday.",'agron:uk-ncs')],
routes=[("Agronomy is a university subject in its own right in most of the ten countries. It joins botany, soil, chemistry, statistics and farm economics.",'agron:in-ker, agron:es-corps, agron:uk-routes'),
('A degree in agriculture.',"Kerala insists on the four-year degree in agriculture or horticulture. Even a master's degree does not help somebody whose first degree was in another subject.",'agron:in-ker'),
('Agronomist as a title.',"Spain opens its state corps only to people with the title that allows them to practise the regulated profession. In Brazil a graduate registers with the council of the profession before working.",'agron:es-corps, agron:br-reg'),
('Other sciences.',"Britain also takes graduates in biology, ecology or crop science, and has schemes for them at consultancies, seed firms, charities and ministries.",'agron:uk-routes'),
('From the farm.',"A crop technician learns during an apprenticeship of about two years. A foundation award introduces agronomy to people who have never grown a crop.",'agron:uk-routes'),
('The certificate.',"Nobody in Britain may advise on pesticides without it. In Northern Ireland the course takes 16 days, spread over a year, and ends among other things with weeds and pests to be named.",'agron:uk-basis, agron:uk-course'),
('Two years beside others.',"A British trainee first carries samples and enters data. After the certificate comes a year of advice with an experienced colleague looking on.",'agron:uk-train'),
('A higher degree.',"American views are divided: 29 per cent of those asked expect a master's degree of a newcomer, 24 a bachelor's and 19 a doctorate.",'agron:us-edu'),
('Useful beside it.',"A driving licence, English, and summers spent working on a farm.",'agron:uk-ncs, agron:nl-junior, agron:uk-farm')],
fig1=routes(['Secondary\\\\ school','Degree in\\\\ agronomy','Trainee in\\\\ the field','Certificate or\\\\ registration','Agronomist','Senior\\\\ agronomist','Consultant or\\\\ trials manager']),
fig1led='agron:uk-train, agron:br-reg, agron:uk-prog',fig1cap='Usual routes to agronomy.',
rt=dict(fr=("engineering degree in agronomy",'5 years','secondary-school diploma','scipay:fr-381b'),
nl=("degree from a university of applied sciences or a university",'4 to 5 years','secondary school','agron:nl-junior'),
es=("title of agronomist",'5 to 6 years','secondary school and entrance exam','agron:es-corps'),
pt=("degree in agricultural engineering",'3 years','secondary school','agron:pt-porto'),
br=("degree in agronomy, registration",'5 years','secondary school and entrance exam','agron:br-reg'),
**{'in':("degree in agriculture or horticulture",'4 years','science subjects','agron:in-ker')},
id=("degree in agronomy or plantations",'4 years','secondary school','agron:id-palm'),
sa=("degree in plant production",'4 years','secondary school','scipay:sa-g8'),
us=("Bachelor's or master's degree in agronomy",'4 to 6 years','secondary school','agron:us-edu'),
uk=("degree, then certificate in crop protection",'3 to 5 years','A levels or equivalent','agron:uk-routes, agron:uk-basis')),
sel=[("Food firms choose by interview and degree, states by examination. The examination is the harder door.",'agron:nl-junior, agron:es-corps'),
('Spain.',"The notice of December 2025 lists 44 places for free entry. Candidates pass one paper after another, among them English at the level B2, and then a paid course of up to three months.",'agron:es-corps'),
('Kerala.',"The state draws up a list of successful candidates, aged 20 to 37, and calls them as posts fall vacant. It stays in force for one to three years.",'agron:in-ker, agron:in-list'),
('Oil palm.',"Two years of practice as a field assistant, and proof of having led work on 500 hectares or more. A degree alone does not do.",'agron:id-palm'),
('Netherlands.',"The potato firm wanted somebody at the beginning of a career, exact in work, with good Dutch and English and a taste for farming.",'agron:nl-junior'),
('Portugal.',"Porto advertised one permanent post in 2026 for three kinds of engineers: forest, agro-forest, agricultural.",'agron:pt-porto'),
('A company\'s own rules.',"The Dutch salary comes from an agreement made for this one firm. Its scale 7 is meant for beginners with a degree and up to a few years of work.",'agron:nl-junior'),
('Britain.',"Farm experience is an advantage, says the careers service, and suggests colleges and farms nearby as places to get it.",'agron:uk-farm')],
st=dict(fr=('Schools of agronomy','--','scipay:fr-381b'),
nl=('Potato processor','up to 3 years of practice','agron:nl-junior'),
es=('Corps of state agronomists','44 places, examination','agron:es-corps'),
pt=('City of Porto','degree, public competition','agron:pt-porto'),
br=('Farm research company, soil analyst','442 applicants a post','soils:br-ana'),
**{'in':('Farm department of Kerala','state examination','agron:in-ker')},
id=('State palm company','2 years of practice','agron:id-palm'),
sa=('Farm faculties','--','scipay:sa-g8'),
us=('Farm faculties of the states','--','agron:us-edu'),
uk=('Certificate in crop protection','16 days in a year','agron:uk-course')),
meas="Pay before tax of employees; allowances are left out. The French row shows the most frequent band, read by age. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Brazil.',"A law of 1966 fixes a minimum for engineers, architects and agronomists: \\brl{10302} a month for eight hours a day and \\brl{7272} for six. The supreme court has frozen it on the figures of 2022.",'agron:br-floor'),
('Not everywhere.',"The public extension service of Minas Gerais offered \\brl{5516.72} in 2026, about half of that.",'agron:br-public'),
('The Netherlands.',"\\eur{3728} to \\eur{4859} a month for a junior in a potato firm, plus 8 per cent holiday allowance.",'agron:nl-junior'),
('United Kingdom.',"\\gbp{27000} at the start and \\gbp{60000} with experience. A dealer offered its trainees \\gbp{28000} to \\gbp{30000}.",'agron:uk-ncs, agron:uk-train'),
('United States.',"The middle soil and plant scientist earned \\usd{78850} in 2025, and one in four more than \\usd{103740}.",'farmp:us-w4'),
('India.',"\\inr{55200} a month on the first day in Kerala. The scale ends at \\inr{115300}.",'agron:in-ker'),
('Portugal.',"\\eur{1499.15} a month in a town hall. A research post in Lisbon gave \\eur{1442.57}, or \\eur{1972.04} to a doctor.",'agron:pt-porto, agron:pt-isa'),
('Spain.',"The figures are salary and level only. Each post has a supplement of its own, which the notice does not give.",'agron:es-26'),
('Weak spots.',"Indonesian plantations and Saudi farms publish no pay. The general scales of the state stand in for them.",'agron:id-palm, scipay:id-pns3, scipay:sa-g8')],
cond=[('Outdoors and in.',"One American in five is out in all weathers every day, and more than half at least once a week. A third are indoors every day.",'agron:us-ctx'),
('Hours.',"Half work 40 hours, the other half more. In Britain spring and autumn are the peaks, when everybody helps out.",'agron:us-ctx, agron:uk-train'),
('Travel.',"Growers, trial fields and meetings lie far apart. British agronomists travel often.",'agron:uk-ncs, agron:nl-junior'),
('Protection.',"Gloves and protective clothing where crops have been sprayed.",'agron:uk-ncs, agron:uk-course'),
('Weather, bags, spades.',"A trainee's week: soil samples taken for colleagues, on foot or on a quad bike, demonstration plots staked out, open days set up.",'agron:uk-train2'),
('Days off.',"The Dutch contract has 24 days of holiday, with the possibility of buying more, and some work from home.",'agron:nl-junior'),
('Whose interest?',"An agronomist employed by a dealer follows the product and price strategy of the firm. The label, the environment and the law set the limits.",'agron:uk-train'),
('Freedom.',"Half say they have a lot of freedom to decide. For three in four, being exact is very important or more.",'agron:us-ctx'),
('Patience.',"A trial of a field crop runs from sowing to harvest. Whoever wants to compare years has to wait for them.",'agron:us-tasks'),
('Life on a plantation.',"The Indonesian posts are in Central Kalimantan and other regions, with a car for some of them and help with moving house.",'agron:id-palm2')],
fig2=moves(['Trainee','Agronomist','Senior\\\\ agronomist','Head of\\\\ agronomy'],['Research','Advice','Seed or food\\\\ firm','Farm\\\\ management']),
fig2led='agron:uk-train, agron:nl-junior, agron:uk-prog',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Senior agronomist.',"The Dutch post is advertised as the first step towards a senior role: more questions of one's own, less field work for others.",'agron:nl-junior'),
('Precision farming.',"Maps, sensors, weeding by laser: the newest special field.",'agron:uk-prog'),
('Fruit and vegetables.',"Nutrition plans for one crop at a time, from strawberries to lettuce.",'agron:uk-prog'),
('Consultant.',"With a master's degree and years of fields behind them, some advise under their own name.",'agron:uk-prog'),
('Research.',"New varieties, new ways against weeds and pests, and the paper that explains them.",'agron:us-tasks'),
('Running the estate.',"On a plantation the field assistant already leads people, budget and reports. The step to manager of an estate starts there.",'agron:id-palm')],
rel=[r"\textbf{Agricultural adviser} (\cref{ch:agricultural-adviser}): the whole farm, money included.",r"\textbf{Soil scientist} (\cref{ch:soil-scientist}): soil as a subject of its own.",
r"\textbf{Plant breeder} (\cref{ch:plant-breeder}): makes the varieties that the trials compare.",r"\textbf{Horticulturist} (\cref{ch:horticulturist}): the same for gardens and glasshouses.",
r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): sows it."],
prompt="""An agronomist of about twenty-six, of Southeast Asian appearance, wearing a plain khaki shirt, long trousers, boots and a sun hat, kneels between two rows of young maize and holds a pulled-up plant to look at its roots, a spade and a tray of small unlabelled soil bags beside them, hazy morning light.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('uk-farm','United Kingdom, careers service: some experience of farm work is an advantage; colleges, universities and local farms may help','rule','text','UK-NCS-AGRON')
r('in-list','India, Kerala, the same notification: the ranked list stays in force at least one year and at most three','1; 3','years','IN-KPSC-506')
r('id-palm2','Indonesia, state palm company: posts in Central Kalimantan (region 8) and elsewhere; among the benefits named for one post: company car, relocation help','list','text','ID-AGRINAS')
r('uk-train2','United Kingdom, trainee agronomist, the same advertisement: soil sampling for colleagues, quad bike training if one is used, demonstration sites, open days, support of customers with applications for public farm money','list','text','UK-AFJ-TRAIN')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
