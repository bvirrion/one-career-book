from h import *
from fin import fin
S='market-gardener'; p='mktg'
c=C(S,p,'market gardener',65,intro="Pay counts from the first year as a trained grower of vegetables. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 45-2092.00, 45-1011.00, 11-9013.00; ISCO-08 6113, 6111; SOC 2020 5112, 5111; ROME A1414; CBO 6223, 6120.\nNot read: hal.inrae.fr (closed by robots.txt), findajob.dwp.gov.uk (no answer), aura.chambre-agriculture.fr (503).")
s=c.src; r=c.row
s('FR-LAV-CLEG','L\'Aventure du vivant (French Ministry of Agriculture), job page, head of vegetable growing','https://www.laventureduvivant.fr/metiers/chef-de-cultures-legumieres-de-plein-champ')
s('FR-LAV-LEG2','L\'Aventure du vivant (French Ministry of Agriculture), job page, field vegetable worker','https://www.laventureduvivant.fr/metiers/agent-de-cultures-legumieres-de-plein-champ')
s('FR-LAV-SERRE','L\'Aventure du vivant (French Ministry of Agriculture), job page, greenhouse vegetable worker','https://www.laventureduvivant.fr/metiers/agent-de-cultures-legumieres-sous-serres')
s('FR-INRA-BH','INRA and AgroParisTech, final report on the micro-farm of Le Bec Hellouin 2011--2015','https://www.inrae.fr/sites/default/files/pdf/Rapport%20final_etude_2011-2015_Bec_Hellouin_30112015_0.pdf')
s('FR-INRA-BH6','INRA and AgroParisTech, report 6, organic market gardening and economic performance, February 2017','https://www.inrae.fr/sites/default/files/pdf/Fevrier-2017-rapport-6-Etude-INRA-AgroParisTech-maraichage-biologique-permaculturel-et-performance-economique.pdf')
s('NL-FH-GT65','Function handbook of the greenhouse agreement, functions 10.03 to 10.05 (grower\'s staff)','https://www.fnv.nl/getmedia/d11a3962-870d-4a44-9524-7c32b8180d04/1376-functiehandboek-glastuinbouw')
s('SA-IRSHAD-NF','Human Resources Development Fund, careers guide, nursery farmer','https://irshad.hrdf.org.sa/en/careers/search-job/4114')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-head','France, head of vegetable growing: plans production after the sales, orders young plants, fertiliser, plastic film, gives out the work, keeps crop sheets for traceability; outdoors and in tunnels, regular hours arranged freely','list','text','FR-LAV-CLEG')
r('fr-field','France, vegetable worker: prepares the soil, sows, plants out, fixes plants to strings, lays film and nets, thins, hoes, weeds, watches for pests, harvests, sorts, packs','list','text','FR-LAV-LEG2')
r('fr-glass','France, greenhouse vegetable worker: always under cover; plants in blocks of rock wool, ties the plants to wires, takes off leaves and side shoots, watches for disease, harvests; may lead seasonal workers','list','text','FR-LAV-SERRE')
r('fr-div','France, two kinds of growers: the market gardener raises 20 to 60 kinds of vegetables on 2 to 4 hectares, about a tenth under cover, and sells direct, alone or as a couple; the vegetable farmer raises 1 to 10 kinds by machine on more than 10 hectares and sells wholesale','20-60; 2-4; 1-10; 10','kinds; hectares','FR-INRA-BH6')
r('fr-inc','France, organic market gardening, a picture drawn from regional studies: 30,000 of product a hectare; a net income of 800 a month for 50 hours a week','30000; 800; 50','EUR; hours','FR-INRA-BH6')
r('fr-week','France, the same report, a source for the south: 3,000 hours a year for each grower, over 70 hours a week in the full season, about 45 in the slack one','3000; 70; 45','hours','FR-INRA-BH6')
r('fr-bec','France, farm of Le Bec Hellouin, 1,000 square metres of beds, 42 % under glass, worked by hand: sales of 32,788 with 2,006 hours in 2013 (43 a week), 57,284 with 3,026 hours in 2014; net income 898 to 1,132 a month in 2013, 1,337 to 1,571 in 2014, depending on the investment','32788; 57284; 2006; 3026; 898-1571','EUR; hours','FR-INRA-BH')
r('fr-bec2','The same: the 1,000 square metres are the most intensive part of the farm and do not suffice for a farm; sales by box, to restaurants, wholesalers, at the farm; the harvest depends strongly on the season; growers\' skills raised the sales from one year to the next','text','text','FR-INRA-BH')
r('nl-ind','Netherlands, independent greenhouse grower\'s hand: may do every task of the crop, sets the climate computer, plans the day, reports growth and condition of the plants; pruning, tying, disease control, internal transport','list','text','NL-FH-GT65')
r('uk-calc','Calculation from farmp:uk-wal, 39 hours x 52 weeks = 2,028 hours: grade C 27,337.44; grade D 29,994.12; grade E 32,914.44','27337.44; 29994.12; 32914.44','GBP a year','UK-WAL-AG')
s('UK-WAL-AG','Welsh Government, agricultural wages: minimum rates of pay from 1 April 2026','https://www.gov.wales/agricultural-wages-minimum-rates-pay')
r('id-kar','Calculation from indpay:id-jt-dist (district minimum of Karanganyar, 2,592,154) and indpay:id-sen: 2,673,807; 2,758,052; 3,026,858','2592154-3026858','IDR a month','IP-ID-JT')
r('sa-nf','Saudi Arabia, careers guide of the state fund: grower in a nursery, a trade of its own that asks for intermediate school','text','text','SA-IRSHAD-NF')
four(c,'fr',(12.51,(13.19,14.29),(13.19,14.29),(13.99,14.79)),'hour',1820,2026,'SEEE',('minw:fr-smic','farmp:fr-insee','farmp:fr-insee','farmp:fr-pay farmp:fr-steps'),'Legal minimum at the start; 35 hours a week.',('','most frequent pay band of vegetable growers','most frequent pay band of vegetable growers','steps 6 and 7 of the farm agreement assumed'),desc=('','most frequent band of workers in vegetables and horticulture, 24,000 to 25,999 a year (farmp:fr-insee), divided by 1,820 hours','the same','farm agreement (farmp:fr-pay), steps 6 and 7, assumed for a grower who runs the crop'),src='INSEE-BTS2023',unit='EUR an hour')
four(c,'nl',(16.74,(18.00,18.64),20.00,21.46),'hour',1976,2026,'AAAA','farmp:nl-gt farmp:nl-gtf','Agreement for greenhouses, independent grower\'s hand, one step a year; 38 hours a week, holiday allowance left out.')
four(c,'es',(17094,17094,17494.24,18294.72),'year','',2026,'AAEE',('farmp:es-cr minw:es-smi','farmp:es-cr minw:es-smi','farmp:es-crc','farmp:es-crc'),'Farm agreement of the province of Ciudad Real, greenhouse worker, raised to the legal minimum.',('','','supplement for years of service counted on top','supplement for years of service counted on top'),desc=('','','agreement of Ciudad Real with one supplement of 2.5 per cent on top of the legal minimum (farmp:es-crc)','the same with three supplements (farmp:es-crc)'),src='ES-CREAL-AGR',unit='EUR a year')
four(c,'pt',(930,930,940,940),'month',14,2026,'AAEE','farmp:pt-rib','Agreement of the farmers of Ribatejo, qualified operator; 14 payments, meal allowance left out.',('','','specialised operator assumed','specialised operator assumed'),desc='agreement of Ribatejo (farmp:pt-rib), specialised operator, assumed for an experienced grower',src='PT-BTE15',unit='EUR a month')
four(c,'br',(2105.34,2105.34,2443,(2443,2972)),'month',13,2026,'SSEE',('farmp:br-pr','farmp:br-pr','farmp:br-cna','farmp:br-cna'),'Regional minimum of the state of Paraná for farm workers.',('','','mean of the self-employed in agribusiness','from the mean of the self-employed to that of employees'),desc=('','','mean income of the self-employed in agribusiness (farmp:br-cna)','from the mean of the self-employed to that of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12896,15262),(13988,16562),(13988,16562),(13988,16562)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','skilled class assumed','skilled class assumed','skilled class assumed'),desc=('legal minimum of the semi-skilled class (farmp:in-month), assumed','legal minimum of the skilled class, assumed','the same','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(2592154.06,2673807,2758052,3026858),'month',12,2026,'SEEE',('indpay:id-jt-dist','mktg:id-kar','mktg:id-kar','mktg:id-kar'),'Legal minimum of the district of Karanganyar in Central Java, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district of Karanganyar times the seniority growth of the civil-service scale (mktg:id-kar)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3000,4280,4895,5920),'month',12,2026,'SSSS','cropf:sa-c farmp:sa-ord','Pay table of government wage earners, farm worker with a school certificate, who moves up to class C after two years; for Saudi nationals only.')
four(c,'us',(34320,35660,38840,45690),'year','',2025,'EEEE','farmp:us-crop','National wages of crop, nursery and greenhouse workers.',('25th percentile','median','75th percentile','90th percentile'),desc=('25th percentile of crop, nursery and greenhouse workers (farmp:us-crop)','median (farmp:us-crop)','75th percentile (farmp:us-crop)','90th percentile (farmp:us-crop)'),src='US-ONET-LW-4520',unit='USD a year')
four(c,'uk',(13.48,(13.48,14.79),14.79,16.23),'hour',2028,2026,'EEEE','farmp:uk-wal mktg:uk-calc','Legal farm wages of Wales, 39 hours a week.',('grade C assumed','grade C to D assumed','grade D assumed','grade E, manager, assumed'),desc=('grade C, advanced worker (farmp:uk-wal), assumed for a trained grower','grade C to D, assumed','grade D, senior worker, assumed','grade E, manager, assumed'),src='UK-WAL-AG',unit='GBP an hour')
d=dict(slug=S,title='Market gardener',no=65,prefix=p,codes='O*NET-SOC 45-2092.00, 45-1011.00, 11-9013.00; ISCO-08 6113, 6111; SOC 2020 5112, 5111; ROME A1414; CBO 6223, 6120',art='a market gardener',plural='market gardeners',
img='market-gardener-tunnel',cap='Tying tomatoes in a tunnel in May. By August the plants will reach the roof.',
glance=[('The job','Grows many kinds of vegetables on a few hectares, and usually sells them too.','mktg:fr-div, mktg:fr-head'),
('Route in','Farm or horticultural school, seasons on other people\'s farms, or a course for adults.','farmst:es-tpa, farmst:fr-bprea, farmst:pt-esac'),
('Licence','None, except a certificate for whoever uses pesticides in France.','farmst:fr-certi'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','43 to 58 a week over the year in a French study, far more in summer.','mktg:fr-bec, mktg:fr-week'),
('Status','Self-employed, alone or as a couple; employees in greenhouses and on big vegetable farms.','mktg:fr-div, mktg:fr-glass')],
job=[("Lettuce, radishes, leeks, beans, tomatoes, chard, pumpkins. Where the crop farmer grows five plants, the market gardener grows forty, each with its own date for sowing, planting, watering and picking.",'mktg:fr-div'),
('Two trades under one name.',"French researchers separate them clearly. One grower raises 20 to 60 kinds on two to four hectares, partly under cover, and sells at the farm gate, by weekly box or on the market. The other raises up to ten kinds by machine on more than ten hectares and sells wholesale.",'mktg:fr-div'),
('The calendar.',"The year is planned backwards from the sales. How many heads of lettuce a week, from which month to which? The young plants are ordered to match, and a bed must be free when they arrive.",'mktg:fr-head'),
('Planting.',"Beds are prepared, film or nets laid, seedlings set by hand or from the back of a machine.",'mktg:fr-field'),
('Under cover.',"In tunnels and greenhouses tomatoes and cucumbers climb up strings. Side shoots are pinched out, leaves taken off, week after week. In large glasshouses the plants stand in blocks of rock wool, and a computer runs the climate.",'mktg:fr-glass, mktg:nl-ind'),
('Large or small.',"How the work is shared out depends on the size. On a large holding one person drives the planter, another packs, a third ties up tomatoes. On a small one the same person does all of it.",'mktg:fr-field, mktg:fr-glass, mktg:fr-div'),
('Weeds, water, pests.',"Thinning, hoeing, weeding, earthing up. Nets go over the beds, and whoever walks past looks for disease, insects and pale leaves.",'mktg:fr-field'),
('Harvest and washing.',"Vegetables are cut, pulled or picked by hand, often to order. Then they are sorted, bunched, packed.",'mktg:fr-field'),
('Selling.',"Boxes for subscribers, a stall, two restaurants, a wholesaler for the surplus. Each way of selling has its own hours and its own price.",'mktg:fr-bec2, mktg:fr-div'),
('Paper.',"Orders of seed and plants, crop sheets that show what was done on which bed, wages for the helpers in summer.",'mktg:fr-head')],
people='54/84/70, 40/74/58, 30/70/50, 34/74/56, 26/60/42',reason=(94,14,102,12),why='planning many small crops, quick hands, dealing with customers',
day=[('5.50.',"June. First the salads, before the sun is on them. Knife, twist, crate. 120 heads.",'mktg:fr-field, mktg:fr-bec2'),
('7.30.',"Radishes in bunches of fifteen, rubber band, into the tub. The cold water feels good.",'mktg:fr-field'),
('8.45.',"A customer calls. Can the restaurant have ten kilos of broad beans by eleven? It can have six.",'mktg:fr-bec2'),
('9.30.',"Tunnel 2. Tomatoes: wind the string, pinch the side shoots. The hands turn green, then black.",'mktg:fr-glass'),
('11.15.',"34 degrees in the tunnel. Doors open, out.",'mktg:fr-glass, mktg:nl-ind'),
('14.00.',"The third batch of beans goes in, where the spinach was yesterday. Net over it, stones on the edges.",'mktg:fr-field, mktg:fr-head'),
('16.00.',"Forty-two boxes to pack: salad, radishes, chard, onions, a cabbage, a sheet with a recipe.",'mktg:fr-bec2'),
('19.10.',"The last subscriber has fetched hers. One round with the hose, then the seed order for autumn.",'mktg:fr-head')],
routes=[("People come to market gardening from two sides. Some learn it at sixteen in a farm school. Others change over later, out of an office, and need a course that takes adults.",'farmst:es-tpa, farmst:fr-bprea'),
('School.',"The Spanish course in farm production teaches vegetables along with fruit and flowers. A sister course is devoted to organic farming, from vegetables to eggs.",'farmst:es-tpa, mktg:es-eco'),
('After secondary school.',"France has a \\loc{BTSA} for plant production, Portugal a two-year course in organic farming at Coimbra. That one is also open to people over 23 without a secondary school certificate, after a test.",'farmst:fr-pa, farmst:pt-esac'),
('For adults.',"The \\loc{BPREA} is the French diploma for those who want to run a farm. It opens the right to start-up aid.",'farmst:fr-bprea'),
('Seasons.',"Whoever has picked, planted and packed for two or three growers knows how fast the work goes, and which mistakes to avoid. In Le Bec Hellouin the growers sold almost twice as much in the second year studied; the researchers put part of that down to growing skill.",'mktg:fr-bec, mktg:fr-bec2'),
('Land first.',"The researchers of Le Bec Hellouin wrote for people without a farm background who want to start on a small surface with little machinery. Their warning was plain: the results depend on the growers' experience, on continued training, and on choices of market and investment.",'mktg:fr-bec2'),
('Greenhouses.',"The Dutch agreement has a ladder of its own for growers' staff: from simple crop work to somebody who may do every task and sets the climate.",'farmp:nl-gtf, mktg:nl-ind')],
fig1=routes(['Lower\\\\ secondary school','Horticultural or\\\\ farm school','Course for adults','Seasons with\\\\ other growers','Market gardener','Head grower','Own farm, direct\\\\ sales']),
fig1led='farmst:es-tpa, farmst:fr-bprea, mktg:fr-head',fig1cap='Usual routes, with a second door for people who change jobs.',
rt=dict(fr=(r"\loc{bac pro}, \loc{BTSA} in plant production, or \loc{BPREA}",'1 to 3 years','lower secondary school; adults for the last','farmst:fr-len, farmst:fr-pa, farmst:fr-bprea'),
nl=(r"\loc{mbo} in plant production; practice",'2 to 4 years','school certificate, or none','stappr:nl-roa-bbl3-level, farmp:nl-gtf'),
es=(r"\loc{Producción Agropecuaria} or \loc{Agroecológica}",'2,000 hours','lower secondary certificate or test','farmst:es-tpa, mktg:es-eco'),
pt=("technical course in organic farming",'2 years','secondary school, or test from 23','farmst:pt-esac'),
br=(r"practice; \loc{Técnico em Agropecuária}",'0 or 1,400 hours','secondary school for the course','farmst:br-senar'),
**{'in':("family plot; skill course or degree",'practice to 4 years','school, or practice','farmst:in-cer, farmst:in-icar')},
id=("family plot; degree in agronomy",'practice, or 4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate school, then practice",'3 years','primary school','mktg:sa-nf'),
us=("practice; courses of a college",'months to 4 years','no certificate','bls:agricultural-workers, scist:us-calpoly-agr'),
uk=("college, apprenticeship, or practice",'1 to 2 years','some GCSEs for the apprenticeship','farmst:uk-gfw, farmst:uk-ncsfw')),
sel=[("The French schools for plant production had more places than takers in 2026.",'farmst:fr-pn'),
('Angers.',"In 2026 163 candidates applied for 27 places in the \\loc{BTSA} for plant production. 132 were ranked, and every one of them could have had an offer.",'farmst:fr-pa'),
('Tours.',"131 candidates for 13 places; 77 of them could be offered one.",'farmst:fr-pt'),
('Antibes.',"24 places were open on the Riviera, and 51 of 73 candidates could have been offered one. Ten enrolled.",'farmst:fr-pn'),
('Coimbra.',"36 places in organic farming. The course starts only if at least 15 people come.",'farmst:pt-esac'),
('Brazil.',"Agronomy at the São Paulo state university drew 6.8 candidates a place at one campus and 2.3 at another.",'scist:br-unesp'),
('And afterwards.',"Land, tunnels and customers are not handed out with the diploma. The French start-up grant asks for a farm diploma and a professional plan. For those who are still completing the diploma, half of the money comes at the beginning and the last fifth after four years.",'farmst:fr-dja, mktg:fr-dja2')],
st=dict(fr=(r"Angers, \loc{BTSA} plant production",'27 places; 132 of 163 could be offered one (2026)','farmst:fr-pa'),
nl=(r'\loc{mbo} colleges, plant production','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'\loc{Producción Agroecológica}, middle grade','certificate, or test from 17','mktg:es-eco, farmst:es-tpa'),
pt=('Escola Superior Agrária de Coimbra','36 places, organic farming','farmst:pt-esac'),
br=(r'Senar, \loc{técnico} courses','4,338 places in 20 states (2026)','farmst:br-senarv'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, agronomy','80 places','scist:id-ugm'),
sa=('Intermediate and vocational schools','no figure found','mktg:sa-nf'),
us=('Cal Poly, agriculture and environment','2,922 of 7,038 selected (2025)','scist:us-calpoly-agr'),
uk=('Apprenticeship, general farm worker','18 months; crop option','farmst:uk-gfw')),
meas="Pay before tax of people employed to grow vegetables. Those who own their market garden have the income told in the text, often less. The Dutch row is pay under glass. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('On one\'s own.',"A French review of regional studies drew this picture of an organic market garden: sales of \\eur{30000} a hectare, and \\eur{800} a month for a week of 50 hours.",'mktg:fr-inc'),
('Le Bec Hellouin.',"Researchers followed 1,000 square metres of beds in Normandy for several years, all worked by hand. In the first full year they sold for \\eur{32788}, in the next for \\eur{57284}. The grower's net income came to between \\eur{898} and \\eur{1571} a month, depending on the year and on what had been invested. They warned that such a small area is part of a farm, not a farm.",'mktg:fr-bec, mktg:fr-bec2'),
('Larger growers.',"In 2024 French farms with vegetables, mushrooms and flowers made \\eur{39200} for each full-time farmer. English horticulture had an average income of \\gbp{40700} a farm.",'farmp:fr-rica, farmp:uk-fbi'),
('The Netherlands.',"Two worlds again. For 2026 researchers expected \\eur{102000} for each family worker with vegetables outdoors and \\eur{380000} under glass.",'farmp:nl-inc'),
('Employees.',"A Dutch greenhouse pays an independent grower's hand \\eur{16.74} an hour at first and \\eur{21.46} at the top of the scale. In most of the other countries the legal minimum sets the pay.",'farmp:nl-gt, farmp:nl-gtf, minw:es-smi'),
('Wales.',"The law knows five grades for farm work. A manager must get at least \\gbp{16.23} an hour.",'farmp:uk-wal')],
cond=[('The season.',"In southern France one study counted more than 70 hours a week at the height of the season and about 45 in the slack time. The year came to 3,000 hours.",'mktg:fr-week'),
('What growers accept.',"At Le Bec Hellouin 43 hours a week, averaged over the year, were judged acceptable. 58 hours were not.",'mktg:fr-bec'),
('Bent over.',"Planting, weeding and picking happen near the ground. In the United States 49 per cent of crop workers bend or twist for most of the day, and half repeat the same movements.",'frmw:us-cond'),
('Heat and wet.',"Part of the work is outdoors in every season, part in tunnels. 40 per cent of American crop workers name great heat or cold as part of every day.",'frmw:us-cond, mktg:fr-field'),
('Called and sent home.',"In the greenhouses of Almería seasonal workers may be called with 24 hours of notice. When the work gets less they leave in reverse order.",'farmp:es-alm'),
('Alone or with others.',"Big vegetable farms and glasshouses work in teams, with seasonal helpers led by a permanent grower. On a small market garden there are often only one or two people all year.",'mktg:fr-glass, mktg:fr-div'),
('Hands and head.',"The beds at Le Bec Hellouin were worked by hand, without a tractor. Most market gardeners have some machines, and all of them carry many crops in the head at once.",'mktg:fr-bec, mktg:fr-div')],
fig2=moves(['Seasonal\\\\ worker','Grower\\\\ in a team','Head grower','Own market\\\\ garden'],['Nursery','Garden\\\\ centre','Teacher or\\\\ adviser','Box scheme or\\\\ shop']),
fig2led='mktg:fr-head, mktg:fr-glass, mktg:fr-bec2',fig2cap='Common moves. Dashed: beside the beds.',
lead=[('Head grower.',"On larger holdings the head grower programmes sowing and harvest after the orders, instructs the team, buys plants and film, and answers for the crop sheets.",'mktg:fr-head'),
('Glasshouse.',"Under glass the ladder goes on to working foreman, crop specialist and head of cultivation, a post at \\eur{18.90} to \\eur{24.86} an hour in the Dutch agreement.",'farmp:nl-gt, farmp:nl-gtf'),
('Own land.',"The French reports see most market gardeners work alone or as a couple, with help at the peak.",'mktg:fr-div'),
('Teaching.',"The Spanish course for organic growers names school gardens, nurseries and certifiers of organic produce among the employers, besides farms.",'mktg:es-eco')],
rel=[r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): few crops, many hectares, big machines.",r"\textbf{Gardener and groundskeeper} (this book): plants for the eye instead of the plate.",
r"\textbf{Horticulturist} (this book): raises ornamental plants, trees and young stock.",r"\textbf{Organic farmer} (this book): works by the rules of a label, often with vegetables.",
r"\textbf{Farm worker} (\cref{ch:farm-worker}): the same tasks, on somebody else's land."],
prompt="""Inside a plastic tunnel greenhouse in late May: a market gardener of about thirty-eight, of North African appearance, in a plain T-shirt and work trousers, winds a tall tomato plant around a hanging string;
rows of young tomato plants on both sides, a crate of early courgettes on the path, soft diffuse light. Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text,
no logo or brand.""")
s('ES-TODOFP-TPE','TodoFP (Spanish Ministry of Education), Técnico en Producción Agroecológica','https://www.todofp.es/que-estudiar/familias-profesionales/agraria/produccion-agroecologica.html')
r('es-eco','Spain, vocational course in organic farm production: jobs as organic farmer, stock and poultry farmer, beekeeper, milk or egg producer, nursery grower; employers include fruit and vegetable farms, nurseries, school gardens, certifiers','list','text','ES-TODOFP-TPE')
s('FR-BFC-DJA','Region Bourgogne-Franche-Comté, start-up grant for young farmers, notice of September 2026','https://europe-bfc.eu/sites/bfceurope/files/2026-09/notice_demande_aide_aap2026modif.pdf')
r('fr-dja2','France, start-up grant in Bourgogne-Franche-Comté for people still completing the diploma: 50 % at the start, 30 % on the diploma, the rest of at most 20 % after four years','50; 30; 20','%','FR-BFC-DJA')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
