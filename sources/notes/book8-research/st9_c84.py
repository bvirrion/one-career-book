from h import *
from fin import fin
from uu import U
S='poultry-farmer'; p='poult'
c=C(S,p,'poultry farmer',84,intro="Pay counts from the first paid year on a poultry farm. Most poultry farmers work for themselves: their income is in the text, the table shows employees. Shared rows: `farmp`, `farmst`.\nCodes (not printed): O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6122; SOC 2020 5111, 9111; ROME A1410; CBO 6133.\nNot read: jobs.service.gov.uk (403), farminguk.com (advertisement withdrawn), nationalcareers.service.gov.uk (no page of this name); a farming paper's job profile was read but not used (press, with a named person); agrijob.in not used (an intermediary site).")
s=c.src; r=c.row
s('ES-BOE-POULT2','Spanish State, agreement for poultry farms and farms of other animals, BOE-A-2026-4219',U['pf-boe'])
s('ES-BOE-POULT26','Spanish State, provisional pay tables 2026 for poultry farms, BOE-A-2026-7798',U['pf-tab'])
s('FR-LAV-AVI','L\'Aventure du vivant, job page, poultry keeper',U['lm-agent-delevage-avicole'])
s('US-ERS-BROIL22','Economic Research Service, contract broiler growers and household income, chart of note, September 2022',U['po-ers'])
s('US-ERS-BROIL14','Economic Research Service, financial risks and incomes in contract broiler production, August 2014',U['po-ers2'])
s('UK-GOV-FLU','GOV.UK, bird flu: how to prevent it and stop it spreading, November 2026',U['po-gov'])
r('es-tab','Spain, poultry farms 2026, a year: helper 19,032.65; specialist 19,601.40; skilled poultry worker 20,543.25; foreman 22,932.00','19032.65; 19601.40; 20543.25; 22932.00','EUR a year','ES-BOE-POULT26')
r('es-plus','Spain, the same: 18.73 for a Sunday or public holiday at work','18.73','EUR a day','ES-BOE-POULT26')
r('es-hrs','Spain, the same agreement: 1,780 hours a year; 26 working days of leave, 12 of them in a row between June and September; overtime when disease breaks out, until the work is done; two full sets of work clothes; hatcheries belong to it too','1780; 26; 12','hours; days','ES-BOE-POULT2')
r('es-cat','Spain, the same agreement: foreman directs and watches over the work; the skilled worker does any task of the section; helpers do what takes strength: loading, weighing, cleaning; vacancies go to the grade below, by seniority and a practical test','list','text','ES-BOE-POULT2')
r('fr-job','France, poultry keeper: empties, cleans, disinfects the houses before a new flock, against insects and rats too; spreads straw; sets temperature and ventilation; receives the birds with as little stress as possible; places them at the planned density; feed and water, rations worked out by the technician; height of feeders and drinkers by size; watches behaviour, consumption, air; helps to catch birds or collect eggs','list','text','FR-LAV-AVI')
r('fr-ctx','France, poultry keeper: chickens, ducks, turkeys, guinea fowl, for meat, eggs or breeding; indoors or as free-range farm birds, in huts that are moved from site to site; hours depend on the kind of production and the age of the birds; dealings with the producers\' group, its technician, the slaughterhouse and the catching teams','list','text','FR-LAV-AVI')
r('fr-skill','France, poultry keeper: knows how the birds grow, the signs of disease, how to handle them; above all observes: state of the birds, heating, feed, leaks of water','list','text','FR-LAV-AVI')
r('fr-train','France, poultry keeper: 3 courses, 544 schools; with more technique and management, head of a poultry unit or poultry technician','3; 544','courses; schools','FR-LAV-AVI')
r('us-inc','United States 2020, median household income: contract broiler growers 106,694; all farm households 80,060; all households 67,251; work off the farm included; between the lowest and the highest fifth of growers lie 170,871','106694; 80060; 67251; 170871','USD a year','US-ERS-BROIL22')
r('us-contract','United States: almost all broilers are raised under contract for a chicken company: the farm brings houses, equipment, energy and work; the company brings chicks, feed, transport, vets and advice, and pays a fee; contracts are often short','rule','text','US-ERS-BROIL14')
r('us-tour','United States: the fee depends on a comparison with the other growers delivering in the same week (the tournament method): a premium for lower costs, a deduction for higher ones; 2011: 5.55 cents a pound on average, a tenth of growers above 7.02, a tenth below 4.32','5.55; 7.02; 4.32','cents a pound','US-ERS-BROIL14')
r('us-who','United States 2011, contract broiler growers: average age 55; 4 % under 35; 16 % finished college; half of the household income from other work; a quarter have one or two houses, a third five or more; the houses are usually paid for with a loan','55; 4; 16','years; %','US-ERS-BROIL14')
r('uk-flu','England, November 2026, zone to prevent bird flu: keepers of 50 or more birds must keep them indoors; clean clothes and boots, or a foot dip, at every bird house; every keeper registers within a month; daily records of deaths, movements, feed and water consumption, eggs; more than 500 birds: the farm is divided into three areas; poultry cannot be vaccinated against bird flu','50; 500; 3','birds; areas','UK-GOV-FLU')
r('uk-hum','England: bird flu mainly affects birds, on very rare occasions people','rule','text','UK-GOV-FLU')
four(c,'fr',(12.57,12.84,13.37,14.79),'hour',1820,2026,'EEEE',('farmp:fr-pay farmp:fr-steps',)*4,'Farm agreement of July 2026, 35 hours a week; it grades each post by points, none for poultry read.',('step 3 assumed','step 4 assumed','step 5 assumed','step 7, head of a unit, assumed'),desc=('step 3 of the farm agreement (farmp:fr-pay), assumed as for a dairy worker','step 4, assumed','step 5, assumed','step 7, assumed for the head of a poultry unit'),src='FR-IDCC7024-11',unit='EUR an hour')
four(c,'nl',(2431.56,(2585.90,2674.20),2852.70,3150.50),'month',12,2026,'AAAA','farmp:nl-pd farmp:nl-pdf','Agreement for livestock farms, assistant stockperson II, after ten years stockperson II, 38 hours a week.')
four(c,'es',(19032.65,19601.40,20543.25,22932),'year','',2026,'AAAE','poult:es-tab','National agreement for poultry farms, provisional table of 2026: helper, specialist, skilled poultry worker, foreman.',('','','','foreman assumed'),desc=('','','','foreman of the agreement for poultry farms (poult:es-tab), assumed'),src='ES-BOE-POULT26',unit='EUR a year')
four(c,'pt',(920,920,929.50,939),'month',14,2026,'AAAA','farmp:pt-al','Agreement of the farmers of Baixo Alentejo, which names the poultry worker; 9.50 more after each five years.')
four(c,'br',(1842,1842,(1842,2972),2972),'month',13,2026,'SSEE',('farmp:br-sc','farmp:br-sc','farmp:br-sc farmp:br-cna','farmp:br-cna'),'Regional minimum of Santa Catarina for farming and livestock; then the mean of employees in agribusiness.',('','','minimum to mean of employees in agribusiness','mean of employees in agribusiness assumed'),desc=('','','from the regional minimum (farmp:br-sc) to the mean of employees in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna), assumed'),src='BR-SC-PISO',unit='BRL a month')
four(c,'in',((12636,13962),(12896,15262),(13988,16562),(15262,18330)),'month',12,2026,'SEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the national sphere, 26 days a month, by class of skill.',('','semi-skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('','semi-skilled class of the farm minimum (farmp:in-month), assumed','skilled class, assumed','highly skilled class, assumed'),src='MW-IN-SGC',unit='INR a month')
q=[round(3487636.85*x) for x in (1.0315,1.0640,1.1677)]
four(c,'id',(3487636.85,)+tuple(q),'month',12,2026,'SEEE',('farmp:id-leb',)+('farmp:id-leb indpay:id-sen',)*3,'Legal minimum of the district of Lebak for poultry farms; it holds for the first year.',('',)+('minimum of Lebak with the seniority of the civil service',)*3,desc=('',)+('sector minimum of Lebak for poultry farms (farmp:id-leb) times the seniority growth of the civil service',)*3,src='ID-BANTEN-704',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),(3560,3890),(4280,5100)),'month',12,2026,'SSSS','farmp:sa-ordp farmp:sa-ord','Pay table of government wage earners, which names keepers of animals; Saudi nationals only.')
four(c,'us',((27360,31020),(31020,36670),(36670,45700),45700),'year','',2025,'EEEE',('farmp:us-anim',)*4,'National pay survey of farm animal workers, May 2025.',('lowest tenth to lower quarter','lower quarter to median','median to upper quarter','upper quarter assumed'),desc=('10th to 25th percentile of farm animal workers (farmp:us-anim), assumed','25th percentile to median','median to 75th percentile','75th percentile'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(12.71,13.48,14.79,16.23),'hour',2028,2026,'SEEE',('farmp:uk-wal',)*4,'Legal farm wages of Wales by grade, 39 hours a week.',('','grade C assumed','grade D assumed','grade E, manager, assumed'),desc=('','grade C of the Welsh farm wages (farmp:uk-wal), assumed','grade D, assumed','grade E, manager of a unit, assumed'),src='UK-WAL-AG',unit='GBP an hour')
d=dict(slug=S,title='Poultry farmer',no=84,prefix=p,codes='O*NET-SOC 45-2093.00, 11-9013.00; ISCO-08 6122; SOC 2020 5111, 9111; ROME A1410; CBO 6133',art='a poultry farmer',plural='poultry farmers',
img='poultry-farmer-house',cap='A quiet walk through the house, along the wall and back.',
glance=[('The job','Raises chickens, turkeys, ducks or guinea fowl for eggs, meat or breeding.','poult:fr-ctx'),
('Route in','Farm school or practice as a helper in the poultry houses.','poult:fr-train, poult:es-cat'),
('Licence','None for the job; birds have to be registered in England.','poult:uk-flu'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10.',''),
('Hours','1,780 a year in the Spanish agreement; birds are fed on Sundays too.','poult:es-hrs, poult:es-plus'),
('Status','Self-employed on their own farm, often tied to one company by contract, or employed.','poult:us-contract, poult:fr-ctx')],
job=[("The birds of one house are of one age. They arrive together, grow together and leave together, and what goes wrong in the house goes wrong for all of them at once.",'poult:fr-job, poult:fr-ctx'),
('Before the birds.',"The empty house is cleaned, disinfected and cleared of insects and rats. Then fresh straw, feeders, drinkers, heating.",'poult:fr-job'),
('The first days.',"The house has to be at the right temperature when the chicks come in. They are put down with as little stress as possible, at the planned density, and watched more closely than later.",'poult:fr-job'),
('The round.',"Walk slowly. Listen. Are the birds spread evenly, or do they huddle in a corner? Do they drink as much as yesterday? Is there a wet patch under a pipe?",'poult:fr-job, poult:fr-skill'),
('Feed and water.',"The mixture changes with age, and the feeders are raised as the birds grow. A technician works out the ration.",'poult:fr-job'),
('Eggs.',"On laying farms eggs are collected every day. Farms with breeding birds send theirs to a hatchery, where the chicks for other farms come out.",'poult:fr-job, poult:es-hrs, poult:uk-flu'),
('Catching.',"When the birds have reached their weight, a team comes to catch them and a lorry takes them to the slaughterhouse. Dates are settled with the producers' group and the slaughterhouse.",'poult:fr-ctx, poult:fr-job'),
('Free range.',"Farm chickens live outside for part of their lives. On some French farms their huts are moved from one meadow to another.",'poult:fr-ctx, poult:fr-job'),
('Numbers.',"How many died, how much they ate and drank, how many eggs. England asks for these records every day.",'poult:uk-flu'),
('Disease.',"Bird flu comes with wild ducks and gulls, or on a boot. In November 2026 whoever kept 50 birds or more in England had to keep them indoors.",'poult:uk-flu, poult:uk-wild'),
('The contract.',"Almost every American broiler is raised for a chicken company. It owns the chicks and sends the feed; the farmer owns the houses and the debt.",'poult:us-contract, poult:us-who'),
('Who carries which risk.',"The price of feed and of meat is the company's risk. Dead or slow-growing birds are the grower's, and so is the risk that no new contract follows.",'poult:us-contract, poult:us-tour, poult:us-risk'),
('No vaccine.',"Poultry in England cannot be vaccinated against bird flu. Clean boots, nets, closed feed stores and distance from ponds have to do.",'poult:uk-flu, poult:uk-wild'),
('Not only chickens.',"Ducks, turkeys and guinea fowl each have their own needs. Ducks have to be kept away from hens, because they can carry bird flu without looking ill.",'poult:fr-ctx, poult:uk-wild')],
people='34/72/52, 50/88/70, 24/62/42, 32/72/52, 22/60/40',reason=(95,13,98,12),why='practical work with climate technology, records and a tight cost calculation; close to the livestock and dairy farmers',
day=[('5.40.',"House three. Light at a third. Eighteen thousand soft noises.",'poult:fr-job'),
('6.10.',"Round. Drinkers, line two: drip. A turn of the spanner. Straw under it wet, out.",'poult:fr-skill'),
('7.30.',"Boots off, boots on. Foot dip. House four has its own overalls, a size too small.",'poult:uk-wild'),
('8.15.',"Sheet on the door: dead, 6. Water, up a little. Feed, as planned. Six is all right.",'poult:uk-flu'),
('10.00.',"Feed lorry. The driver stays behind the line. ``Hot today.'' ``Not yet.''",'poult:uk-flu'),
('13.00.',"House one is empty. High-pressure cleaner, four hours, dust in the ears.",'poult:fr-job'),
('17.20.',"The technician calls. Weight on day 24? Forty grams above the curve.",'poult:fr-ctx'),
('22.45.',"The fan alarm. Out in pyjamas. A fuse. Then the fan starts, and eighteen thousand birds go back to sleep.",'poult:fr-skill')],
routes=[("The trade is learned in the poultry house. A school course gives a start, and in France a farm diploma opens the way to the start-up grant.",'poult:es-cat, farmst:fr-dja'),
('Farm school.',"In France three courses, taught at 544 schools, lead to the post of poultry keeper.",'poult:fr-train'),
('Spain.',"The certificate in farm production takes 2,000 hours and names poultry farmers among its trades. It is open to people with lower secondary school, or from the age of 17 with an entrance test.",'farmst:es-tpa'),
('Apprenticeship.',"General farm worker with the livestock option, in England: 18 months.",'farmst:uk-gfw'),
('From helper upwards.',"The Spanish agreement has four grades, from helper to foreman. A vacancy goes to somebody from the grade below, by years of service and a practical test.",'poult:es-cat'),
('Brazil.',"The farmers' training service offers a free technical course in animal production, 1,200 hours, at a centre or at a distance.",'farmst:br-senar'),
('A farm of one\'s own.',"Young farmers in eastern France can apply for a start-up grant between 20 and 40. They need a farm diploma and a business plan.",'farmst:fr-dja'),
('Taking over.',"Houses are built with borrowed money. In the United States the average contract grower was 55, and only 4 per cent were younger than 35.",'poult:us-who'),
('What counts most.',"The eye. A good keeper sees from the door that something is wrong with the heating, the feed or the birds.",'poult:fr-skill')],
fig1=routes(['Secondary\\\\ school','Farm school or\\\\ apprenticeship','Helper','Skilled\\\\ worker','Head of a\\\\ unit','Foreman','Own poultry\\\\ farm']),
fig1led='poult:es-cat, poult:fr-train, farmst:uk-gfw',fig1cap='Usual routes into poultry farming.',
rt=dict(fr=("farm-school certificate or vocational baccalaureate",'2 to 3 years','lower secondary school','poult:fr-train, farmst:fr-len'),
nl=("vocational training in livestock farming",'2 to 4 years','lower secondary school','farmp:nl-pdf'),
es=("certificate in farm production",'2,000 hours','lower secondary school, or a test at 17','farmst:es-tpa'),
pt=("practice; farm school",'up to 3 years','compulsory school','farmp:pt-al'),
br=("free technical course in animal production",'1,200 hours','secondary school','farmst:br-senar'),
**{'in':("practice; short course; degree in animal science",'months to 4 years','none to science subjects','farmst:in-icar')},
id=("practice on the farm",'learned at work','none','farmp:id-leb'),
sa=("practice; primary school counts towards a higher class",'learned at work','none','farmp:sa-ord'),
us=("practice; many growers have a high-school diploma",'learned at work','none','poult:us-who'),
uk=("apprenticeship general farm worker, livestock",'18 months','none','farmst:uk-gfw')),
sel=[("The French livestock diploma after secondary school had 32 places at each of the schools below in 2026. Many apply, most of those ranked could come, and few do.",'farmst:fr-ek, farmst:fr-er'),
('Plouisy.',"In Brittany, a region of livestock: 332 applied, all 267 who were ranked could have had an offer, 19 came.",'farmst:fr-ek'),
('Le Robillard.',"In Normandy: 368 applied, 193 could have had an offer, 33 came.",'farmst:fr-er'),
('Jobs as a helper.',"In the Spanish agreement helpers do the loading, weighing and cleaning, and no more than 60 in 100 workers may be helpers.",'poult:es-cat, poult:es-help'),
('Moving up.',"Vacancies for skilled workers are filled after a practical test. Diplomas are not mentioned.",'poult:es-cat'),
('Growers.',"Of the American contract growers 16 per cent had finished college. What the chicken company needs is a farm with the right houses.",'poult:us-who, poult:us-contract')],
st=dict(fr=('Farm schools','544 schools for 3 courses','poult:fr-train'),
nl=('Farm schools','--','farmp:nl-pdf'),
es=('Farm schools','--','farmst:es-tpa'),
pt=('Farm schools','--','farmp:pt-al'),
br=("Farmers' training service (Senar)",'4,338 places in 20 states, all courses','farmst:br-senarv'),
**{'in':('Farm and veterinary universities','6,002 places in the national test','farmst:in-icar')},
id=('Farms','--','farmp:id-leb'),
sa=('Farms','--','farmp:sa-ord'),
us=('Farms','--','poult:us-who'),
uk=('Farm colleges and employers','--','farmst:uk-gfw')),
meas="Pay before tax of employees on poultry farms. Self-employed farmers live on what is left of the sales or of the contract fee; their income is in the text. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Contract growers.',"The middle household of an American broiler grower had \\usd{106694} in 2020, with work outside the farm included. Between the lowest and the highest fifth lay \\usd{170871}, far more than among other farmers.",'poult:us-inc'),
('A contest.',"The fee depends on the neighbours. Whoever delivers more weight for less feed than the others of that week gets a premium, and the premium of one is the deduction of another.",'poult:us-tour'),
('Eggs in 2026.',"Dutch egg farms are expected to earn \\eur{623000} for each full-time family worker, more than any other kind of farm in the country. Pig farms make a loss in the same year.",'farmp:nl-inc'),
('England.',"Poultry farms made \\gbp{302000} on average in 2025/26. That is the income of the business, before any wage for the farmer.",'farmp:uk-fbi'),
('France.',"\\eur{43100} for each full-time farmer in 2024, before social contributions; the mean of all farms was \\eur{29400}.",'farmp:fr-rica'),
('Employees.',"Spain is the only country of the ten with an agreement for poultry farms that we have read. It goes from \\eur{19032.65} for a helper to \\eur{22932} for a foreman, and a Sunday brings \\eur{18.73} more.",'poult:es-tab, poult:es-plus'),
('Indonesia.',"The district of Lebak has a minimum of its own for poultry farms and palm-oil plantations, \\idr{3487636.85} a month.",'farmp:id-leb'),
('The Netherlands.',"The agreement for livestock farms has a ladder from assistant to all-round stockperson. An assistant of the second group begins at \\eur{2431.56} a month and reaches \\eur{2852.70} in the sixth year.",'farmp:nl-pd, farmp:nl-pdf'),
('The weak cells.',"In India, France and the United States the figures are those of farm work in general.",'farmp:in-month, farmp:fr-steps, farmp:us-anim')],
cond=[('The air.',"Most of the work is done inside, at the temperature the birds need. Cleaning means straw, dust and disinfectant.",'poult:fr-job'),
('No calm week.',"The hours follow the age of the flock. Cleaning, arrival and catching are the heavy days.",'poult:fr-ctx, poult:fr-job'),
('Alarms.',"When heating or fans stop, the farmer has to be there, whatever the hour.",'poult:fr-skill'),
('When disease comes.',"The Spanish agreement lifts the usual limits then: work goes on until the job is done, and the extra hours are paid.",'poult:es-hrs'),
('Clean lines.',"English farms with more than 500 birds are divided into three areas, for the birds, for the work and for private life. Visitors stay out.",'poult:uk-flu, poult:uk-three'),
('Clothes.',"In Spain the employer gives two sets of overalls, shirt, cap and shoes, and a warm jacket for the cold store.",'poult:es-hrs, poult:es-help'),
('Leave.',"26 working days there, twelve of them in one piece in summer. The self-employed have no such rule: three French farmers in four had worked on at least one Sunday in the last four weeks.",'poult:es-hrs, farmst:fr-hrs'),
('Health.',"Bird flu passes to people only on very rare occasions. Salmonella is another infection that farm animals can pass on.",'poult:uk-hum, farmst:uk-zoo')],
fig2=moves(['Helper or\\\\ keeper','Skilled\\\\ worker','Head of a\\\\ poultry unit','Own farm or\\\\ several units'],['Poultry\\\\ technician','Hatchery','Feed\\\\ trade','Other\\\\ livestock']),
fig2led='poult:fr-train, poult:es-cat, poult:es-hrs',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Head of a unit.',"With more technical knowledge and some management, a keeper takes charge of the houses and the staff.",'poult:fr-train'),
('Technician.',"Producers' groups send technicians from farm to farm. They work out rations and look at the figures with the farmer.",'poult:fr-train, poult:fr-ctx'),
('More houses.',"A contract farm grows by building. A quarter of American growers have one or two houses, a third have five or more; those with few earn most of their living elsewhere.",'poult:us-who, poult:us-off'),
('Hatchery.',"Incubators, sorting, chicks sent out by the crate: a neighbouring trade with the same agreement in Spain.",'poult:es-hrs'),
('Foreman.',"In the Spanish agreement the foreman directs the work of the others and answers for how it is done.",'poult:es-cat')],
rel=[r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): fewer animals, longer lives.",r"\textbf{Dairy farmer} (\cref{ch:dairy-farmer}): the same daily rhythm with cows.",
r"\textbf{Farm manager} (\cref{ch:farm-manager}): runs the farm of somebody else.",r"\textbf{Animal scientist} (\cref{ch:animal-scientist}): works out the feed.",
r"\textbf{Fish farmer} (\cref{ch:fish-farmer}): a flock under water."],
prompt="""A poultry farmer of about thirty-five, of Southeast Asian appearance, a man in clean plain overalls, a dust mask pulled down under his chin and rubber boots, crouches in a bright, well-kept poultry house among young white chickens on fresh straw and looks closely at a drinking line, feeders hanging in long rows behind him.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('uk-wild','England: bird flu is carried by wild birds, above all ducks, geese, swans and gulls, by droppings, boots, clothes, vehicles; ducks and geese do not always show signs, so they are kept apart from other birds; dedicated clothing for each house, or a foot dip','rule','text','UK-GOV-FLU')
r('uk-three','England, more than 500 birds: three areas: live birds, private use, restricted access','3','areas','UK-GOV-FLU')
r('es-help','Spain, the same agreement: at most 60 % of the manual workers may be helpers; the clothes are overalls, shirt, cap or headscarf, shoes, and a warm garment for cold rooms','60','%','ES-BOE-POULT2')
r('us-off','United States 2011: growers with one or two houses get 80 % of their income from work off the farm; with five or more, over 60 % comes from the farm','80; 60','%','US-ERS-BROIL14')
r('us-risk','United States: feed and marketing are the company\'s affair, so price risks for feed and chicken meat are borne by the company; contracts give only limited commitments for new flocks; effective growers keep feed and water easy to reach and manage temperature and humidity','rule','text','US-ERS-BROIL14')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
