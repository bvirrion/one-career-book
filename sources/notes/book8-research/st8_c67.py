from h import *
from fin import fin
S='beekeeper'; p='beek'
c=C(S,p,'beekeeper',67,intro="Pay counts from the first season as a trained beekeeper on a bee farm. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6123; SOC 2020 5119, 9119; ROME A1409; CBO 6134.\nNot read: extension.oregonstate.edu (closed by robots.txt); onisep.fr (barred); commercial guides to the trade (not sources).")
s=c.src; r=c.row
s('FR-FAM-API26','FranceAgriMer, sector sheet on beekeeping, February 2026','https://www.franceagrimer.fr/sites/default/files/2026-02/01_FICHE_FILIERE_APICULTURE_2026.pdf')
s('FR-FAM-OBS24','FranceAgriMer, observatory of honey and royal jelly production, 2024 data, July 2025','https://www.franceagrimer.fr/sites/default/files/2025-07/SYN-API_Observatoire_Miel_et_Gel%C3%A9eRoyale_2024%20.docx.pdf')
s('US-FDD-BEE','University of Illinois, farmdoc daily, costs and returns of a migratory beekeeping operation 2025--2026','https://farmdocdaily.illinois.edu/2026/10/sample-cost-and-returns-for-a-migratory-commercial-beekeeping-operation-2025-2026.html')
s('US-FDD-LOSS','University of Illinois, farmdoc daily, the high cost of honey bee colony losses, May 2026','https://farmdocdaily.illinois.edu/2026/05/the-high-cost-of-honey-bee-colony-losses-rebuilding-inventories-and-managing-health.html')
s('US-DOL-BEEFL','US Department of Labor, seasonal jobs, beekeeping workers, Zolfo Springs (Florida), September 2026 to April 2027','https://seasonaljobs.dol.gov/jobs/H-300-26174-042744')
s('US-DOL-BEEMN','US Department of Labor, seasonal jobs, beekeeper, Odessa (Minnesota), May to October 2026','https://seasonaljobs.dol.gov/jobs/H-300-26071-697443')
s('US-DOL-BEELA','US Department of Labor, seasonal jobs, beekeeper, Marksville (Louisiana), August 2026 to February 2027','https://seasonaljobs.dol.gov/jobs/H-300-26183-073734')
s('UK-BFA-APP','Bee Farmers\' Association, apprenticeships','https://beefarmers.co.uk/about-bee-farming/rowsebfa-apprenticeships')
s('UK-NCS-BEE','National Careers Service, beekeeper','https://nationalcareers.service.gov.uk/job-profiles/beekeeper')
s('IN-PIB-BEE','Press Information Bureau, National Beekeeping and Honey Mission, November 2025','https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025112682601.pdf')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: farmers of Baixo Alentejo and SETAAB; ANEFA and SETAAB; farm cooperatives','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('SA-IRSHAD-BEE','Human Resources Development Fund, careers guide, beekeeper','https://irshad.hrdf.org.sa/en/careers/search-job/4123')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-n','France 2024: 68,571 registered beekeepers, 1,858,646 hives going into winter, 21,585 tonnes of honey; beekeepers with fewer than 50 hives made 23.9 % of it, those with more than 400 hives 37.4 %; a quarter of the honey made by hives that are moved; 67.5 % put into jars by the beekeepers','68571; 1858646; 21585; 23.9; 37.4; 25.3; 67.5','persons; hives; tonnes; %','FR-FAM-API26')
r('fr-kinds','France 2024, shares of the honey: sunflower 10.9 %, lavender 10.3 %, chestnut 9.1 %, rape 6.1 %, acacia 3.9 %, lime tree 3.4 %','10.9; 10.3; 9.1; 6.1; 3.9; 3.4','%','FR-FAM-API26')
r('fr-yield','France, honey for each producing hive: 15.2 kg in 2024, 22.5 kg in 2023, 14.0 to 32.6 kg in the years from 2014 on; 72 to 76 % of the hives of farms with more than 50 hives went back into production after the winter','15.2; 22.5; 14.0-32.6; 72-76','kg; %','FR-FAM-OBS24')
r('fr-price','France 2024, mean price of conventional honey: 7.80 a kilogram in bulk, 14.10 in jars sold direct; bulk sunflower 4.00, lavender 8.50; direct sale 41 % of the volume','7.8; 14.1; 4.0; 8.5; 41','EUR a kg; %','FR-FAM-OBS24')
r('fr-calc','Calculation from beek:fr-yield and beek:fr-price: 400 hives x 15.2 kg = 6,080 kg; at 7.80 a kilogram 47,424; at 14.10 85,728, before all costs','6080; 47424; 85728','kg; EUR','FR-FAM-OBS24')
r('fr-varroa','France 2024: bad weather, renewal of the colonies, varroa mites and the Asian hornet named as pressures on production','text','text','FR-FAM-OBS24')
r('us-op','United States 2025--2026, model of a migrating business with 8,500 colonies: 5,000 rented for almond pollination at 195 a colony, 70 pounds of honey a colony sold at 1.90 a pound; about 31 a colony left after cash costs, a loss of 62 once equipment is replaced; labour 32 % of operating costs, transport 25 %, feed 18 %, varroa treatment 16 %','8500; 5000; 195; 70; 1.90; 31; 62; 32; 25; 18; 16','colonies; USD; pounds; %','US-FDD-BEE')
r('us-loss','United States: beekeepers report a loss of about 41 % of their colonies a year on average since 2008; colonies are divided and replaced, so the total has stayed about the same; 47 % of colonies touched by varroa mites from April to June','41; 47','%','US-FDD-LOSS')
r('us-fl','United States, Florida, September 2026: 15.06 an hour; setting out hives, looking for disease, parasites and mites, medicating, feeding with cakes and syrup, replacing queens, deciding when to split a hive, add or remove a box and take the honey, writing down treatments; no serious allergy to stings, pollen or honey','15.06','USD an hour','US-DOL-BEEFL')
r('us-mn','United States, Minnesota, May to October 2026: 19.33 an hour, 48 hours a week, weekends possible, six months of experience, loads up to 75 pounds, driving licence; build and move hives by truck, rear queens, split colonies, harvest','19.33; 48; 6; 75','USD an hour; hours; months; pounds','US-DOL-BEEMN')
r('us-la','United States, Louisiana, 2026: three months of experience on a bee farm; no fear of bees; raising queens, extracting honey, hauling hives between places, making and painting boxes; loading trucks for long periods','3','months','US-DOL-BEELA')
r('uk-app','United Kingdom, bee farming apprenticeship: three years on a bee farm, two study blocks of two weeks a year (equipment, woodwork, queen rearing, plants, diseases, bottling, business); 30 trainees placed in the first five years from 2014','3; 2; 30','years; weeks; persons','UK-BFA-APP')
r('uk-ncs','United Kingdom, beekeeper: pay and hours listed as variable; route by a short college course or by starting as a hobby; building and repairing hives, checking health, breeding queens, bottling, selling, training others; may move into bee farming on a larger scale, or research on pollination','text','text','UK-NCS-BEE')
r('in-n','India: about 14,859 beekeepers registered in October 2025; about 140,000 tonnes of honey in 2024; second exporter of the world','14859; 140000','persons; tonnes','IN-PIB-BEE')
r('pt-op','Portugal, beekeeping operator: organises and carries out the production, protection and upkeep of colonies in the countryside by the rules on quality and safety','text','text','PT-BTE26')
r('sa-bee','Saudi Arabia, careers guide of the state fund: beekeeper, a trade of its own; intermediate education','text','text','SA-IRSHAD-BEE')
a=2756501; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-jep','Calculation from indpay:id-jt-dist (district minimum of Jepara, 2,756,501) and indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'2756501-{ids[2]}','IDR a month','IP-ID-JT')
G='trade certificate step assumed'
four(c,'fr',(12.84,(13.37,13.99),14.79,15.79),'hour',1820,2026,'EEEE','farmp:fr-pay farmp:fr-steps','National agreement for farm work, 35 hours a week.',('step 4 assumed','steps 5 and 6 assumed','step 7 assumed','step 8 assumed'),desc=('national farm agreement (farmp:fr-pay), step 4, assumed for a trained beekeeper','steps 5 and 6, assumed','step 7, assumed','step 8, supervisor, assumed'),src='FR-IDCC7024-10',unit='EUR an hour')
four(c,'nl',(16.08,(17.19,17.77),18.99,19.65),'hour',1976,2026,'EEEE','farmp:nl-gt farmp:nl-gtf','Agreement for greenhouses, whose crops need pollination; 38 hours a week.',('group E assumed',)*4,desc='greenhouse agreement (farmp:nl-gt), group E by years, assumed: no agreement names beekeepers',src='NL-CAO-GT',unit='EUR an hour')
four(c,'es',(17094,17590.35,17590.35,(17590.35,19260.30)),'year','',2026,'AAAE',('farmp:es-sal minw:es-smi','farmp:es-salc','farmp:es-salc','farmp:es-salc'),'Farm agreement of the province of Salamanca: beekeepers with two years of experience count as qualified workers.',('','','','qualified worker to foreman assumed'),desc='qualified worker to foreman of the Salamanca agreement (farmp:es-salc), assumed',src='ES-SALAM-CAMPO',unit='EUR a year')
four(c,'pt',(959,)*4,'month',14,2026,'AAAA','farmp:pt-anefa beek:pt-op','Agreement of the contractors for forestry, farming and environment, beekeeping operator, one rate; 14 payments, meal allowance left out.')
four(c,'br',(1842,1842,2443,(2443,2972)),'month',13,2026,'SSEE',('farmp:br-sc','farmp:br-sc','farmp:br-cna','farmp:br-cna'),'Regional minimum of Santa Catarina for farm workers.',('','','mean of the self-employed in agribusiness','from the mean of the self-employed to that of employees'),desc=('','','mean of the self-employed in agribusiness (farmp:br-cna)','from the mean of the self-employed to that of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12896,15262),(12896,15262),(13988,16562),(13988,16562)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','semi-skilled class assumed','skilled class assumed','skilled class assumed'),desc=('legal minimum of the semi-skilled class (farmp:in-month), assumed','the same','legal minimum of the skilled class, assumed','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,*ids),'month',12,2026,'SEEE',('indpay:id-jt-dist','beek:id-jep','beek:id-jep','beek:id-jep'),'Legal minimum of the district of Jepara in Central Java, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district of Jepara times the seniority growth of the civil-service scale (beek:id-jep)',src='IP-ID-JT',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'SSSS','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners, group of workers with animals; for Saudi nationals only.')
four(c,'us',(15.06,(15.06,19.33),19.33,(19.33,21.97)),'hour',2080,2026,'EEEE',('beek:us-fl','beek:us-fl beek:us-mn','beek:us-mn','beek:us-mn farmp:us-anim'),'Seasonal posts published by the Department of Labor, counted as a full year.',('one post in Florida','Florida to Minnesota','one post in Minnesota','Minnesota to the 75th percentile of farm animal workers'),desc=('advertised rate of one post in Florida (beek:us-fl)','rates of two posts, Florida and Minnesota','advertised rate of one post in Minnesota (beek:us-mn)','from that rate to the 75th percentile of farm animal workers, 45,700 a year (farmp:us-anim), divided by 2,080 hours'),src='US-DOL-BEEMN',unit='USD an hour')
four(c,'uk',(25775.88,29964,29964,35004.4),'year','',2026,'SEEE',('minw:uk-nlw cropf:uk-basis','farmp:uk-ashe','farmp:uk-ashe','farmp:uk-ashe'),'Legal minimum for 39 hours a week.',('','median of farm workers, 2025','median of farm workers, 2025','median of farmers in employment, 2025'),desc=('','median of farm workers (farmp:uk-ashe)','the same','median of farmers in employment (farmp:uk-ashe)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Beekeeper',no=67,prefix=p,codes='O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6123; SOC 2020 5119, 9119; ROME A1409; CBO 6134',art='a beekeeper',plural='beekeepers',
img='beekeeper-frame',cap='A frame held against the light. Closed cells in the middle: a healthy brood.',
glance=[('The job','Keeps colonies of honey bees, harvests honey and lends the hives to growers.','beek:uk-ncs, beek:us-op'),
('Route in','A course or a few hives of one\'s own, then seasons on a bee farm.','beek:uk-ncs, beek:us-la'),
('Licence','None for the job.','beek:uk-ncs'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','48 a week in one American season; little to harvest in winter.','beek:us-mn, beek:fr-yield'),
('Status','Mostly a sideline: in France 68,571 beekeepers share 1.86 million hives.','beek:fr-n')],
job=[("A cow can be led out of the barn. A colony of bees cannot. A professional looks after several hundred of them, spread over many places, and must judge from a few frames how the whole colony is doing.",'beek:us-fl, beek:us-mn'),
('The inspection.',"Smoke, lid off, a frame out. Is there a queen, are there eggs, is there food for the next weeks? Too many bees means a swarm; the colony is split in good time or gets another box on top.",'beek:us-fl, beek:us-la'),
('Health.',"The mite \\emph{Varroa} is in nearly every discussion of the trade. In American counts it touched 47 per cent of colonies between April and June. The beekeeper counts mites, treats, writes the treatment down.",'beek:us-loss, beek:us-fl'),
('Queens and young colonies.',"Bee farmers rear queens, replace old ones and divide strong colonies. They have to: American beekeepers report losing about 41 per cent of their colonies a year, and make up the number by dividing the rest.",'beek:us-loss, beek:us-la'),
('Moving.',"Hives follow the flowers: rape, acacia, lavender, chestnut. A quarter of French honey comes from hives that travel, usually on a lorry and before sunrise, when the bees are inside.",'beek:fr-n, beek:fr-kinds'),
('Pollination.',"Growers pay to have bees in their orchards. In the United States a colony in the almond blossom brings \\usd{195}; for a large business that can count for more than honey.",'beek:us-op'),
('Harvest.',"Full frames are taken off, uncapped, spun. The honey rests, is stirred, goes into drums or jars. French beekeepers fill two thirds of their honey into jars themselves.",'beek:fr-n, beek:uk-ncs'),
('The notebook.',"What was fed, which colony got a new queen, which was treated and when. With several hundred hives nobody remembers it, and the treatments must be on record.",'beek:us-fl'),
('Workshop.',"In winter boxes are built, repaired and painted, wax is melted, and honey is sold.",'beek:us-la, beek:uk-ncs')],
people='52/86/70, 42/76/62, 18/56/36, 32/74/54, 20/52/34',reason=(94,14,102,12),why='reading a colony from few signs, planning a season, calm work with the hands',
day=[('5.10.',"June. The lorry stands in the lane, hives strapped, net over the load. Forty kilometres to the lime trees.",'beek:us-mn, beek:fr-kinds'),
('6.40.',"Down they go, one after the other, entrance to the south-east. The first bees are out before the last hive stands.",'beek:us-mn'),
('8.30.',"Coffee from the flask. A sting on the wrist; scrape, not squeeze.",'beek:us-fl'),
('9.00.',"Yard 4, thirty colonies. Lid, smoke, frame. Eggs. Good. Next. In number 17 no eggs, and a different sound.",'beek:us-fl'),
('11.20.',"Number 17 gets a new queen in a small cage. A cross on the lid, a line in the notebook.",'beek:us-fl'),
('13.30.',"Second boxes on the strong ones. A full box weighs over twenty kilos, and there are nineteen of them.",'beek:us-mn'),
('16.00.',"Honey room. The spinner hums, acacia runs through the sieve, almost colourless.",'beek:uk-ncs, beek:fr-kinds'),
('18.30.',"Labels, two cartons for the shop in town, and a call from a farmer: the rape will be sprayed tomorrow evening.",'beek:uk-ncs, beek:us-loss')],
routes=[("No other farm trade is learned so often in the back garden.",'beek:uk-ncs'),
('Hobby first.',"The British careers service names two ways in: a short course at a college, or bees as a hobby and learning as one goes. Associations hold taster days, where beginners open a hive next to somebody who knows how.",'beek:uk-ncs'),
('Apprenticeship.',"The British bee farmers run one of their own. It lasts three years on a bee farm, with two study blocks of two weeks a year. The list of subjects shows how wide the trade is: woodwork, queen rearing, botany, microscopy, bottling, marketing. In its first five years it placed 30 people.",'beek:uk-app'),
('Farm school.',"Spain counts beekeeping among the trades of its general farm course and of its course in organic farming. In France those who want to farm on their own account take the \\loc{BPREA}.",'farmst:es-tpa, mktg:es-eco, farmst:fr-bprea'),
('Seasons.',"American bee farms ask for three to six months of experience on another bee farm, a driving licence, no fear of bees, and no serious allergy to their stings.",'beek:us-la, beek:us-mn, beek:us-fl'),
('What has to be learned.',"Biology comes first: the brood, the food plants, the diseases. Then come skills that have little to do with insects, such as driving a loaded lorry, repairing a box and keeping accounts.",'beek:uk-app, beek:us-mn'),
('Growing slowly.',"Colonies multiply by division, so a business can be built up from its own bees. Ten hives become thirty, then a hundred, usually beside another job.",'beek:us-la, beek:fr-n')],
fig1=routes(['Any school\\\\ certificate','Farm school or\\\\ short course','Own hives as\\\\ a hobby','Seasons on\\\\ a bee farm','Beekeeper','Bee farm\\\\ foreman','Own bee farm']),
fig1led='beek:uk-ncs, beek:us-la, beek:uk-app',fig1cap='Usual routes. Many stay at the hobby, by choice.',
rt=dict(fr=(r"\loc{BPREA}, or practice",'1 to 2 years','adults; no diploma for practice','farmst:fr-bprea'),
nl=(r"\loc{mbo} in farming; course and practice",'1 to 4 years','school certificate, or none','stappr:nl-roa-bbl3-level'),
es=(r"\loc{Producción Agropecuaria} or \loc{Agroecológica}",'2,000 hours','lower secondary certificate or test','farmst:es-tpa, mktg:es-eco'),
pt=("technical course, organic farming; practice",'2 years','secondary school, or test from 23','farmst:pt-esac'),
br=(r"practice; \loc{Técnico em Zootecnia}",'1,200 hours','secondary school','farmst:br-senar'),
**{'in':("skill courses; practice",'weeks to years','school, or practice','farmst:in-cer')},
id=("practice; degree in animal science",'practice, or 4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate school, then practice",'3 years','primary school','beek:sa-bee'),
us=("seasons on a bee farm",'3 to 6 months before the first post','none','beek:us-la, beek:us-mn'),
uk=("apprenticeship; short course; hobby",'3 years','a post on a bee farm','beek:uk-app, beek:uk-ncs')),
sel=[("Hardly any school selects future beekeepers. The bees do, and the first winter.",'beek:fr-yield'),
('The British apprenticeship.',"New apprentices are taken when bee farms need them, in one group each spring. Thirty in five years: that is a small door.",'beek:uk-app'),
('Farm schools.',"Courses that include bees are easy to enter. In Coimbra the organic farming course has 36 places and starts with 15 students. In France 132 of 163 applicants for plant production at Angers could have had an offer in 2026.",'farmst:pt-esac, farmst:fr-pa'),
('Brazil.',"Animal science at the São Paulo state university drew 3.1 candidates a place. The free technical courses of the farm training service had 4,338 places open in October 2026, people from the countryside first.",'scist:br-unesp, farmst:br-senarv'),
('The body.',"One condition admits no exception. Whoever reacts badly to stings cannot do this work, and the job offers say so.",'beek:us-fl, beek:us-la'),
('Survival.',"Winter is the examination of every year. On French bee farms with more than 50 hives about three quarters of the colonies went back to work in the spring of 2024.",'beek:fr-yield')],
st=dict(fr=(r"\loc{BPREA} centres for adults",'open entry','farmst:fr-bprea'),
nl=(r'\loc{mbo} colleges, farming','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'\loc{Producción Agroecológica}, middle grade','certificate, or test from 17','mktg:es-eco, farmst:es-tpa'),
pt=('Escola Superior Agrária de Coimbra','36 places, organic farming','farmst:pt-esac'),
br=('Unesp, animal science','48 places, 3.1 candidates a place','scist:br-unesp'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, animal science','300 places','scist:id-ugm'),
sa=('Intermediate and vocational schools','no figure found','beek:sa-bee'),
us=('Bee farms','3 to 6 months of experience asked','beek:us-la, beek:us-mn'),
uk=("Bee Farmers' Association, apprenticeship",'30 trainees in the first five years','beek:uk-app')),
meas="Pay before tax of employees on bee farms or, where no text names them, of farm workers of the same level. Beekeepers on their own account live from the figures in the text. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('What a hive brings.',"In France the average producing hive gave 15.2 kilograms of honey in 2024, after 22.5 the year before. Since 2014 it has swung between 14 and 33.",'beek:fr-yield'),
('What honey brings.',"\\eur{7.80} a kilogram in the drum, \\eur{14.10} in the jar at the farm gate. Sunflower honey in bulk brought \\eur{4.00}, lavender \\eur{8.50}.",'beek:fr-price'),
('A sum.',"400 hives in a year like 2024 give 6,080 kilograms. That is \\eur{47424} in bulk, or \\eur{85728} if every kilogram goes out in a jar. Sugar, lorry, boxes, treatments and jars still have to be paid.",'beek:fr-calc'),
('The big American firm.',"Economists in Illinois worked out a business with 8,500 colonies that travels to the almonds. After running costs \\usd{31} a colony were left, public aid for losses included. After replacing worn-out equipment there was a loss of \\usd{62}. Wages were the largest cost.",'beek:us-op, beek:us-op2'),
('Employees.',"Bee farms in the United States offered from \\usd{15.06} an hour in Florida to \\usd{19.33} in Minnesota for the 2026 season. In Salamanca the farm agreement raises beekeepers to the qualified class after two years of experience: \\eur{17590} a year.",'beek:us-fl, beek:us-mn, farmp:es-sal, farmp:es-salc'),
('The buyers.',"Direct sale is the first outlet of French beekeepers, with 41 per cent of the honey. After a collapse of bulk prices many tried to sell more jars themselves, and jars became a little cheaper.",'beek:fr-price, beek:fr-mkt'),
('Portugal.',"A beekeeping operator is a listed occupation in the agreement for farm and forest contractors, at \\eur{959} a month.",'farmp:pt-anefa, beek:pt-op')],
cond=[('Weight.',"Full boxes, all summer, at knee height. The job offers name loads up to 75 pounds, or 34 kilograms, and truck loading for hours on end.",'beek:us-mn, beek:us-la'),
('Stings.',"Veil, gloves, smoke, slow movements. They help, but stings are part of the work, and nobody with a serious allergy is taken on.",'beek:us-fl, beek:uk-ncs'),
('Season.',"From April to August everything happens at once. In Minnesota a season of 48 hours a week ran from May to October, weekends possible.",'beek:us-mn'),
('On the road.',"Yards lie far apart, because the flowers do. Hives are loaded and unloaded, and in the big American firms trucking comes right after wages as the largest cost.",'beek:us-la, beek:us-op'),
('Alone and outdoors.',"Many days pass between the hives, in heat, wind and rain, without another person in sight. The British careers service names patience and calm under stress among the skills.",'beek:us-fl, beek:uk-ncs'),
('Risks nobody controls.',"Rain in the blossom, mites, sprays on a neighbour's field, and in France the Asian hornet. In American counts losses from pesticides are highest in summer, when the fields around the hives are treated.",'beek:fr-varroa, beek:us-loss'),
('Small scale.',"Three quarters of French honey comes from beekeepers with 50 hives or more. The others, by far the most numerous, do something else for a living.",'beek:fr-n')],
fig2=moves(['Helper for\\\\ a season','Beekeeper on\\\\ a bee farm','Foreman of\\\\ several yards','Own\\\\ bee farm'],['Queen\\\\ breeder','Teacher of\\\\ beekeeping','Honey packer\\\\ or shop','Bee research\\\\ technician']),
fig2led='beek:uk-ncs, beek:uk-app, beek:us-la',fig2cap='Common moves. Dashed: other work with bees and honey.',
lead=[('More hives.',"The usual step is from fifty hives to several hundred, and from one yard to twenty. In France those with more than 400 make 37 per cent of the honey.",'beek:fr-n'),
('Queens.',"Some specialise in breeding and sell queens and young colonies to other beekeepers, who have to replace their losses every year.",'beek:us-la, beek:us-loss'),
('Own brand.',"Honey in jars, beeswax, a label, a stall. The price of a kilogram nearly doubles on the way from the drum to the jar.",'beek:fr-price, beek:uk-ncs'),
('Teaching and research.',"Experienced beekeepers train beginners. With a science degree the way leads to research on crops and pollination.",'beek:uk-ncs'),
('India.',"The state supports the trade with laboratories, training and producer groups. Some 14,859 beekeepers were registered in October 2025, in a country that exports more honey than any other except one.",'beek:in-n')],
rel=[r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): larger animals, fences instead of flight.",r"\textbf{Market gardener} (\cref{ch:market-gardener}): needs the bees and often keeps a few hives.",
r"\textbf{Zoologist} (\cref{ch:zoologist}): studies insects instead of living from them.",r"\textbf{Organic farmer} (this book): plants and animals under one label.",
r"\textbf{Viticulturist} (\cref{ch:viticulturist}): another harvest that hangs on the weather."],
prompt="""A small bee yard at the edge of a lime-tree wood in early summer morning light: a beekeeper of about forty-five, of East African appearance, in a white jacket with the veil thrown back, lifts a wooden frame covered
with bees and holds it against the light; a smoker on the neighbouring hive, plain wooden hives in a row. Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo
or brand.""")
r('fr-mkt','France 2024: after the crisis of bulk sales many beekeepers tried to sell more direct; this rise in supply brought prices in jars down slightly, while bulk prices rose again from a very low level in 2023','text','text','FR-FAM-OBS24')
r('us-op2','The same model: without the federal payments for colony losses the return above cash costs would be negative; labour is the largest expense','text','text','US-FDD-BEE')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
