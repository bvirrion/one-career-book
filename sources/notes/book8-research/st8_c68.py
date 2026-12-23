from h import *
from fin import fin
S='fish-farmer'; p='fishf'
c=C(S,p,'fish farmer',68,intro="Pay counts from the first year on a fish or shellfish farm. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scipay`, `scist`.\nCodes (not printed): O*NET-SOC 45-2093.00, 45-1011.00; ISCO-08 6221; SOC 2020 5119, 9119; ROME A1404; CBO 6313.\nNot read: jobs.aghires.com (asks for proof of a human), findajob.dwp.gov.uk (no answer).")
s=c.src; r=c.row
L='L\'Aventure du vivant (French Ministry of Agriculture), job page, '; U='https://www.laventureduvivant.fr/metiers/'
s('FR-LAV-PISC',L+'fish farm worker',U+'agent-piscicole')
s('FR-LAV-RPISC',L+'head of a fish farm',U+'responsable-delevage-piscicole')
s('FR-LAV-CONCH',L+'shellfish farm worker',U+'agent-conchylicole')
s('FR-FAM-MER26','FranceAgriMer, sector sheet on fishing and aquaculture, February 2026','https://www.franceagrimer.fr/sites/default/files/2026-02/35_FICHE_FILIERE_PECHE_AQUA_2026.pdf')
s('FAO-SOFIA26','FAO, The State of World Fisheries and Aquaculture 2026, press release of 16 June 2026','https://www.fao.org/newsroom/detail/sofia-2026--global-fisheries-and-aquaculture-production-reaches-new-highs/en')
s('ES-BOE-6078','BOE, national agreement for marine aquaculture, pay table of 2025, also the basis of the pay of 2026','https://boe.es/boe/dias/2025/03/26/pdfs/BOE-A-2025-6078.pdf')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: farmers of Baixo Alentejo and SETAAB; ANEFA and SETAAB; farm cooperatives','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('UK-SSF-MT','Scottish Sea Farms, marine technician, advert of March 2026 (Environment Coastal & Offshore)','https://ecomagazine.com/careers/ocean-career-scottish-sea-farms-marine-technician/')
s('UK-NCS-FISH','National Careers Service, fish farmer','https://nationalcareers.service.gov.uk/job-profiles/fish-farmer')
s('US-ONET-1011','O*NET OnLine, supervisors of farming, fishing and forestry workers (45-1011.00), with aquaculture','https://www.onetonline.org/link/details/45-1011.00')
s('SA-IRSHAD-FF','Human Resources Development Fund, careers guide, fish farmer','https://irshad.hrdf.org.sa/en/careers/search-job/4129')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-work','France, fish farm worker: freshwater farms, sea cages or tanks on land; feeds, weighs samples, checks amount and quality of the water, oxygen and health, treats, sorts and moves fish between tanks, harvests, packs, removes fish in bad condition, cleans and disinfects tanks, looks after grids, pumps and graders, writes the data down; always outdoors; at sea like a sailor, sometimes diving; watched day and night, so shifted hours are possible','list','text','FR-LAV-PISC')
r('fr-head','France, head of a fish farm: water supply, rations, feed stock, plan of sorting, vaccination and treatment, leads the staff, food safety and environmental rules, reports results; on call, because the stock must be watched day and night; field and office','list','text','FR-LAV-RPISC')
r('fr-shell','France, shellfish worker: sets collectors for oyster larvae in July and August, separates and sorts young oysters, puts them in bags on the beds, turns and grades them several times a year, ripens them in ponds, washes, sorts and packs; mussels on posts or ropes; heavy loads, work by the tides, in all seasons, busiest before Christmas; partly by machine','list','text','FR-LAV-CONCH')
r('fr-n','France 2023: 185,000 tonnes from aquaculture worth 929 million euros: oysters 90,400, mussels 54,500, trout 29,300; 330 fish farms in fresh water, 298 with ponds, 38 at sea; 2,597 firms with shellfish and crustaceans; 224 with algae','185000; 929; 90400; 54500; 29300; 330; 298; 38; 2597; 224','tonnes; million EUR; firms','FR-FAM-MER26')
r('fao','World 2024: farmed aquatic animals 103 million tonnes, above 100 million for the first time, 53 % of all aquatic animals; capture about 92 million tonnes, between 86 and 94 since the late 1980s','103; 53; 92; 86-94','million tonnes; %','FAO-SOFIA26')
r('es-pay','Spain, marine aquaculture, a year in 14 payments, table of 2025 that also serves for 2026: auxiliary and sailor 16,585.15; specialist 17,360.67; second-class fish farmer 18,219.72; first class 19,558.69; second-class diver 19,957.98; first-class diver 21,876.37; boat skipper 21,930.88; head of a plant or hatchery 29,273.05; technical director 32,348.02','16585.15-32348.02','EUR a year','ES-BOE-6078')
r('pt-scope','Portugal, the agreement of the contractors for forestry, farming and environment also covers fresh-water aquaculture; class 7 workers 935, class 5 operators 959, class 3 general foreman 1,011 a month','935; 959; 1011','EUR a month','PT-BTE26')
r('uk-ssf','United Kingdom, salmon farmer in Scotland, marine technician, March 2026: 26,279 to 30,232 a year; fish health and welfare, boat handling, farm tasks, feeding; training given, experience not essential; must pass the seafarer\'s medical (ML5); 46 sea farms, 3 hatcheries','26279-30232; 46; 3','GBP a year; farms','UK-SSF-MT')
r('uk-ncs','United Kingdom, fish farmer: 23,000 at the start to 35,000 with experience, 40 to 48 hours, evenings, weekends and holidays by rota; no set qualification for direct entry, sea-fishing background useful; tasks: eggs or young fish, feeding, water samples, grading, harvest, small boats, deliveries; ways on to hatchery management, inspection, own farm','23000-35000; 40-48','GBP a year; hours','UK-NCS-FISH')
r('us-cond','United States, supervisors of farm, fishing and forestry crews: 71 % outdoors in all weathers every day','71','%','US-ONET-1011')
r('sa-ff','Saudi Arabia, careers guide of the state fund: fish farmer, plans and carries out fish farming; intermediate education','text','text','SA-IRSHAD-FF')
a=2818585; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-kud','Calculation from indpay:id-jt-dist (district minimum of Kudus, 2,818,585) and indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'2818585-{ids[2]}','IDR a month','IP-ID-JT')
four(c,'fr',((14.29,15.38),(15.38,16.48),(16.48,19.23),(16.48,19.23)),'hour',1820,2026,'EEEE','scipay:fr-692a',"INSEE counts fishers and fish farm workers together, 2023; divided by 1,820 hours.",('most frequent band at 19 to 22 years','most frequent band at 23 to 26 years','most frequent band from 27 years','most frequent band from 31 years'),desc=('26,000 to 27,999 a year (scipay:fr-692a) divided by 1,820 hours','28,000 to 29,999 a year divided by 1,820 hours','30,000 to 34,999 a year divided by 1,820 hours','the same band'),src='INSEE-BTS2023',unit='EUR an hour')
four(c,'nl',(2573.72,2669.60,2815.06,(2866.30,3165.50)),'month',12,2026,'EEEE','farmp:nl-ot farmp:nl-otf','No agreement for fish or mussel farms was found: the agreement for open cultivation taken instead.',('group D assumed','group D assumed','group D assumed','group D to E assumed'),desc=('agreement for open cultivation (farmp:nl-ot), group D, assumed','the same after two years','the same after five years','top of group D to top of group E, assumed'),src='NL-CAO-OT',unit='EUR a month')
four(c,'es',(17360.67,18219.72,19558.69,(19558.69,21930.88)),'year','',2026,'AAAA','fishf:es-pay','National agreement for marine aquaculture: specialist, second class, first class, up to diver or skipper.')
four(c,'pt',(935,959,959,(959,1011)),'month',14,2026,'AAAE',('fishf:pt-scope','fishf:pt-scope','fishf:pt-scope','fishf:pt-scope'),'Agreement of the contractors for forestry, farming and environment, which covers fresh-water fish farms: worker, then operator; 14 payments.',('','','','operator to foreman assumed'),desc='operator to general foreman (fishf:pt-scope), assumed',src='PT-BTE26',unit='EUR a month')
four(c,'br',(1842,1842,2443,2972),'month',13,2026,'SSEE',('farmp:br-sc','farmp:br-sc','farmp:br-cna','farmp:br-cna'),'Regional minimum of Santa Catarina, which names aquaculture firms.',('','','mean of the self-employed in agribusiness','mean of employees in agribusiness'),desc=('','','mean of the self-employed in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12636,13962),(12896,15262),(13988,16562),(13988,16562)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('unskilled class assumed','semi-skilled class assumed','skilled class assumed','skilled class assumed'),desc=('legal minimum of the unskilled class (farmp:in-month), assumed','legal minimum of the semi-skilled class, assumed','legal minimum of the skilled class, assumed','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,*ids),'month',12,2026,'SEEE',('indpay:id-jt-dist','fishf:id-kud','fishf:id-kud','fishf:id-kud'),'Legal minimum of the district of Kudus in Central Java, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district of Kudus times the seniority growth of the civil-service scale (fishf:id-kud)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'SSSS','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners, group of workers with animals; for Saudi nationals only.')
four(c,'us',(31020,36670,45700,59320),'year','',2025,'EEEE',('farmp:us-anim','farmp:us-anim','farmp:us-anim','farmp:us-w1'),'National wages of farm, ranch and aquaculture animal workers, then of supervisors.',('25th percentile','median','75th percentile','median of supervisors'),desc=('25th percentile of farm, ranch and aquaculture animal workers (farmp:us-anim)','median (farmp:us-anim)','75th percentile (farmp:us-anim)','median of supervisors of farm, fishing and forestry crews (farmp:us-w1)'),src='US-ONET-LW-4529',unit='USD a year')
four(c,'uk',(26279,(26279,30232),30232,35000),'year','',2026,'EEEE',('fishf:uk-ssf','fishf:uk-ssf','fishf:uk-ssf','fishf:uk-ncs'),'Pay range offered by one Scottish salmon farmer, March 2026.',('lower end of one advert','range of one advert','upper end of one advert','experienced, careers service'),desc=('lower end of the advertised range (fishf:uk-ssf)','the advertised range','upper end of the advertised range','experienced fish farmer by the careers service (fishf:uk-ncs)'),src='UK-SSF-MT',unit='GBP a year')
d=dict(slug=S,title='Fish farmer',no=68,prefix=p,codes='O*NET-SOC 45-2093.00, 45-1011.00; ISCO-08 6221; SOC 2020 5119, 9119; ROME A1404; CBO 6313',art='a fish farmer',plural='fish farmers',
img='fish-farmer-cage',cap='Morning feed at a sea cage. How fast the fish come up tells how they are.',
glance=[('The job','Raises fish or shellfish in ponds, tanks, sea cages or on the shore.','fishf:fr-work, fishf:fr-shell'),
('Route in','Straight from school, or two years of aquaculture after it.','fishf:uk-ncs, farmst:fr-qf'),
('Licence','For work at sea a medical certificate; boat and diving papers for some posts.','fishf:uk-ssf, fishf:es-pay'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','40 to 48 a week with weekends; by the tides on the shore.','fishf:uk-ncs, fishf:fr-shell'),
('Output','Farms now give 53 per cent of all aquatic animals in the world.','fishf:fao')],
job=[("In 2024 the world's farms delivered 103 million tonnes of fish, shellfish and other water animals, more than the catch of all fishing boats. Somebody fed them every day.",'fishf:fao'),
('The water.',"Fish live or die by the water they are given. Amount, temperature and oxygen of the water are measured again and again, and a blocked grid or a stopped pump needs an answer within minutes.",'fishf:fr-work, fishf:fr-head'),
('Feeding.',"By hand, by machine, or from a boat. The fish farmer watches how the shoal comes up and how much sinks, and adjusts the ration.",'fishf:fr-work, fishf:fr-head'),
('Growing.',"A sample is netted, weighed and counted, and the average weight written down. Then the fish are sorted by size and moved, so that each tank holds animals of one size.",'fishf:fr-work'),
('Keeping count.',"How many went in, what they ate, what they weigh, how many died: every figure is written down. The figures go to the head of the farm, who discusses them with the staff and reports to the management.",'fishf:fr-work, fishf:fr-head'),
('Health.',"Vaccinations, baths against parasites, tanks scrubbed and disinfected. Fish in bad condition are taken out every day.",'fishf:fr-work, fishf:fr-head'),
('Harvest.',"Fish are caught to order, sorted, packed on ice and sent off the same day.",'fishf:fr-work, fishf:uk-ncs'),
('Pumps and nets.',"A fish farmer is also a mechanic: grids, pumps, graders, feeders, buildings and boats all have to be kept in order.",'fishf:fr-work, fishf:uk-ncs'),
('At sea.',"In salmon and sea bream farms the workplace is a ring of nets offshore. The work is partly a sailor's: mooring, handling boats, sometimes diving to check the nets.",'fishf:fr-work, fishf:uk-ssf, fishf:es-pay'),
('On the shore.',"Oysters and mussels need no feed. They need hands: young oysters go into mesh bags on iron tables, are turned, shaken, graded several times a year, then ripened in shallow ponds. Mussels grow on ropes wound round posts.",'fishf:fr-shell')],
people='36/78/56, 38/74/56, 24/62/42, 34/76/56, 22/54/36',reason=(90,14,98,12),why='noticing small changes, working with machines and boats, keeping records',
day=[('6.30.',"November, dark. Headlamp on, along the walkway from tank to tank. Oxygen: fine, fine, a little low in 7.",'fishf:fr-work'),
('6.50.',"Leaves in the intake grid of number 7. Rake, bucket. The needle climbs.",'fishf:fr-work'),
('7.45.',"First feed. The trout boil at the surface. In tank 3 they hang back.",'fishf:fr-work'),
('8.30.',"Net into tank 3. Two fish under the lamp, gills pale. The head of the farm rings the vet.",'fishf:fr-work, fishf:fr-head'),
('10.00.',"Sorting day. The grader rattles, small ones left, big ones right, wet gloves, wet everything.",'fishf:fr-work'),
('13.15.',"Order from two restaurants and a fishmonger: ninety kilos by four.",'fishf:fr-work, fishf:uk-ncs'),
('15.30.',"Ice, crates, van. The driver has the heating on and is popular for it.",'fishf:fr-work'),
('16.40.',"Weights, feed, losses into the computer. The alarm phone goes home with the head of the farm.",'fishf:fr-head, fishf:fr-work')],
routes=[("Fish farms hire people without any papers, and they hire graduates.",'fishf:uk-ncs, fishf:uk-ssf'),
('Straight in.',"A Scottish salmon farmer wrote in its advert of March 2026 that experience was welcome but not necessary, and that training would be given. Only the seafarer's medical was a must.",'fishf:uk-ssf'),
('From the boats.',"The British careers service names sea fishing as a useful background. Whoever can handle a boat, a rope and a net has half of the daily skills.",'fishf:uk-ncs'),
('Aquaculture school.',"France offers the \\loc{BTSA} in aquaculture at Fouesnant in Brittany and at Ahun, far from the sea, among other places.",'farmst:fr-qf, farmst:fr-qa'),
('School of the sea.',"Spain teaches aquaculture in its family of maritime courses, up to a higher technician. France has a vocational baccalaureate for marine farming in its maritime schools, which are mostly boarding schools on the coast.",'fishf:es-mar, fishr:fr-mar'),
('University.',"Fishery engineering in Brazil and the study of fishery products in Indonesia lead to posts as technicians, hatchery staff and heads of farms.",'scist:br-unesp, scist:id-ugm'),
('What helps.',"Knowing how a healthy fish behaves matters more than any certificate. The French job page asks for a sharp eye and care. A pump that sounds different and a shoal that stays low are both messages.",'fishf:fr-work'),
('Diving and driving a boat.',"On marine farms these are trades within the trade. The Spanish agreement has separate grades for divers of the first and second class and for the skipper of a farm boat, and pays them above the fish farmer who stays on deck.",'fishf:es-pay')],
fig1=routes(['Any school\\\\ certificate','Aquaculture\\\\ school','Sea fishing','Fish farm\\\\ worker','Fish farmer','Head of\\\\ a farm','Diver or\\\\ skipper']),
fig1led='fishf:uk-ncs, farmst:fr-qf, fishf:es-pay',fig1cap='Usual routes on fish farms.',
rt=dict(fr=(r"\loc{BTSA} in aquaculture, or direct entry",'2 years after school','secondary school','farmst:fr-qf, farmst:fr-qa'),
nl=(r"\loc{mbo}; training on the job",'0 to 4 years','school certificate, or none','stappr:nl-roa-bbl3-level'),
es=(r"direct entry; \loc{Técnico Superior en Acuicultura}",'0 to 2 years','none for auxiliary staff','fishf:es-pay, fishf:es-mar'),
pt=("direct entry as a worker",'on the job','compulsory school','fishf:pt-scope'),
br=(r"practice; \loc{Engenharia de Pesca}",'5 years','university entrance test','scist:br-unesp'),
**{'in':("degree in fisheries, or practice",'4 years','national entrance test','farmst:in-icar')},
id=("degree in fishery products, or practice",'4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate school, then practice",'3 years','primary school','fishf:sa-ff'),
us=("practice; college course",'months to 4 years','none','scist:us-calpoly-agr, bls:agricultural-workers'),
uk=("direct entry; college; degree",'0 to 3 years','none for direct entry','fishf:uk-ncs')),
sel=[("Fish are a small subject with few schools, so the numbers are small too.",'farmst:fr-qa'),
('Fouesnant.',"32 places, 211 candidates in 2026. 162 could be offered one, 28 enrolled.",'farmst:fr-qf'),
('Ahun.',"15 places in the hills of the Creuse, 122 candidates; 107 could have had an offer. In the end 17 came.",'farmst:fr-qa'),
('Brazil.',"The São Paulo state university had 24 places in fishery engineering and 0.9 candidates for each: whoever passed the test got in.",'scist:br-unesp'),
('Indonesia.',"Universitas Gadjah Mada offers 75 places for the technology of fishery products.",'scist:id-ugm'),
('On the farm.',"Employers look for practical people who can turn to any task and manage their time. At sea the doctor has a say too: without the medical certificate nobody goes on board.",'fishf:uk-ncs, fishf:uk-ssf')],
st=dict(fr=(r"Fouesnant, \loc{BTSA} aquaculture",'32 places; 162 of 211 could be offered one (2026)','farmst:fr-qf'),
nl=(r'\loc{mbo} colleges','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'Vocational schools for sea and fishing','no figure found','fishf:es-mar'),
pt=('On the job','--','fishf:pt-scope'),
br=('Unesp, fishery engineering','24 places, 0.9 candidates a place','scist:br-unesp'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, fishery products','75 places','scist:id-ugm'),
sa=('Intermediate and vocational schools','no figure found','fishf:sa-ff'),
us=('Cal Poly, agriculture and environment','2,922 of 7,038 selected (2025)','scist:us-calpoly-agr'),
uk=('Fish farms, direct entry','no set qualification','fishf:uk-ncs')),
meas="Pay before tax of employees on fish and shellfish farms, or in the nearest group where a country has no figure of its own. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Spain.',"Marine aquaculture has a national agreement. The table of 2025, kept as the basis for 2026, runs from the auxiliary at \\eur{16585} a year, below the legal minimum of 2026 and therefore raised, to the first-class fish farmer at \\eur{19559}, the skipper at \\eur{21931} and the head of a plant at \\eur{29273}.",'fishf:es-pay, minw:es-smi'),
('Diving pays.',"A first-class diver of the same farm gets \\eur{21876}, about \\eur{2300} more than a first-class fish farmer.",'fishf:es-pay'),
('Scotland.',"One salmon company offered \\gbp{26279} to \\gbp{30232} for marine technicians in the spring of 2026. The careers service gives \\gbp{23000} to \\gbp{35000} for the whole country. Its lower figure lies under the legal minimum for a full week in 2026.",'fishf:uk-ssf, fishf:uk-ncs, cropf:uk-basis'),
('France.',"The statistics put fish farm workers and sea fishers into one group. From the age of 27 the most frequent band is \\eur{30000} to \\eur{34999} a year, higher than for vegetable growers.",'scipay:fr-692a, farmp:fr-insee'),
('Mussels in the red.',"Dutch mussel growers lost \\eur{3} million together in the season that ended in May 2025. Researchers at Wageningen see little room for new boats or methods.",'fishf:nl-mus'),
('Portugal.',"Fish farms in fresh water fall under the agreement for forest and farm contractors: \\eur{935} a month for a worker, \\eur{959} for an operator.",'fishf:pt-scope'),
('Southern Brazil.',"Santa Catarina names aquaculture firms in its regional minimum: \\brl{1842} a month in 2026.",'farmp:br-sc')],
cond=[('Wet and cold.',"The work is outdoors all year, in waders or oilskins. Hands are in cold water in January as in July. Among American supervisors of farm and fishing crews 71 per cent are out in the weather every day.",'fishf:fr-work, fishf:us-cond'),
('Machines and data.',"Whether feed is given by hand or by machine, somebody has to check that it arrives, keep the grader running and enter the figures. For the head of the farm the office is half of the workplace.",'fishf:fr-work, fishf:fr-head'),
('Never closed.',"Fish cannot be left alone. Farms are watched day and night, with shifted hours for the staff and an alarm phone for the head. The British careers service lists evenings, weekends and holidays, by rota.",'fishf:fr-work, fishf:fr-head, fishf:uk-ncs'),
('By the tide.',"On the oyster beds the sea makes the timetable. Work starts when the tables fall dry, be it at noon or at five in the morning.",'fishf:fr-shell'),
('Christmas.',"The markets set the pace as well. For oysters the weeks before the holidays are the busiest of the year: beds, washing, sorting and packing all at once, in December weather.",'fishf:fr-shell'),
('Two workplaces.',"Inland farms lie by rivers and springs, often far from town. Sea farms are reached by boat, and the way there and back is part of the shift. In wind and swell the walkway round a cage moves under the feet.",'fishf:fr-work, fishf:uk-ncs'),
('Loads.',"Sacks of feed, wet bags of oysters, nets, crates. Machines have taken over a good part, not all.",'fishf:fr-shell, fishf:fr-work'),
('Medical check.',"A salmon farm in Scotland asks its marine technicians to pass the medical for seafarers. Experience is no condition; training is given.",'fishf:uk-ssf'),
('Losses.',"A sick tank or a failed pump can cost months of work in one night. The daily round exists for that reason.",'fishf:fr-head, fishf:fr-work')],
fig2=moves(['Farm\\\\ worker','Fish\\\\ farmer','Head of\\\\ a farm','Own farm'],['Diver or\\\\ skipper','Hatchery\\\\ technician','Fish health\\\\ or inspection','Fishmonger or\\\\ processor']),
fig2led='fishf:uk-ncs, fishf:fr-head, fishf:es-pay',fig2cap='Common moves. Dashed: beside the tanks.',
lead=[('Head of a farm.',"Runs water, feed, staff and the plan of sorting and treatment, watches costs and results, and is on call at night.",'fishf:fr-head'),
('Skipper or diver.',"On marine farms a certificate opens better-paid posts without leaving the farm: boat, nets, underwater checks.",'fishf:es-pay'),
('Hatchery.',"Raising fish from eggs is a speciality with its own staff. One Scottish company has 46 sea farms and three hatcheries.",'fishf:uk-ssf, fishf:uk-ncs'),
('Science and inspection.',"With further training some move to fisheries management, biology, or the inspection of waters.",'fishf:uk-ncs'),
('Own farm.',"France counts 330 fish farms in fresh water, 298 with ponds, and nearly 2,600 firms with shellfish. Most are small.",'fishf:fr-n'),
('Good and bad seasons.',"Mussel landings in the Netherlands fell from 33 to 21 million kilograms in one season and rose to 27 in the next. Whoever farms in open water lives with such swings, as a fisher does.",'fishf:nl-mus2'),
('Farm and catch.',"The catch at sea has stood between 86 and 94 million tonnes since the late 1980s. The rise since then has come from farms.",'fishf:fao')],
rel=[r"\textbf{Fisher} (\cref{ch:fisher}): brings in what nobody has fed.",r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): animals on land, with the same daily round.",
r"\textbf{Fisheries officer} (this book): checks waters, catches and farms.",r"\textbf{Marine biologist} (\cref{ch:marine-biologist}): studies the animals and their water.",
r"\textbf{Farm worker} (\cref{ch:farm-worker}): the shortest route to paid work with animals."],
prompt="""A round floating sea cage in a calm bay at first light: a fish farmer of about thirty, of South Asian appearance, in orange oilskin trousers, a plain jacket and a life vest, stands on the walkway and throws a scoop of
feed over the net; the surface ripples with fish, low hills behind. Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
s('ES-TODOFP-MAR','TodoFP (Spanish Ministry of Education), family of sea and fishing courses','https://www.todofp.es/que-estudiar/familias-profesionales/maritimo-pesquera.html')
r('es-mar','Spain, vocational courses of the sea and fishing family, with aquaculture among them','text','text','ES-TODOFP-MAR')
s('NL-WUR-FISH','Wageningen University & Research, fisheries record modest profit for second consecutive year, 10 July 2026','https://www.wur.nl/en/news/fisheries-record-modest-profit-second-consecutive-year')
r('nl-mus2','Netherlands, mussels: landings 33, then 21 (2024/2025), then 27 million kilograms','33; 21; 27','million kg','NL-WUR-FISH')
r('nl-mus','Netherlands, mussel farming, season 2024/2025: a loss of 3 million euros; limited room to invest in new vessels and methods','3','million EUR','NL-WUR-FISH')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
