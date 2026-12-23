from h import *
from fin import fin
from uu import U
S='plant-breeder'; p='pbreed'
c=C(S,p,'plant breeder',81,intro="Pay counts from the first paid year in breeding, for posts that lead or share a breeding programme. Shared rows: `scipay`, `plsc` (plant scientist), `soils`, `indpay`, `minw`.\nCodes (not printed): O*NET-SOC 19-1013.00; ISCO-08 2132; SOC 2020 2112; ROME K2402; CBO 2030-15.\nNot read: soybase.org and federalgovernmentjobs.us (robots.txt bars AI readers), jobdesk.limagrain.com and pauwp.pau.edu (no connection), jobs.ac.uk advertisements (withdrawn), Apecita offer 273340 (withdrawn).")
s=c.src; r=c.row
s('UK-PROSPECTS-PB','Prospects (Jisc), job profile: Plant breeder/geneticist',U['pb-pros'])
s('US-ARS-STILL','USAJOBS, research geneticist (plants), Agricultural Research Service, Stillwater',U['pb-usa1'])
s('ES-IMIDA-21','Murcia, farm research institute IMIDA, contract CI00021/2025, breeding of vegetables',U['pb-imida'])
s('NL-BAYER-PTC','Magnet.me, Bayer Crop Science, junior scientist for plant tissue culture, October 2026 (archived)',U['pb-magn'])
s('NL-FARMFRITES','Magnet.me, Farm Frites, junior agronomist, November 2026',U['ag-nlj'])
s('US-ONET-SPS','O*NET OnLine, 19-1013.00, soil and plant scientists',U['on-1013'])
r('uk-job','United Kingdom, plant breeder: picks plants with desirable traits, crosses them, tests the offspring in glasshouse and field, selects the best; useful traits: disease resistance, drought tolerance, appearance, yield; virus-free plants; detailed records through the whole cycle; watches competitors, defines the profile of a product; predicts costs; manages and trains technical and field staff; answers farmers; publishes','list','text','UK-PROSPECTS-PB')
r('uk-lab','United Kingdom: selection for genes of interest is faster with new techniques; laboratory work above all in winter; some work only in the laboratory; analysis in the office','list','text','UK-PROSPECTS-PB')
r('uk-pay','United Kingdom, plant breeders: about 22,000 a year at the start (below the legal minimum of 2026 for full-time work); up to 30,000 with some five years; 45,000 and more with much experience; private firms pay more, some with a car, medical insurance or shares; public bodies have fixed scales','22000; 30000; 45000','GBP a year','UK-PROSPECTS-PB')
r('uk-min','Calculation from minw:uk-nlw: 12.71 x 37.5 hours x 52 weeks','24784.50','GBP a year','UK-PROSPECTS-PB')
r('uk-hrs','United Kingdom: seasonal pattern, fairly long shifts, plants need care seven days a week; field trials in poor weather; travel and nights away at times to breeders, farmers, shows; self-employment unlikely','7','days','UK-PROSPECTS-PB')
r('uk-study','United Kingdom: a good degree in agriculture, biology, biotechnology, genetics, crop science, horticulture; many breeders hold a higher degree; with a diploma only technical posts, further study may lead up; doctorate for senior research posts; a project or doctorate paid by industry helps','list','text','UK-PROSPECTS-PB')
r('uk-few','United Kingdom: few vacancies, few applicants; those with experience and a fitting subject have a strong chance; most firms take students in summer, above all for the harvest','list','text','UK-PROSPECTS-PB')
r('uk-emp','United Kingdom: most commercial breeding is done by private firms; also universities, public research centres, seed specialists; the trade society has more than 75 members','75','members','UK-PROSPECTS-PB')
r('uk-next','United Kingdom: structured training in some firms; study leave or part-time study for a doctorate; experience abroad; vacancies abroad are few, often short, and ask for experience overseas','list','text','UK-PROSPECTS-PB')
r('uk-new','United Kingdom: new field of synthetic biology, plants that make proteins, medicines or fuels; the posts differ from those of breeders','list','text','UK-PROSPECTS-PB')
r('us-ars','United States, federal farm research, Stillwater (peanuts and small cereals), research geneticist for plants: 89,508 to 138,370 a year, grades 12 to 13, promotion possible to 15; aims: agronomic and nutritional quality, higher yield, new uses, less damage by diseases and pests; permanent; occasional travel; some telework','89508; 138370; 12-13; 15','USD a year; grades','US-ARS-STILL')
r('us-deg','United States, the same: degree in plant genetics or a basic biological science with at least 9 semester hours in genetics; most students of the field go on to graduate study, because undergraduate teaching of genetics may be limited','9','hours','US-ARS-STILL')
r('us-med','Calculation from agron and farmp:us-w4: from the median of soil and plant scientists, 78,850, to the lowest pay of the federal post, 89,508','78850; 89508','USD a year','US-ARS-STILL')
r('es-imida','Spain, Murcia, public institute, one contract of 2025 in the team for vegetable breeding: keeps the seed bank; describes plants by looks and genes; DNA tests and markers; controlled crosses and selection; plans trials in field, glasshouse, laboratory; recovers traditional varieties; tests seeds for disease; seeds stored at -18 and 4 degrees','-18; 4','degrees Celsius','ES-IMIDA-21')
r('nl-ptc','Netherlands, seed firm, junior scientist for plant tissue culture, October 2026: 4,457 to 5,571 a month for two to five years of practice; cell methods for the production of vegetable seed; experiments, protocols, own projects','4457; 5571; 2-5','EUR a month; years','NL-BAYER-PTC')
r('nl-breeders','Netherlands: a potato processor tests the new varieties of the breeding firms in its own trial fields before it uses them','rule','text','NL-FARMFRITES')
r('us-own','United States, soil and plant scientists: experiments to develop new or improved varieties, for yield, quality, disease resistance, nutrition or adaptation to soils and climates','list','text','US-ONET-SPS')
r('br-res','Brazil, Embrapa, researcher, calculation from soils:br-pay: 12,814.61 with 18 % for a master, and the same with one and two supplements of 5 % of base pay: 15,121.24; 15,761.97; 16,402.70','15121.24; 15761.97; 16402.70','BRL a month','BR-EMBRAPA-ED24')
four(c,'fr',((32496,48360),(35000,39999),(40000,49999),(40000,49999)),'year','',2026,'SEEE',('pbreed:fr-yr plsc:fr-inrae','scipay:fr-342g','scipay:fr-342g','scipay:fr-342g'),'Permanent post in plant genetics at the farm research institute, 2026; then the most frequent pay band of research engineers in public research, 2023.',('','band at 27 to 30 years','band at 31 to 34 years','band at 35 to 38 years'),desc=('','band of engineers of public research aged 27 to 30 (scipay:fr-342g)','band at 31 to 34','band at 35 to 38'),src='INSEE-BTS2023',unit='EUR a year')
r('fr-yr','Calculation from plsc:fr-inrae: 2,708 and 4,030 a month, times 12','32496; 48360','EUR a year','INSEE-BTS2023')
four(c,'nl',(3640,(3808,4457),(4457,5571),5571),'month',12,2026,'ESSE',('scipay:nl-wr26','scipay:nl-wr26 pbreed:nl-ptc','pbreed:nl-ptc','pbreed:nl-ptc'),'Public farm research, scale 9, then a seed firm, scientist with two to five years of practice.',('first step of scale 9 assumed','','','top of the published range assumed'),desc=('first step of scale 9 of the research institutes (scipay:nl-wr26), assumed','','','top of the published range (pbreed:nl-ptc), assumed after ten years'),src='NL-BAYER-PTC',unit='EUR a month')
four(c,'es',(36675.74,36675.74,37382.34,38795.54),'year','',2026,'EEEE','scipay:es-csic','National research council, group A1, level 24.','post of a research technician assumed',desc='research technician of the national council, group A1, level 24 (scipay:es-csic), assumed for breeding',src='ES-IMIDA-21',unit='EUR a year')
four(c,'pt',(1499.15,1762.31,1762.31,2028.62),'month',14,2026,'EEEE','scipay:pt-ts','Degree career of the public service; no post for breeding read.',('first position assumed','second position assumed','second position assumed','third position assumed'),desc=('first position of the degree career (scipay:pt-ts), assumed','second position, assumed','second position, assumed','third position, assumed'),src='DGAEP-SRAP',unit='EUR a month')
four(c,'br',(15121.24,15121.24,15761.97,16402.70),'month',13,2024,'SSSS','pbreed:br-res soils:br-pay','Embrapa, researcher with a master\'s degree, and 5 per cent more for each five years.')
four(c,'in',(37000,(37000,42000),67000,69700),'month',12,2026,'SSSE',('plsc:in-srf','plsc:in-srf','plsc:in-ra','scipay:in-l11'),'Farm research institute in New Delhi: fellow for mustard seed, then associate for maize breeding with a doctorate; fixed-term posts.',('','','','level 11 of the central matrix assumed'),desc=('','','','second cell of pay level 11 (scipay:in-l11), assumed for a permanent scientist'),src='IN-7CPC-RULES',unit='INR a month')
four(c,'id',(2903600,2995000,(3089300,3220000),(3390500,3683400)),'month',12,2024,'EEEE','scipay:id-pns3b','Civil service, entry with a master\'s degree, basic pay; allowances come on top.','civil-service scale assumed',desc='civil-service basic pay with a master (scipay:id-pns3b), assumed for a breeder in public research',src='ID-BKN-PP5',unit='IDR a month')
sa(c,'9','for a graduate with a master\'s degree')
four(c,'us',((61660,78850),(78850,89508),(89508,138370),(103740,138370)),'year','',2026,'EESE',('farmp:us-w4','farmp:us-w4 pbreed:us-med','pbreed:us-ars','farmp:us-w4 pbreed:us-ars'),'Soil and plant scientists in general (2025), then one federal post in Oklahoma (2026).',('lower quarter to median','median to the lowest federal pay','','upper quarter to the top of the federal range'),desc=('25th percentile to median of soil and plant scientists (farmp:us-w4)','median to the lowest pay of the federal post (pbreed:us-med)','','75th percentile to the top of the federal range (pbreed:us-ars)'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(24784.50,(24784.50,30000),30000,45000),'year','',2026,'EEGG',('pbreed:uk-min minw:uk-nlw','pbreed:uk-min pbreed:uk-pay','pbreed:uk-pay','pbreed:uk-pay'),'Careers site for graduates; its figure for beginners lies below the legal minimum, which is shown instead.',('legal minimum for 37.5 hours','legal minimum to the figure for five years','',''),desc=('legal minimum of 2026 for 37.5 hours a week (pbreed:uk-min)','from the legal minimum to the pay after some five years (pbreed:uk-pay)','',''),src='UK-PROSPECTS-PB',unit='GBP a year')
d=dict(slug=S,title='Plant breeder',no=81,prefix=p,codes='O*NET-SOC 19-1013.00; ISCO-08 2132; SOC 2020 2112; ROME K2402; CBO 2030-15',art='a plant breeder',plural='plant breeders',
img='plant-breeder-greenhouse',cap='A brush, a bag and a label: one cross of many hundreds.',
glance=[('The job','Crosses plants and selects the best offspring until a new variety stands.','pbreed:uk-job'),
('Route in','Degree in genetics or plant science, often a master\'s or a doctorate.','pbreed:uk-study, pbreed:us-deg'),
('Licence','None.','pbreed:uk-study'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Seasonal: long days when plants flower and ripen.','pbreed:uk-hrs'),
('Employers','Seed firms above all; public research, universities.','pbreed:uk-emp')],
job=[("A plant breeder changes what a plant can do: carry more grain, resist a disease, live with less water, look better on a shelf. The way there is old and simple. Cross two plants, sow the seeds, keep the best and begin again.",'pbreed:uk-job, pbreed:us-own'),
('Setting the goal.',"What will growers want in ten years? A crop that stands drought, one that a disease leaves alone, a fruit of an even colour. The breeder writes the profile and counts the cost.",'pbreed:uk-job'),
('Making the cross.',"Pollen from one plant goes to the flower of another. Their seeds give the material for the next trials.",'pbreed:uk-job, pbreed:es-imida'),
('Selecting.',"Row after row is judged by eye and by scales. The plants that show what is wanted are kept and go on to the next trial.",'pbreed:uk-job'),
('Reading the genes.',"A scrap of leaf shows whether a seedling carries the gene that is wanted, long before the plant bears fruit. Weak candidates leave earlier.",'pbreed:uk-job, pbreed:uk-lab, pbreed:es-imida'),
('Trials.',"The best lines are grown in glasshouses and fields against the varieties already on sale, and customers test them as well. A Dutch maker of chips has its own trial fields for the potatoes of the breeding firms.",'pbreed:uk-job, pbreed:nl-breeders'),
('The seed bank.',"In Murcia the breeding team also looks after a collection of seeds, dried and kept at minus 18 degrees. Old varieties of the region are found again, cleaned of disease and sown.",'pbreed:es-imida'),
('Not only food.',"In northern France a researcher breeds a tall grass, miscanthus, as raw material for energy and for clean water. Field trials and climate chambers feed a calculation that predicts from the genes which plants are worth growing.",'plsc:fr-inrae'),
('Clean plants.',"Some crops are grown on from a few cells in a glass, free of virus. The method also helps to produce seed.",'pbreed:uk-job, pbreed:nl-ptc'),
('Records.',"Who were the parents, what did the plant look like, how did it fare in a wet year? The records follow the material through the whole cycle.",'pbreed:uk-job'),
('The others.',"Seed firms watch what their competitors bring out. Farmers, agronomists and other scientists ring with questions.",'pbreed:uk-job'),
('A team.',"Technicians, field staff and, in summer, students. The breeder plans their season and trains them.",'pbreed:uk-job, pbreed:uk-few')],
people='48/86/68, 48/84/66, 24/62/42, 38/74/56, 22/58/40',reason=(111,12,112,12),why='genetics, statistics and long series of trials; level with the plant scientist, above the agronomist',
day=[('7.00.',"Glasshouse, compartment four. The peppers opened overnight. Pollen does not wait for coffee.",'pbreed:uk-job'),
('7.10.',"Tweezers, brush, small paper bag, tag. Again. Again. Forty-one crosses.",'pbreed:uk-job, pbreed:es-imida'),
('9.30.',"Results from the laboratory. Of 384 seedlings 97 carry the resistance. The rest go to compost before lunch.",'pbreed:uk-lab, pbreed:es-imida'),
('11.00.',"Meeting about costs. Somebody asks when the variety will be ready. ``Which one?''",'pbreed:uk-job'),
('13.00.',"Field. Rows 1 to 120, score from one to nine. Row 63 is beautiful. Row 63 also fell over in June.",'pbreed:uk-job'),
('15.00.',"A student holds the measuring stick, proudly, upside down.",'pbreed:uk-few'),
('16.00.',"Records. Father, mother, date, weather. The most boring hour, and the only one that will still matter in eight years.",'pbreed:uk-job'),
('17.30.',"One last look at the peppers. Two bags have come off.",'pbreed:uk-hrs')],
routes=[("There is no school for breeders alone. They come from genetics, biology, crop science or horticulture and learn the craft in a programme that was running before they arrived.",'pbreed:uk-study, pbreed:uk-next'),
('First degree.',"Agriculture, biology, biotechnology, genetics, horticulture. American federal research counts the hours: at least 9 semester hours of genetics.",'pbreed:uk-study, pbreed:us-deg'),
('Why most go on.',"Genetics fills only a small part of many bachelor's courses. Most students of the subject therefore add a master's degree or a doctorate.",'pbreed:us-deg'),
('A master\'s in breeding.',"Valencia has one of its own, for 25 students at most. In Wageningen breeding is part of the master's in plant sciences.",'plsc:es-upv, plsc:nl-wur'),
('With a firm.',"A thesis or a doctorate paid by a seed firm gives two things at once, a subject and the people who might hire later.",'pbreed:uk-study'),
('Summer work.',"Most breeding firms take students for the harvest of the trials. Firms prefer people who have seen a season from inside.",'pbreed:uk-few'),
('From the technical side.',"With a two-year diploma one starts as a technician. Some study further and move up.",'pbreed:uk-study'),
('Training inside.',"Firms teach the methods, some in a fixed programme through several departments. Conferences do the rest.",'pbreed:uk-next')],
fig1=routes(['Secondary\\\\ school','Degree in\\\\ biology or crops','Summers in\\\\ trials','Master\'s or\\\\ doctorate','Junior\\\\ breeder','Breeder of\\\\ one crop','Head of\\\\ breeding']),
fig1led='pbreed:uk-study, pbreed:uk-few, pbreed:uk-next',fig1cap='Usual routes to plant breeding.',
rt=dict(fr=("engineering degree in agronomy or master's in plant biology",'5 years','secondary-school diploma','plsc:fr-inrae'),
nl=("Master's in plant sciences",'5 to 6 years in all','secondary school','plsc:nl-wur'),
es=("Master's in plant breeding",'5 years in all','secondary school and entrance exam','plsc:es-upv'),
pt=("degree in agronomy or biology, Master's",'5 years in all','secondary school','scipay:pt-ts'),
br=("Master's in genetics and plant breeding",'7 years in all','degree in agronomy or biology','plsc:br-dem'),
**{'in':("Master's in genetics and plant breeding",'6 years in all','science subjects; entrance test','farmst:in-icar')},
id=("Master's in agronomy",'6 years in all','secondary school','scipay:id-pns3b'),
sa=("Master's in plant production",'6 years in all','secondary school','scipay:sa-g9'),
us=("Doctorate in plant genetics",'8 to 10 years in all','secondary school','pbreed:us-deg'),
uk=("degree, often Master's or doctorate",'3 to 8 years','A levels or equivalent','pbreed:uk-study')),
sel=[("Few posts, and few people who fit them. Whoever has the right subject and one season of practice stands a good chance.",'pbreed:uk-few'),
('Brazil.',"The national research company is the great exception: 438 people applied for its 16 posts in plant breeding in 2024, 27 for each.",'plsc:br-dem'),
('Valencia.',"The master's course has room for 25 and chooses by the average mark of the first degree.",'plsc:es-upv'),
('Murcia.',"One contract, for somebody who can run a seed bank, read DNA tests, plan a trial and work out its results.",'pbreed:es-imida'),
('New Delhi.',"The institute has 17 places a year in its master's course in genetics and plant breeding. The entrance examination is national.",'plsc:in-msc'),
('Oklahoma.',"The federal station for peanuts and small cereals wants a degree with genetics in it. Research of one's own does the rest.",'pbreed:us-ars, pbreed:us-deg'),
('Britain.',"More than 75 firms, institutes and agents belong to the breeders' society. Most of them put vacancies on their own page, and nowhere else.",'pbreed:uk-emp, pbreed:uk-own'),
('Abroad.',"Seed firms work in many countries. Posts away from home are few, often short, and go to people who have been abroad before.",'pbreed:uk-next')],
st=dict(fr=('Schools of agronomy','--','plsc:fr-inrae'),
nl=('Wageningen, plant sciences','two years','plsc:nl-wur'),
es=('Valencia, plant breeding','25 places','plsc:es-upv'),
pt=('Schools of agronomy','--','scipay:pt-ts'),
br=('National farm research, breeding','27 applicants a post','plsc:br-dem'),
**{'in':('Farm research institute, New Delhi','17 places','plsc:in-msc')},
id=('Farm faculties','--','scipay:id-pns3b'),
sa=('Farm faculties','--','scipay:sa-g9'),
us=('Federal station, Stillwater','degree with genetics','pbreed:us-deg'),
uk=('Member firms of the breeders\' society','--','pbreed:uk-emp')),
meas="Pay before tax of employees, without bonuses. Seed firms publish little, so research bodies stand in for them in most countries. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('United States.',"\\usd{89508} to \\usd{138370} a year for a geneticist at a federal station in Oklahoma, with two higher grades still to come.",'pbreed:us-ars'),
('The Netherlands.',"A seed firm offered \\eur{4457} to \\eur{5571} a month in 2026 to a scientist with two to five years of practice in cell culture.",'pbreed:nl-ptc'),
('France.',"The research institute for farming hired a plant geneticist with a doctorate from \\eur{2708} a month; new colleagues got \\eur{4030} on average.",'plsc:fr-inrae'),
('Brazil.',"\\brl{12814.61} a month, plus 18 per cent for a master's degree or 36 for a doctorate, plus 5 for each five years of service.",'soils:br-pay'),
('United Kingdom.',"About \\gbp{30000} after five years and \\gbp{45000} or more with long experience. Firms pay better than public bodies, and some add a car or shares.",'pbreed:uk-pay'),
('India.',"The farm research institute in New Delhi paid \\inr{37000} a month to a fellow who works on mustard seed, and \\inr{67000} to an associate in maize breeding with a doctorate. House rent comes on top.",'plsc:in-srf, plsc:in-ra'),
('Two worlds.',"Public research has scales anybody can read, a steady post and a pension. Private pay is higher, and is not published.",'pbreed:uk-pay, pbreed:uk-pub'),
('Weak spots.',"For Spain, Portugal, Indonesia and Saudi Arabia the table takes the general scale of a scientist or graduate in the public service.",'scipay:es-csic, scipay:pt-ts, scipay:id-pns3b, scipay:sa-g9')],
cond=[('The calendar of the plant.',"Crosses when it flowers, scores when it ripens, laboratory in winter. Some months are quiet, others are not.",'pbreed:uk-hrs, pbreed:uk-lab'),
('Seven days.',"A glasshouse has to be looked after on Sundays too. The plants do not know about weekends.",'pbreed:uk-hrs'),
('Weather.',"Scoring happens on the day the plants are ready, in rain if need be.",'pbreed:uk-hrs'),
('Travel.',"Other breeders, growers, shows. Now and then a night away.",'pbreed:uk-hrs'),
('Laboratory.',"Some breeders hardly see a field. Many routine steps there are done by machines.",'pbreed:uk-lab, pbreed:uk-auto'),
('Fixed terms.',"In public research the first posts are often for a project. The Indian associate is hired for a year or until the project ends.",'plsc:in-ra'),
('Time.',"The careers service asks for stamina and patience, and means it: the process is slow, and the reward comes at the end.",'pbreed:uk-pat'),
('Almost never alone.',"Self-employment is rare. A programme needs land, glass, a laboratory and years of money.",'pbreed:uk-hrs, pbreed:uk-job'),
('Home days.',"The federal post in Oklahoma allows some telework. Occasional journeys are part of it.",'pbreed:us-ars')],
fig2=moves(['Technician or\\\\ junior breeder','Breeder','Senior\\\\ breeder','Head of\\\\ breeding'],['Seed\\\\ production','University\\\\ research','Trials and\\\\ registration','Synthetic\\\\ biology']),
fig2led='pbreed:uk-study, pbreed:uk-next, pbreed:uk-new',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Own crop.',"After some years a breeder is responsible for one crop, from the goal to the bag of seed.",'pbreed:uk-job'),
('Doctorate.',"Senior research posts usually ask for one. Some firms and institutes give time for it.",'pbreed:uk-next'),
('Leading.',"Staff, budget, contracts with other firms, and the decision which line is dropped.",'pbreed:uk-job'),
('Federal grades.',"In American public research a scientist can rise from grade 12 to 15 in the same post.",'pbreed:us-ars'),
('New fields.',"Plants that make medicines, fuels or plastics are designed by biologists who often began with crops.",'pbreed:uk-new'),
('Writing and advice.',"A few experienced breeders advise or write on the side.",'pbreed:uk-own')],
rel=[r"\textbf{Plant scientist} (\cref{ch:plant-scientist}): how plants work, without a variety as the goal.",r"\textbf{Geneticist} (\cref{ch:geneticist}): the genes of all living things.",
r"\textbf{Agronomist} (\cref{ch:agronomist}): finds the best use for the new variety.",r"\textbf{Horticulturist} (\cref{ch:horticulturist}): grows it for sale.",
r"\textbf{Animal scientist} (\cref{ch:animal-scientist}): selection in herds and flocks."],
prompt="""A plant breeder of about fifty, of Middle Eastern appearance, with grey hair and glasses, wearing a plain light work coat, stands between tall pepper plants in a bright glasshouse and touches a small white flower with a fine brush, small paper bags hang on some stems, soft diffuse light.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('uk-own','United Kingdom: most member firms of the breeders\' society advertise vacancies on their own websites; specialist writing or advice on the side is possible','rule','text','UK-PROSPECTS-PB')
r('uk-pub','United Kingdom: public bodies: stable, structured pay, more job security, pension, research; lower base pay','rule','text','UK-PROSPECTS-PB')
r('uk-auto','United Kingdom: most breeding laboratories are highly automated','rule','text','UK-PROSPECTS-PB')
r('uk-pat','United Kingdom: patience and stamina for long projects; the process takes much time, success is rewarding','rule','text','UK-PROSPECTS-PB')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
