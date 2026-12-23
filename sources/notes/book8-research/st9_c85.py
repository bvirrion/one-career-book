from h import *
from fin import fin
from uu import U
S='organic-farmer'; p='orgfm'
c=C(S,p,'organic farmer',85,intro="Pay counts from the first paid year on an organic farm. Most organic farmers work for themselves: their income is in the text, the table shows employees. No pay scale of the ten countries names organic farms; the scales of ordinary farm work apply. Shared rows: `farmp`, `farmst`, `mktg` (market gardener).\nCodes (not printed): O*NET-SOC 11-9013.00, 45-2092.00; ISCO-08 6130; SOC 2020 5111, 9111; ROME A1405, A1416; CBO 6120.\nNot read: agencebio.org (403), jobsearchplace.co.uk (closed by robots.txt), publicatie.aeresmbo.nl (no connection), jobs.soilassociation.org and wur.nl (advertisements withdrawn), findajob.dwp.gov.uk (no answer), legislation.gov.uk PDF (empty answer).")
s=c.src; r=c.row
s('EU-ORG-BEC','European Commission, becoming an organic farmer',U['og-ec'])
s('EU-ORG-SUM','EUR-Lex, summary of the rules on organic products from 2022',U['og-eur'])
s('EU-ORG-REG','Regulation (EU) 2018/848 on organic production, consolidated text of 25 March 2025, Annex II',U['og-reg'])
s('US-AMS-ORG','USDA, Agricultural Marketing Service, how to become certified organic',U['og-usda'])
s('BR-MAPA-OCS','Gov.br, registering a social control organisation and its organic farmers',U['og-br'])
s('IN-PIB-PKVY','Press Information Bureau of India, PKVY, nurturing organic farming, October 2025',U['og-in'])
s('FR-BDT-BIO','Banque des Territoires, organic farms in France, first fall in number, September 2025',U['og-bdt'])
s('NL-CBS-CONV','Statistics Netherlands, organic farm conversion, 2022',U['og-cbs'])
s('NL-HERENB2','Herenboeren Duinstreek, vacancy, farmer and farm manager, June 2026',U['fm-hb'])
r('eu-conv','European Union, conversion: organic methods are used but the product cannot be sold as organic; three years for orchards, soft fruit and vines, two for land with annual crops and grazing of ruminants, 12 months for the runs of pigs and poultry; yields are often lower and the higher price is not yet paid; public support exists','3; 2; 12','years; months','EU-ORG-BEC')
r('eu-cert','European Union: whoever sells food as organic is registered with a control body and holds its certificate; one inspection a year and other checks','1','inspection a year','EU-ORG-BEC')
r('eu-rules','European Union, organic farming: soil life and fertility; varieties and breeds that resist disease; pests and diseases prevented; livestock tied to the land; no genetically modified organisms; few inputs from outside; high animal welfare; measures against contamination with products that are not allowed','list','text','EU-ORG-SUM')
r('eu-both','European Union: a farm may have organic and ordinary production side by side if the two are clearly separated; group certification for small farmers; crops harvested after 12 months of conversion may be sold as in-conversion products; serious or repeated breaches can cost the certificate','12','months','EU-ORG-SUM')
r('eu-seed','European Union: plants grown during the conversion come from organic seed','rule','text','EU-ORG-BEC')
r('us-cert','United States: application and fees to an accredited certifier, review, inspection on the farm, certificate; review and inspection every year; land without prohibited substances for the past three years; fees from a few hundred to several thousand dollars, up to 75 % can be paid back','3; 75','years; %','US-AMS-ORG')
r('br-ocs','Brazil: family farmers may register as a group for social control (OCS) instead of having an auditor; members vouch for each other and let consumers visit; a public register of organic producers; direct sale and public purchases such as school meals, at up to 30 % more than for other products','30','%','BR-MAPA-OCS')
r('in-pkvy','India, national scheme for organic farming (PKVY): groups farming 20 hectares; 31,500 a hectare over three years, of which 15,000 for inputs, 4,500 for marketing, 3,000 for certification and residue tests, 9,000 for training; at most two hectares a farmer; 2.53 million farmers by February 2025','20; 31500; 2; 2530000','hectares; INR; farmers','IN-PIB-PKVY')
r('fr-flow','France, January to August 2025: 2,696 farmers entered organic farming, 2,861 left it, for the first time more than entered; some went back, others retired','2696; 2861','farmers','FR-BDT-BIO')
r('fr-mood','France, 2025, survey among organic farmers: 93 % proud to be organic, 57 % not satisfied with their income','93; 57','%','FR-BDT-BIO')
r('fr-sale','France 2024: households bought organic products for 12.2 billion euros; direct sale 13.5 % and specialised shops 29 % of the sales; canteens 3.3 % organic by value, with a legal goal of 20 %','12.2; 13.5; 29; 3.3; 20','billion EUR; %','FR-BDT-BIO')
r('nl-skal','Netherlands: conversion takes from six weeks to three years, depending on the kind of farm; Skal Biocontrole watches over it and gives the certificate','6; 3','weeks; years','NL-CBS-CONV')
r('nl-hb','Netherlands, June 2026: farmer and manager employed on a farm run by organic methods without the certificate, group H of the agreement for open cultivation at the step of the years of experience; no artificial fertiliser, no chemical pesticides','H','group','NL-HERENB2')
r('id-boy','Calculation from indpay:id-jt-dist (district minimum of Boyolali, 2,537,949) and indpay:id-sen','2537949; 2617894; 2700378; 2963563','IDR a month','ID-JATENG-UMK26')
four(c,'fr',(12.51,12.84,13.99,15.79),'hour',1820,2026,'SEEE',('minw:fr-smic farmp:fr-pay',)+('farmp:fr-pay farmp:fr-steps',)*3,'Farm agreement of July 2026, 35 hours a week; the same for organic farms.',('','step 4 assumed','step 6 assumed','step 8, head of a farm, assumed'),desc=('','step 4 of the farm agreement (farmp:fr-pay), assumed','step 6, assumed','step 8, assumed for a head of cultivation'),src='FR-IDCC7024-11',unit='EUR an hour')
four(c,'nl',(3096.07,(3362.20,3496.10),3762.23,4428.39),'month',12,2026,'AAAA','farmp:nl-ot farmp:nl-otf orgfm:nl-hb','Agreement for open cultivation, group H, in which an organic farm near Alkmaar placed its employed farmer in 2026.')
four(c,'es',(17094,17399.20,18269.16,19388.60),'year','',2026,'AAAE',('farmp:es-av minw:es-smi','farmp:es-av','farmp:es-avc','farmp:es-avc'),'Farm agreement of the province of Ávila: worker, then qualified worker with supplements.',('','','','foreman assumed'),desc=('','','','foreman of the agreement of Ávila with two supplements (farmp:es-avc), assumed'),src='ES-AVILA-CAMPO',unit='EUR a year')
four(c,'pt',(920,930,940,985),'month',14,2026,'AAEE','farmp:pt-rib','Agreement of the farmers of Ribatejo: operator, qualified operator.',('','','specialised operator assumed','technician assumed'),desc=('','','specialised operator of the agreement (farmp:pt-rib), assumed','technician, assumed'),src='PT-BTE15',unit='EUR a month')
four(c,'br',(1884.75,1884.75,2443,(2443,2972)),'month',13,2026,'SSEE',('farmp:br-rs','farmp:br-rs','farmp:br-cna','farmp:br-cna'),'Regional minimum of Rio Grande do Sul for farm work; then mean incomes in agribusiness.',('','','mean of the self-employed in agribusiness assumed','mean of the self-employed to that of employees'),desc=('','','mean income of the self-employed in agribusiness (farmp:br-cna), assumed','from the self-employed to employees in agribusiness'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12636,13962),(13988,16562),(13988,16562),(15262,18330)),'month',12,2026,'SEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the national sphere, 26 days a month, by class of skill.',('','skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('','skilled class of the farm minimum (farmp:in-month), assumed','skilled class, assumed','highly skilled class, assumed'),src='MW-IN-SGC',unit='INR a month')
b=2537949; q=[round(b*x) for x in (1.0315,1.0640,1.1677)]
four(c,'id',(b,)+tuple(q),'month',12,2026,'SEEE',('indpay:id-jt-dist',)+('orgfm:id-boy',)*3,'Legal minimum of the district of Boyolali in Central Java, for all work; it holds for the first year.',('',)+('minimum of Boyolali with the seniority of the civil service',)*3,desc=('',)+('minimum of Boyolali times the seniority growth of the civil service (orgfm:id-boy)',)*3,src='ID-JATENG-UMK26',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'SSSS','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners, which names farm workers; Saudi nationals only.')
four(c,'us',((32900,34320),35660,(38840,38990),46670),'year','',2025,'EEEE',('farmp:us-crop','farmp:us-crop','farmp:us-crop farmp:us-w1','farmp:us-w1'),'National pay survey of May 2025: crop workers, then supervisors of farm workers.',('lowest tenth to lower quarter of crop workers','median of crop workers','upper quarter of crop workers to lowest tenth of supervisors','lower quarter of supervisors'),desc=('10th to 25th percentile of crop workers (farmp:us-crop), assumed','median of crop workers','75th percentile of crop workers to 10th of supervisors (farmp:us-w1)','25th percentile of supervisors'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(12.71,13.48,14.79,14.79),'hour',2028,2026,'SEEE',('farmp:uk-wal',)*4,'Legal farm wages of Wales by grade, 39 hours a week.',('','grade C assumed','grade D assumed','grade D assumed'),desc=('','grade C of the Welsh farm wages (farmp:uk-wal), assumed','grade D, assumed','grade D, assumed'),src='UK-WAL-AG',unit='GBP an hour')
d=dict(slug=S,title='Organic farmer',no=85,prefix=p,codes='O*NET-SOC 11-9013.00, 45-2092.00; ISCO-08 6130; SOC 2020 5111, 9111; ROME A1405, A1416; CBO 6120',art='an organic farmer',plural='organic farmers',
img='organic-farmer-rows',cap='The hoe goes where a sprayer would have gone.',
glance=[('The job','Grows crops and keeps animals without chemical sprays or artificial fertiliser.','orgfm:eu-rules, orgfm:nl-hb'),
('Route in','Farm school, some with an organic course, and practice; often from an ordinary farm.','mktg:es-eco, farmst:pt-esac, orgfm:eu-conv'),
('Licence','A certificate for the farm, checked every year, to sell as organic.','orgfm:eu-cert, orgfm:us-cert'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Long in the growing season; most French farmers work on Saturdays and Sundays too.','farmst:fr-hrs'),
('Status','Self-employed, in family farms and shared farms; some are employed.','orgfm:br-ocs, orgfm:nl-hb')],
job=[("The word on the packet is protected by law. Behind it stands a farmer who has given up most of what is in the chemical store, and has to solve the same problems another way: weeds, insects, mildew, hungry soil.",'orgfm:eu-rules, orgfm:eu-cert'),
('Soil.',"It comes first. Manure, compost and green manure keep it fertile, and mineral nitrogen is forbidden. Even of manure there may not be too much: 170 kilograms of nitrogen per hectare and year at most.",'orgfm:eu-rules, orgfm:eu-field'),
('Rotation.',"Crops change from year to year, by a plan. The European rules demand it, with peas, beans, clover or other legumes in the sequence.",'orgfm:eu-field'),
('Weeds.',"By rotation, by machine, by hand, sometimes with heat. A weed that is missed when it is small is much more work a fortnight later.",'orgfm:eu-field'),
('Pests.',"First come the enemies of the pest, then the choice of plants, the rotation and mechanical means. Only when all that is not enough may a product from the official list be used, and the need for it has to be written down.",'orgfm:eu-field'),
('Choosing varieties.',"Wheat that resists disease, hens that stay healthy outdoors. For an organic farm resistance matters beside yield.",'orgfm:eu-rules'),
('Animals.',"Their number depends on the land that takes their manure. They have organic feed, room, and access to the open air. Cages are forbidden.",'orgfm:eu-rules, orgfm:eu-animal'),
('When an animal is ill.',"It is treated, of course. But antibiotics are not given as a precaution, and hormones or growth promoters not at all. Good housing, feed and exercise have to keep most illnesses away.",'orgfm:eu-med'),
('What is allowed.',"Organic does not mean that nothing is ever sprayed. In French vineyards copper and sulphur are used against fungi, and organic vines in the Loire were treated 15 to 16 times in 2019.",'vitic:fr-cu, vitic:fr-spray'),
('Conversion.',"Two years for fields, three for fruit and vines. The farmer already works by the rules and still sells at the ordinary price.",'orgfm:eu-conv'),
('Inspection day.',"Once a year somebody comes, walks through the fields and the store, and reads the papers. Where did this seed come from, and that feed?",'orgfm:eu-cert, orgfm:us-cert'),
('Neighbours.',"Nothing that is forbidden may reach the crop, not even by the wind from the next field. The farmer has to take precautions against it.",'orgfm:eu-rules'),
('Selling.',"At the farm gate, in a box scheme, to a wholesaler, to a school kitchen. In France 13.5 per cent of organic food was sold directly in 2024.",'orgfm:fr-sale, orgfm:br-ocs'),
('Side by side.',"A European farm may keep an ordinary part as well. The two must be clearly separated.",'orgfm:eu-both')],
people='46/84/66, 40/80/60, 34/74/54, 40/78/60, 24/62/42',reason=(100,13,103,12),why='planning over several years, records and sales beside manual work; close to the market gardener and the crop farmer',
day=[('6.00.',"Dew. Not yet. Hoeing needs dry leaves.",'orgfm:eu-rules'),
('6.30.',"Hens out. Two hundred and forty, one of them always last.",'orgfm:eu-rules'),
('8.45.',"Now. The hoe behind the small tractor, two centimetres deep, two centimetres from the carrots. No looking up.",'orgfm:eu-rules'),
('11.10.',"Potatoes. Colorado beetles on the outer row. A bucket, two gloves, forty minutes.",'orgfm:eu-rules'),
('12.30.',"Soup. The seed supplier writes: the organic lot is sold out. Paperwork, then.",'orgfm:eu-seed'),
('14.00.',"The inspector. Seed labels, field map, the invoice for the straw. ``And this drum?'' Fence paint.",'orgfm:eu-cert'),
('16.30.',"Sixty boxes to pack. Chard again. A note goes in with a recipe.",'orgfm:fr-sale'),
('20.15.',"A spade in the clover. Eleven earthworms. Last year seven.",'orgfm:eu-rules')],
routes=[("People come from two sides: farmers who change their way of farming, and newcomers without a farm. The first know farming and have to learn the rules. The second have to learn both.",'orgfm:eu-conv, orgfm:fr-flow'),
('Organic courses.',"Spain has a vocational certificate in organic farm production. It trains for farms, nurseries and school gardens, and for work with certifiers.",'mktg:es-eco'),
('Portugal.',"The farm college of Coimbra offers a two-year course in organic farming, with 36 places in 2026.",'farmst:pt-esac'),
('A general farm diploma.',"An ordinary farm diploma counts as well. In France it gives access to public start-up aid.",'farmst:fr-bprea'),
('Free courses in Brazil.',"The farmers' training service teaches crops in 1,210 hours and farming in general in 1,400.",'farmst:br-senar'),
('India.',"The national scheme sets aside \\inr{9000} a hectare for training. Farmers learn in groups that farm 20 hectares together.",'orgfm:in-pkvy'),
('A season first.',"A holiday or weekend job on a farm is a common beginning in England, and it can be on an organic one.",'farmst:uk-ncsfw'),
('The certificate.',"In the United States the farm chooses an accredited certifier and pays from a few hundred to several thousand dollars. Up to 75 per cent can come back.",'orgfm:us-cert'),
('Skills.',"A practical hand, tidy records, some skill with computers and with people. Shared farms in the Netherlands ask for all four.",'orgfm:eu-cert, orgfm:nl-hb')],
fig1=routes(['Secondary\\\\ school','Farm school,\\\\ organic course','Helper on an\\\\ organic farm','Skilled\\\\ worker','Employed on an\\\\ organic farm','Own land,\\\\ conversion','Certified\\\\ farm']),
fig1led='mktg:es-eco, farmst:pt-esac, orgfm:eu-conv',fig1cap='Usual routes into organic farming.',
rt=dict(fr=("farm diploma, also for adults",'1 to 3 years','lower secondary school','farmst:fr-bprea, farmst:fr-len'),
nl=("vocational training, level 4 for the head of a farm",'3 to 4 years','lower secondary school','orgfm:nl-hb'),
es=("certificate in organic farm production",'2 years','lower secondary school','mktg:es-eco'),
pt=("higher technical course in organic farming",'2 years','secondary school, or a test from 23','farmst:pt-esac'),
br=("free technical course in crops",'1,210 hours','secondary school','farmst:br-senar'),
**{'in':("training in a farmers' group; degree for managers",'three-year scheme','none','orgfm:in-pkvy')},
id=("practice on the farm",'learned at work','none','indpay:id-jt-dist'),
sa=("practice; farm school",'learned at work','none','farmp:sa-ord'),
us=("practice; three years without prohibited substances for the land",'3 years','none','orgfm:us-cert'),
uk=("agricultural college or apprenticeship",'1 to 2 years','none','farmst:uk-ncsfw')),
sel=[("Nobody selects organic farmers. A control body checks the farm, not the person, and any farm that keeps the rules gets the certificate.",'orgfm:eu-cert, orgfm:us-cert'),
('School places.',"The course at Coimbra runs if at least 15 students come. It takes them after secondary school, or from the age of 23 after a test.",'farmst:pt-esac'),
('Two hectares.',"India's scheme is made for small farms and pays for two hectares at most.",'orgfm:in-pkvy'),
('Brazil.',"Family farmers can do without an auditor. They join a group whose members vouch for one another and open their gates to customers.",'orgfm:br-ocs'),
('Small farms together.',"In the European Union small farmers may apply as a group and share one certificate.",'orgfm:eu-both'),
('Losing it.',"Serious or repeated breaches cost the right to sell as organic, for a time or for good.",'orgfm:eu-both')],
st=dict(fr=('Public centres for adults, farm diploma','156 centres','farmst:fr-bprea'),
nl=('Farm schools','--','orgfm:nl-hb'),
es=('Schools with the organic course','--','mktg:es-eco'),
pt=('Farm college of Coimbra, organic farming','36 places','farmst:pt-esac'),
br=("Farmers' training service (Senar)",'4,338 places in 20 states, all courses','farmst:br-senarv'),
**{'in':('Farmers\' groups of the national scheme','52,289 groups by 2025','orgfm:in-clus')},
id=('Farms','--','indpay:id-jt-dist'),
sa=('Farms','--','farmp:sa-ord'),
us=('Farms and accredited certifiers','--','orgfm:us-cert'),
uk=('Agricultural colleges','--','farmst:uk-ncsfw')),
meas="Pay before tax of employees; organic farms use the same agreements as others. Self-employed farmers live on what is left of their sales and of public aid, see the text. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('A better price.',"The certificate is meant to bring a higher price. Brazilian public kitchens may pay registered family farmers up to 30 per cent more than for the ordinary product.",'orgfm:br-ocs'),
('Less in the barn.',"Yields are often lower. The higher price has to pay for that.",'orgfm:eu-conv'),
('Dutch dairy farms.',"Organic ones are expected to earn \\eur{99000} for each full-time family worker in 2026, against \\eur{35000} on dairy farms as a whole.",'farmp:nl-inc'),
('French mood.',"93 per cent of organic farmers are proud of farming this way. 57 per cent are not satisfied with what they earn.",'orgfm:fr-mood'),
('The lean years.',"During conversion the harvest shrinks and the price stays ordinary. The European Union and its member states pay support for these years.",'orgfm:eu-conv'),
('Market garden.',"A French study put the net income of a small organic vegetable farm at about \\eur{800} a month for 50 hours a week. It dates from 2017.",'mktg:fr-inc'),
('India.',"\\inr{31500} a hectare over three years: 15,000 for inputs, 9,000 for training, 4,500 for marketing and 3,000 for the certificate and residue tests.",'orgfm:in-pkvy'),
('Employed.',"Shared farms pay their farmers a wage. In the Netherlands it can be the highest group of the ordinary farm agreement, that of the head of a farm.",'orgfm:nl-hb, farmp:nl-ot'),
('Who buys.',"French households spent 12.2 billion euros on organic food in 2024. Specialised shops sold 29 per cent of it. Canteens reach 3.3 per cent, though the law asks for 20.",'orgfm:fr-sale'),
('Weak figures.',"No country of the ten publishes pay for organic farms alone. The table shows farm work in general.",'farmp:us-crop, farmp:fr-steps, farmp:br-cna')],
cond=[('Outdoors.',"The hoe and the harrow work when the weather allows it, and the farmer follows. In the European Union farm, forestry and fishery workers have the longest working week of all occupations, 42 hours.",'orgfm:eu-field, farmst:eu-hrs'),
('Weather decides.',"Without the usual sprays a wet summer is a greater risk. French organic farmers name the climate among their difficulties.",'orgfm:eu-field, orgfm:fr-mood2'),
('Company of volunteers.',"On shared farms members come to help. Somebody has to show them which plant is the weed.",'orgfm:nl-hb3'),
('Fewer poisons.',"The farmer handles fewer dangerous products. Animals can pass on the same diseases as on any farm.",'orgfm:nl-hb, farmst:uk-zoo'),
('Desk work.',"Which product was used on which field, when, how much and why: all of it is recorded for the inspection.",'orgfm:eu-field, orgfm:eu-cert'),
('Open gates.',"Brazilian groups must let customers visit whenever they ask.",'orgfm:br-ocs, orgfm:nl-hb'),
('Coming and going.',"In the first eight months of 2025 2,696 French farmers became organic and 2,861 stopped, the first time that more left than came. Part of them retired, and not every successor stays organic.",'orgfm:fr-flow')],
fig2=moves(['Worker on an\\\\ organic farm','Head of\\\\ cultivation','Own certified\\\\ farm','Larger or\\\\ shared farm'],['Organic\\\\ inspector','Adviser','Processing,\\\\ farm shop','Teaching']),
fig2led='mktg:es-eco, agadv:pt-job, orgfm:nl-hb',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('A farm of one\'s own.',"With land, a certificate and customers. The conversion of the land runs in the meantime.",'orgfm:eu-cert'),
('Inspector.',"Certifiers need people who know a farm from the inside. The Spanish course names them among the employers.",'mktg:es-eco'),
('Adviser.',"Associations for organic farming employ advisers with a degree in farm sciences, in Portugal for example. They visit farms and explain the rules.",'agadv:pt-job'),
('Processing.',"Cheese, bread, juice, jam. Processors and traders need the certificate as well.",'orgfm:eu-cert'),
('Shared farms.',"Households buy a farm together and employ a farmer. The Netherlands has 25 of one such network, farmed by organic rules but without the certificate.",'orgfm:nl-hb, orgfm:nl-hb2')],
rel=[r"\textbf{Market gardener} (\cref{ch:market-gardener}): vegetables, organic or not.",r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): larger fields, more machines.",
r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): animals first.",r"\textbf{Poultry farmer} (\cref{ch:poultry-farmer}): eggs and meat, sometimes free range.",
r"\textbf{Agricultural adviser} (\cref{ch:agricultural-adviser}): helps with the conversion."],
prompt="""An organic farmer of about sixty, of Andean Latin American appearance, a woman in a plain sun hat, a long-sleeved work shirt and sturdy boots, kneels between rows of young vegetables with a hand hoe and looks at the roots of a weed, a flowering strip and a hedge at the edge of the small field behind her.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('in-clus','India, the same scheme: 52,289 groups, about 1.5 million hectares, 2.53 million farmers by February 2025','52289; 1500000; 2530000','groups; hectares; farmers','IN-PIB-PKVY')
r('nl-hb2','Netherlands: 25 such farms at work, about 15 more being founded; each owned by some 250 households who take its products','25; 15; 250','farms; households','NL-HERENB2')
r('eu-field','European Union, organic crops: soil fertility through rotation over several years with legumes, green manure, livestock manure and compost, at most 170 kg of nitrogen a hectare and year; no mineral nitrogen; pests and weeds are held back first by natural enemies, choice of varieties, rotation, mechanical and thermal means; authorised products only when that is not enough, and records of product, date, amount, field and need','170','kg a hectare a year','EU-ORG-REG')
r('eu-animal','European Union, organic livestock: organic feed; access to open air and pasture; no cages, boxes or flat decks; livestock tied to the land by the limit of 170 kg of nitrogen a hectare','170','kg a hectare a year','EU-ORG-REG')
r('eu-med','European Union, organic livestock: antibiotics and other synthetic medicines are not used as a precaution; no substances to promote growth, no hormones to control reproduction; permanent access to open air whenever weather and ground allow','rule','text','EU-ORG-REG')
r('fr-mood2','France, 2025: organic farmers face a difficult economic and climatic environment, says the organic agency','text','text','FR-BDT-BIO')
r('nl-hb3','Netherlands, the same farm: members are encouraged to help; the farmer works with a large group of volunteers; digital skills and practical repairs are asked for','list','text','NL-HERENB2')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
