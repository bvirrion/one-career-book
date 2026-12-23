from h import *
from fin import fin
S='dairy-farmer'; p='dairf'
c=C(S,p,'dairy farmer',64,intro="Pay counts from the first job in a dairy. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6121; SOC 2020 5111, 9111; ROME A1410; CBO 6231-10, 6121.\nNot read: plumpton.ac.uk and jobs.service.gov.uk (403), jobs.harper-adams.ac.uk (certificate error), jobs.ac.uk (closed adverts lead to a list).")
s=c.src; r=c.row
s('FR-LAV-BOV','L\'Aventure du vivant (French Ministry of Agriculture), job page, cattle keeper in a dairy','https://www.laventureduvivant.fr/metiers/agent-delevage-bovin')
s('FR-LAV-CAPR','L\'Aventure du vivant (French Ministry of Agriculture), job page, goat keeper','https://www.laventureduvivant.fr/metiers/agent-delevage-caprin')
s('FR-LAV-CL','L\'Aventure du vivant (French Ministry of Agriculture), job page, milk recorder','https://www.laventureduvivant.fr/metiers/controleur-laitier')
s('FR-LAV-INS','L\'Aventure du vivant (French Ministry of Agriculture), job page, inseminator','https://www.laventureduvivant.fr/metiers/inseminateur')
s('EU-853-DAIRY','Regulation (EC) 853/2004, annex III, section IX, chapter I, raw milk, primary production (legislation.gov.uk)','https://legislation.gov.uk/eur/2004/853/annex/III/section/IX/chapter/I')
s('UK-FAS-ROBOT','Farm Advisory Service (Scotland), the dairy labour crisis, 15 January 2026','https://www.fas.scot/?p=53445')
s('US-ERS-ROBOT','US Department of Agriculture, Economic Research Service, robotic milking gains ground, 2 June 2026','https://www.ers.usda.gov/data-products/charts-of-note/114194')
s('US-MIZZOU-DW','University of Missouri, Foremost Dairy Farm, dairy worker, vacancy of 2026 (DiversityJobs)','https://diversityjobs.com/career/15452200/Dairy-Worker-Missouri-Columbia')
s('SA-IRSHAD-MK','Human Resources Development Fund, careers guide, milker (612104)','https://irshad.hrdf.org.sa/en/careers/search-job/4119')
s('NL-FH-ADV1','Functions of the livestock agreement, all-round stockperson I (CNV)','https://www.cnv.nl/documents/6187/kxbs4z5vallround_dierverzorger_I.pdf')
s('US-ONET-4529','O*NET OnLine, farmworkers, farm, ranch and aquacultural animals (45-2093)','https://www.onetonline.org/link/summary/45-2093.00')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-cow','France, cattle keeper in a dairy: gathers the cows morning and evening, prepares and does the milking, checks the tank; hands out rations worked out beforehand; judges the grass; looks for illness and heat, watches cows in calf, helps at calving; cleans the parlour, fences, tractors, forage harvest','list','text','FR-LAV-BOV')
r('fr-day','France, the same: the day turns around the milking; whoever does both milkings has free hours in between, whoever does one works shifted hours; mostly inside the cowsheds; one farm or several','rule','text','FR-LAV-BOV')
r('fr-goat','France, goat keeper: starts the milking system, moves the goats without stress, cleans the udders, milks, watches every animal, cleans the parlour; dries the goats off before the kids are born; mornings and late afternoons; part-time or full-time depending on the number of goats','list','text','FR-LAV-CAPR')
r('fr-rec','France, milk recorder: weighs the milk of every animal, has samples analysed for food value and antibiotics, enters the figures, sets goals with the farmer and advises on rations and milk quality; always on the road, busiest at the end of the year','list','text','FR-LAV-CL')
r('fr-ins','France, inseminator: employee of a breeding firm, needs a certificate (CAFTI), checks the identity of the cow, inseminates, finds the calf by ultrasound after 35 days, advises on mating; service also at weekends','35','days','FR-LAV-INS')
r('eu-milk','European Union rules, also kept in the United Kingdom: at milking the udder is clean and the milk of each animal is checked by eye; milk of sick or treated animals stays out; afterwards it is cooled at once to at most 8 °C if collected daily, 6 °C if not','8; 6','°C','EU-853-DAIRY')
r('eu-count','The same rules, raw cows\' milk: at most 100,000 bacteria and 400,000 body cells in a millilitre, as a rolling mean of two and three months','100000; 400000','per ml','EU-853-DAIRY')
r('uk-herd','United Kingdom: 7,130 dairy farmers in April 2024, 5.8 % fewer than half a year before; mean commercial herd 165 cows in June 2024; cows are milked every day, often two or three times; labour costs a cow and year 393 in the best tenth of farms, 833 in the worst','7130; 5.8; 165; 393; 833','farmers; %; cows; GBP','UK-FAS-ROBOT')
r('uk-rob','Farms with milking robots: United Kingdom 10 %, Netherlands 40 %, some Scandinavian countries 50 %; 35 % of new milking equipment is automatic; the robot needs a large investment, maintenance and technical help; a better balance of life and work and more data make the job more attractive to younger people','10; 40; 50; 35','%','UK-FAS-ROBOT')
r('us-rob','United States: robots milked 6 % of the milk in 2021, 4 % in 2016; used by 13 % of the farms with 150 to 499 head; the cow walks into a box, is milked without manual labour and goes back to the herd','6; 4; 13','%','US-ERS-ROBOT')
r('us-miz','United States, University of Missouri, dairy worker 2026: 15.00 to 21.51 an hour, grade GGS-B; shift from 4 a.m. to 1 p.m., Monday to Friday, some weekends; milks in an automated parlour, cleans, drives cows, feeds, hauls manure, notes heat, keeps records; secondary school or farm experience','15.00-21.51','USD an hour','US-MIZZOU-DW')
r('us-cond','United States, farm animal workers: small cuts, bites or stings every day 48 %','48','%','US-ONET-4529')
r('nl-adv','Netherlands, all-round stockperson: judges heat and inseminates, prepares animals and milks with ordinary or automatic systems, gives medicine or calls the vet, sets and mends milking, feeding and climate systems','list','text','NL-FH-ADV1')
r('sa-mk','Saudi Arabia, careers guide of the state fund, milker: milks by hand or machine, takes samples, looks after quality and equipment; intermediate school','list','text','SA-IRSHAD-MK')
r('id-smg','Calculation from indpay:id-jt-dist (Semarang district, 2,940,088) and indpay:id-sen: 3,032,701; 3,128,254; 3,433,141','2940088-3433141','IDR a month','IP-ID-JT')
r('us-calc','Calculation from dairf:us-miz, 2,080 hours a year: 31,200; middle of the range 18.255 an hour 37,970; top 44,741','31200; 37970; 44741','USD a year','US-MIZZOU-DW')
four(c,'fr',(12.57,12.84,13.37,13.99),'hour',1820,2026,'AAEE',('farmp:fr-pay farmp:fr-guide',)*2+('farmp:fr-pay farmp:fr-steps',)*2,'Farm agreement of July 2026, 35 hours a week; its guide places a dairy worker on step 3 or, with more skill, on step 4.',('','','step 5 assumed','step 6 assumed'),desc=('','','farm agreement (farmp:fr-pay), step 5, assumed for a worker who runs the milking alone','farm agreement, step 6, assumed for an experienced herdsperson'),src='FR-IDCC7024-11',unit='EUR an hour')
four(c,'nl',(2756.40,(2913.80,2992.60),3150.50,3207.70),'month',12,2026,'AAAE',('farmp:nl-pd farmp:nl-pdf',)*4,'Agreement for livestock farms, stockperson II, one step a year up to the sixth year; holiday allowance left out.',('','','','last step of the all-round grade assumed'),desc=('','','','livestock agreement (farmp:nl-pd), last step of group F, all-round stockperson, assumed'),src='NL-CAO-PD',unit='EUR a month')
four(c,'es',(17756.21,17756.21,18150.79,18742.67),'year','',2026,'AAAA',('farmp:es-pal','farmp:es-pal','farmp:es-palc','farmp:es-palc'),'Farm agreement of the province of Palencia, specialist of an automated milking parlour, with the supplement for years of service.')
four(c,'pt',(972,972,972,972),'month',14,2026,'AAAA','farmp:pt-lac','Agreement of the dairy cooperatives, keeper of a cowshed; 14 payments, no growth with the years; allowances left out.')
four(c,'br',(1884.75,1884.75,(1884.75,2972),2972),'month',13,2026,'SSEE',('farmp:br-rs','farmp:br-rs','farmp:br-rs farmp:br-cna','farmp:br-cna'),'Regional minimum of Rio Grande do Sul for farming and livestock.',('','','between the minimum and the mean of the sector','mean of the employees of the sector'),desc=('','','between the regional minimum (farmp:br-rs) and the mean income of agribusiness employees (farmp:br-cna)','mean income of agribusiness employees (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12896,15262),(13988,16562),(13988,16562),(15262,18330)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('legal minimum of the semi-skilled class (farmp:in-month), assumed','legal minimum of the skilled class, assumed','the same','legal minimum of the highly skilled class, assumed'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(2940088,3032701,3128254,3433141),'month',12,2026,'SEEE',('indpay:id-jt-dist','dairf:id-smg','dairf:id-smg','dairf:id-smg'),'Legal minimum of the district of Semarang in Central Java, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district of Semarang times the seniority growth of the civil-service scale (dairf:id-smg)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'SSSS','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners, which names milkers in its ordinary group; for Saudi nationals only.')
four(c,'us',(15.00,(15.00,18.255),18.255,21.51),'hour',2080,2026,'SEEE',('dairf:us-miz','dairf:us-miz dairf:us-calc','dairf:us-miz dairf:us-calc','dairf:us-miz dairf:us-calc'),'Pay range of the dairy workers of the University of Missouri.',('','lower half of the range assumed','middle of the range assumed','top of the range assumed'),desc=('','lower half of the range of the University of Missouri (dairf:us-miz), assumed','middle of the range (dairf:us-calc), assumed','top of the range (dairf:us-miz), assumed'),src='US-MIZZOU-DW',unit='USD an hour')
four(c,'uk',(25775.88,29964,(29964,36016.70),36016.70),'year','',2025,'SEEE',('minw:uk-nlw frmw:uk-wcalc','farmp:uk-ashe','farmp:uk-ashe','farmp:uk-ashe'),'Legal minimum of 2026 for 39 hours a week at the start, then the national earnings of farm workers.',('','median of farm workers','from the median to the 75th percentile of farm workers','75th percentile of farm workers'),desc=('','median of farm workers (farmp:uk-ashe)','from the median to the 75th percentile of farm workers (farmp:uk-ashe)','75th percentile of farm workers (farmp:uk-ashe)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Dairy farmer',no=64,prefix=p,codes='O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6121; SOC 2020 5111, 9111; ROME A1410; CBO 6231-10, 6121',art='a dairy farmer',plural='dairy farmers',
img='dairy-farmer-parlour',cap='The evening milking. From the pit the milker sees mostly udders, and knows each cow by hers.',
glance=[('The job','Milks cows, goats or sheep, keeps the herd healthy and in calf, and sells clean cold milk.','dairf:fr-cow, dairf:eu-milk'),
('Route in','Farm school, an apprenticeship, or learning in the parlour.','farmst:es-tpa, farmst:uk-gfw, dairf:us-miz'),
('Licence','None for milking. The milk itself must pass strict limits.','dairf:eu-count'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Two milkings a day, often at five in the morning and five in the afternoon, every day of the year.','dairf:fr-day, dairf:us-miz, dairf:uk-herd'),
('Status','Self-employed on family farms; employed on large ones, or by several farms in turn.','dairf:fr-day')],
job=[("A cow in milk cannot wait until Monday. She is milked every day, twice, on some farms three times, at Christmas as in June.",'dairf:uk-herd, dairf:fr-day'),
('Milking.',"The cows are fetched and come into the parlour in groups. The milker stands lower than they do, wipes the teats, looks at the first jets of milk and puts on the four cups. After a few minutes the cluster drops off, and the next cow is waiting.",'dairf:fr-cow, dairf:eu-milk, dairf:fr-goat'),
('The tank.',"Milk has to be cooled at once, to 8 degrees if a lorry comes every day and to 6 if it does not. The milk of a cow under treatment goes elsewhere.",'dairf:eu-milk'),
('Clean.',"In the European Union a millilitre of raw milk may contain 100,000 bacteria and 400,000 body cells at the most. Too many cells mean sick udders. The parlour is washed after every milking.",'dairf:eu-count, dairf:fr-cow'),
('Feeding.',"Rations are worked out beforehand: grass or maize silage, hay, concentrates. In summer the farmer walks the pasture and judges how many days it will last.",'dairf:fr-cow'),
('Calves.',"Without a calf there is no milk. The farmer watches for heat, inseminates or calls the inseminator, waits, and is there when the calf comes. An ultrasound shows after 35 days whether it has worked.",'dairf:fr-cow, dairf:fr-ins, dairf:nl-adv'),
('Health.',"Lame feet, a hot udder, a cow that leaves her feed. The all-round worker decides whether to treat the animal or to call the vet. Medicine is given, written down, and the milk held back.",'dairf:fr-cow, dairf:eu-milk, dairf:nl-adv'),
('Robots.',"In some sheds the cow walks into a box when she likes and is milked by a machine. The farmer then reads lists instead of standing in the pit, looks for the cows that have not come, and calls the technician when the machine stops.",'dairf:us-rob, dairf:uk-rob, dairf:nl-adv'),
('Muck and machines.',"Scraping, spreading, mowing, silage. A dairy farm is also a tractor farm.",'dairf:fr-cow, dairf:us-miz'),
('Goats and sheep.',"The same work with smaller animals and a pause. Goats are moved without haste, so that they stay calm. They are dried off before the kids are born. Depending on the number of goats the job is part-time or full-time.",'dairf:fr-goat')],
people='34/70/50, 30/64/44, 24/58/40, 40/80/62, 30/64/46',reason=(96,13,102,12),why='routine twice a day, reading animals and figures, small repairs',
day=[('4.50.',"Dark. The cows are lying in their boxes. A quiet call, a hand on a hip bone, and they get up one after another.",'dairf:fr-cow, dairf:us-miz'),
('5.10.',"Twelve on the left, twelve on the right. Wipe, strip, attach. Number 87 kicks. She always does.",'dairf:fr-cow, dairf:us-cond'),
('6.40.',"Flakes in the milk of 31. She gets a red band around the leg, her milk goes into the bucket, the note into the tablet.",'dairf:eu-milk, dairf:nl-adv'),
('7.30.',"Hoses, brushes, hot water. The tank shows 3,900 litres and 3.8 degrees.",'dairf:eu-milk, dairf:fr-cow'),
('8.15.',"Breakfast, and the first sitting down of the day.",'dairf:fr-day'),
('9.30.',"The milk recorder has sent the figures. Cells are down, protein up. One cow is well below her last month.",'dairf:fr-rec'),
('11.00.',"The inseminator, two cows. Ten minutes, a coffee, the next farm.",'dairf:fr-ins'),
('13.00.',"Two free hours, in theory. The scraper in the shed has jammed.",'dairf:fr-day, dairf:nl-adv'),
('16.45.',"Again: twelve on the left, twelve on the right.",'dairf:fr-day'),
('19.20.',"A heifer walks in circles at the back of the straw pen. Her first calf, probably tonight.",'dairf:fr-cow')],
routes=[("Milking can be learnt in some weeks. Keeping 165 cows in milk, in calf and on their feet takes years.",'dairf:uk-herd, dairf:us-miz'),
('In the parlour.',"The University of Missouri asks its dairy workers for a secondary school certificate or the same amount of farm experience. The work includes evening milking in an automated parlour, feeding, cleaning, driving cows, noting which of them are in heat, and some days in the fields.",'dairf:us-miz'),
('Farm school.',"Spain's certificate in farm production counts milk producers among its jobs. France's apprentices sign for two years for the \\loc{CAPA}, three for the \\loc{bac pro}, and work on a farm between the weeks at school.",'farmst:es-tpa, farmst:fr-len'),
('Apprenticeship.',"In England the livestock option for general farm workers lasts 18 months. A dairy farm is one of the places where it can be done.",'farmst:uk-gfw'),
('Technician.',"After secondary school two more years lead to jobs beside the herds: milk recorder, adviser, seller of milking systems. An inseminator in France needs a certificate of the trade as well.",'dairf:fr-rec, dairf:fr-ins'),
('Taking over.',"Land, sheds, a parlour and a herd have to be paid for, and a robot is a large investment by itself. The French grant for farmers under 41 lies between \\eur{25500} and \\eur{72000} in Burgundy and Franche-Comté, and asks for a farm diploma and a plan.",'farmst:fr-dja, dairf:uk-rob')],
fig1=routes(['Lower\\\\ secondary school','Farm school or\\\\ apprenticeship','Relief milker','Work in\\\\ one herd','Dairy farmer','Head of\\\\ the herd','Milk recorder,\\\\ inseminator']),
fig1led='farmst:es-tpa, farmst:uk-gfw, dairf:fr-rec, dairf:fr-ins',fig1cap='Usual routes into the parlour, and out of it.',
rt=dict(fr=(r"\loc{CAPA} or \loc{bac pro} in livestock",'2 to 3 years','lower secondary school','farmst:fr-len'),
nl=(r"\loc{mbo} in livestock; practice",'2 to 4 years','school certificate, or none for assistants','farmp:nl-pdf, stappr:nl-roa-bbl3-level'),
es=(r"\loc{Técnico en Producción Agropecuaria}",'2,000 hours','lower secondary certificate or test','farmst:es-tpa'),
pt=("practice; course for operators",'months','compulsory school','farmp:pt-lac'),
br=(r"practice; \loc{Técnico em Agropecuária}",'0 or 1,400 hours','secondary school for the course','farmst:br-senar'),
**{'in':("family herd; skill course",'practice','school or experience','farmst:in-cer')},
id=("family herd; degree in animal science",'practice, or 4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate school, then practice",'none to 3 years','able to do the work','dairf:sa-mk, farmp:sa-ord'),
us=("practice in the parlour",'weeks to months','secondary school or experience','dairf:us-miz'),
uk=("apprenticeship or agricultural college",'18 months to 2 years','some GCSEs','farmst:uk-gfw, farmst:uk-ncsfw')),
sel=[("No examination stands before the milking parlour. A farm wants to know whether somebody comes twice a day, every day.",'dairf:uk-herd'),
('United Kingdom.',"In half a year up to April 2024 the number of dairy farmers fell from about 7,500 to 7,130.",'dairf:uk-herd'),
('France.',"At the ESA in Angers, in the west, 497 young people applied for 45 places in the \\loc{BTSA} in farm management. 308 could have had an offer.",'scist:fr-acse-angers'),
('Brazil.',"The Senar courses for farm technicians had 4,338 places in October 2026.",'farmst:br-senarv'),
('Indonesia.',"300 places in animal science at Gadjah Mada; 30 per cent of the students are chosen by their school record, 30 by the national test, 40 by the university's own.",'scist:id-ugm'),
('India.',"Dairy technology is not farming, but the common test for farm degrees also opens the way to animal husbandry courses: 6,002 places in 2025--26.",'farmst:in-icar'),
('Women.',"Women run 31.5 per cent of the farms in the European Union. In England they are 18.5 per cent of the principal farmers, a quarter among those under 35.",'farmst:eu-train, farmst:uk-wf')],
st=dict(fr=(r"ESA Angers, \loc{BTSA} farm management",'45 places; 308 of 497 could be offered one (2026)','scist:fr-acse-angers'),
nl=(r'\loc{mbo} colleges, livestock','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'\loc{Producción Agropecuaria}, middle grade','certificate, or test from 17','farmst:es-tpa'),
pt=('Escola Superior Agrária de Coimbra','36 places, organic farming','farmst:pt-esac'),
br=(r'Senar, \loc{técnico} courses','4,338 places in 20 states (2026)','farmst:br-senarv'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, animal science','300 places','scist:id-ugm'),
sa=('No school needed','experience moves the worker up a class','farmp:sa-ord'),
us=('Cal Poly, agriculture and environment','2,922 of 7,038 selected (2025)','scist:us-calpoly-agr'),
uk=('Apprenticeship, general farm worker','18 months; a farm must take the apprentice on','farmst:uk-gfw')),
meas="Pay before tax of people employed in dairies; the income of owners stands in the text. A dwelling that comes with the job is not counted. The Portuguese agreement sets one wage for all years. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Owners.',"Dairying has been the better side of farming in recent years. English dairy farms had an average income of \\gbp{204700} in 2025/26, before any wage for the farmer and the family.",'farmp:uk-fbi'),
('France.',"\\eur{41100} for each full-time farmer in 2024, the best result among farms with cattle or sheep.",'farmp:fr-rica'),
('The Netherlands.',"The price of milk can turn within months. For 2026 researchers expected \\eur{35000} for each family worker on ordinary dairy farms and \\eur{99000} on organic ones.",'farmp:nl-inc'),
('Employees.',"The Dutch agreement starts at \\eur{2756} a month for a stockperson of the second grade and adds a step every year.",'farmp:nl-pd, farmp:nl-pdf'),
('France, by points.',"The official guide shows how one advertisement for a dairy worker can be graded: 19 points if the tasks are simple, 34 if the worker decides alone. That is step 3 or step 4, a difference of 27 cents an hour.",'farmp:fr-guide, farmp:fr-pay'),
('Spain.',"In Palencia somebody who runs an automated milking parlour stands one group above the shepherd and the labourer: \\eur{17756} a year against the legal minimum of \\eur{17094}.",'farmp:es-pal, minw:es-smi'),
('United States.',"The dairy of the University of Missouri paid \\usd{15.00} to \\usd{21.51} an hour in 2026.",'dairf:us-miz')],
cond=[('The clock.',"In Missouri the shift runs from four in the morning to one in the afternoon. In France whoever does both milkings has a gap of some hours in the middle of the day.",'dairf:us-miz, dairf:fr-day'),
('No day off by itself.',"75 per cent of French farmers had worked on a Sunday within four weeks. A free weekend has to be organised: with a partner, a neighbour, an employee, or a worker from the replacement service.",'farmst:fr-hrs, frmw:fr-rem'),
('Shoulders and knees.',"Reaching up to the udder hundreds of times a day is hard on the body. Muscles, joints and backs make up two thirds of the ill health in British farming.",'farmp:uk-hse, dairf:fr-cow'),
('Hooves.',"Half of the people who work with farm animals in the United States have small cuts, bites or stings every day.",'dairf:us-cond'),
('Skin and lungs.',"Ringworm passes from cattle to people. Mouldy hay can bring farmer's lung.",'farmst:uk-zoo, farmp:uk-hse'),
('With a robot.',"The fixed hours go, and lifting with them. In exchange come a large investment, constant maintenance and dependence on technical help. The advisers in Scotland see younger people drawn to farms with robots, because the days are freer and there is more data to work with.",'dairf:uk-rob')],
fig2=moves(['Relief\\\\ milker','Dairy\\\\ worker','Head of\\\\ the herd','Farmer in\\\\ partnership'],['Milk\\\\ recorder','Inseminator','Milking-machine\\\\ technician','Contractor for\\\\ several farms']),
fig2led='dairf:fr-rec, dairf:fr-ins, farmst:uk-ncsfw3',fig2cap='Common moves. Dashed: jobs that visit many herds.',
lead=[('Head of the herd.',"On farms with several hundred cows one person is in charge of breeding, calves, feet and figures, and of the milkers' rota.",'lvst:fr-resp'),
('On the road.',"Milk recorders weigh and sample the milk of each cow and talk the results through with the farmer. Inseminators visit farm after farm, weekends included.",'dairf:fr-rec, dairf:fr-ins'),
('Bigger herds.',"The average British commercial dairy herd has reached 165 cows, nine more than two years earlier. At the same time the number of farmers falls.",'dairf:uk-herd'),
('More machines.',"One British dairy farm in ten uses robots, and four Dutch ones in ten. In the United States they milked 6 per cent of the milk in 2021.",'dairf:uk-rob, dairf:us-rob'),
('Labour costs.',"In the best tenth of British farms labour costs \\gbp{393} a cow and year, in the worst \\gbp{833}.",'dairf:uk-herd')],
rel=[r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): raises animals for meat, without the fixed hours of milking.",r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): grows maize and grass for others too.",
r"\textbf{Animal scientist} (this book): works on feed, breeding and welfare.",r"\textbf{Agricultural adviser} (this book): talks through the figures of the herd.",
r"\textbf{Veterinarian} (Book 5): treats what the farmer has noticed."],
prompt="""Evening in a clean modern herringbone milking parlour: a dairy farmer of about thirty-five, of northern European appearance, in a rubber apron and blue gloves, stands in the pit and attaches a milking
cluster to a black and white cow; more cows stand in a slanted row on both sides, steam and warm light, wet concrete floor. Landscape format, realistic photograph style, ordinary natural face, not any real person.
No readable text, no logo or brand, ear tags blank.""")
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
