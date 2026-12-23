from h import *
from fin import fin
S='horticulturist'; p='horti'
c=C(S,p,'horticulturist',78,intro="Pay counts from the first paid year in a nursery, a greenhouse or a plant collection. Shared rows: `farmp`, `farmst`, `scipay`.\nCodes (not printed): O*NET-SOC 45-2092, 19-1013; ISCO-08 6113, 6112; SOC 2020 5112, 1211; ROME A1414; CBO 6130.\nNot read: academictransfer.com (robots.txt bars AI readers), emploi-collectivites.fr (403), drysrhu.ap.gov.in (no connection), kew.org (robots.txt).")
s=c.src; r=c.row
s('UK-RBGE-N','Royal Botanic Garden Edinburgh, horticulturist, nursery, job description, August 2026','https://www.rbge.org.uk/media/lzypiqll/horticulturist-jdps.pdf')
from uu import U
s('UK-RBGE-H','Royal Botanic Garden Edinburgh, horticulturist, herbaceous team, 2026',U['h-rbge3'])
s('UK-RBGE-APP','Royal Botanic Garden Edinburgh, horticultural apprentice at Logan, candidate pack, May 2026',U['h-rbgelog'])
s('UK-RHS-DIP','Royal Horticultural Society, Wisley diploma',U['h-rhs1'])
s('UK-RHS-JOB','Countryside Jobs Service, horticultural student at Wisley, 2026 intake (closed)',U['h-rhs3'])
s('UK-RHS-MH','Royal Horticultural Society, Master of Horticulture',U['h-mhort'])
s('UK-NCS-HW','National Careers Service, horticultural worker',U['ncs-hort'])
s('UK-NCS-HM','National Careers Service, horticultural manager',U['ncs-hortm'])
s('NL-HORTUS25','Hortus Botanicus Amsterdam, collection specialist and botanical gardener, post advertised for February 2025',U['h-hol'])
s('ES-COR-JB26','Córdoba, bulletin of the province no. 117 of 19 June 2026: pay table 2026 of the botanic garden',U['h-cor3'])
s('FR-LAV-AH','L\'Aventure du vivant, job page, horticultural worker',U['lm-agent-horticole'])
s('FR-LAV-CH','L\'Aventure du vivant, job page, head of horticultural crops',U['lm-chef-de-culture-horticole'])
s('IN-NHB23','National Horticulture Board, India, notice for senior horticulture officers, December 2023',U['h-nhb'])
s('IN-UBKV26','Uttar Banga Krishi Viswavidyalaya, admission notice 2026--27',U['h-ubkv'])
s('US-MCP-H','Montgomery Parks (Maryland), horticulturist, December 2026',U['us-mnc'])
s('US-MCP-T','Montgomery Parks (Maryland), horticulture support technician, 2026',U['us-mnc2'])
s('ID-JATENG-UMK26','Government of Central Java, minimum wages 2026 of the province and its districts',U['jt-umk'])
r('uk-nur','Edinburgh, nursery horticulturist: propagation from explants, seed, cuttings; requests from the whole organisation; growing media; potting, watering, feeding; plant records and labels; biological controls and plant protection; biosecurity; students, interns, volunteers; digital systems; two years of practice; wanted: spraying and tractor certificates; 35 hours','list; 2; 35','text; years; hours','UK-RBGE-N')
r('uk-pay','Edinburgh, horticulturist, permanent, 2026: 27,366 a year','27366','GBP a year','UK-RBGE-N; UK-RBGE-H')
r('uk-herb','Edinburgh, herbaceous team, two posts: division, pruning, planting, hedges, turf, labels, irrigation in dry weather; diseased plants are taken out; guidance to volunteers','2','posts','UK-RBGE-H')
r('uk-app','Scotland, horticultural apprentice, Logan Botanic Garden, May 2026: two years full-time; 25,862 a year, 26,406 after six months; attitude counts more than experience; plants of the southern hemisphere in a mild climate; work diary, machines, first aid; no upper age limit','2; 25862; 26406; 6','years; GBP a year; months','UK-RBGE-APP')
r('uk-coll','Edinburgh garden: 72 acres (29 hectares), nearly 60,000 plants; founded in 1670 as a garden of medicinal plants; public glasshouses closed for restoration','72; 60000; 1670','acres; plants; year','UK-RBGE-APP')
r('uk-dip','England, Wisley diploma: two years of work and study with 12 garden teams, levels 3 and 4; entry with a level 2 certificate in horticulture and six months of full-time practice; plant identification tests, journals, reports; certificates for spraying, tractor, hedge trimming; applications for 2027 from 4 January to 1 February','2; 12; 3; 4; 6','years; teams; levels; months','UK-RHS-DIP')
r('uk-dipp','England, student of the Wisley diploma, intake of September 2026: 23,810 a year, 37.5 hours on a rota with weekends','23810; 37.5','GBP a year; hours','UK-RHS-JOB')
r('uk-mh','United Kingdom, Master of Horticulture of the Royal Horticultural Society: an online award of level 6 for people already in the profession','6','level','UK-RHS-MH')
r('uk-ncs','United Kingdom, horticultural worker (also called horticulturist): garden centres, nurseries, commercial greenhouses; 37 to 45 hours with evenings and weekends in turn; college, T level, apprenticeships level 2 and 3 of two to three years, society courses at centres or online','37-45; 2-3','hours; years','UK-NCS-HW')
r('uk-ncsm','United Kingdom, horticultural manager: 28,000 at the start, 42,000 with experience; plans planting, watering and harvest in greenhouses, stock, budgets, prices with wholesalers; next: own nursery, garden design, plant breeding and research, tree growing, writing and broadcasting','28000; 42000','GBP a year','UK-NCS-HM')
r('nl-hor','Netherlands, botanic garden of Amsterdam, 2025: about 65 staff and 80 volunteers, some 4,000 species; collection specialist for beds of 1,500 square metres, to become a garden on biodiversity and climate change; bachelor in a plant subject or the Kew diploma; scale 7, 3,026 to 4,523 a month for 36 hours, later scale 8, up to 4,983; post of 32 hours; chainsaw, aerial platform','65; 80; 4000; 1500; 3026; 4523; 4983; 36; 32','persons; species; m2; EUR a month; hours','NL-HORTUS25')
r('nl-yr','Calculation from farmp:nl-gt, greenhouses, 38 hours x 52 weeks: group G 17.54, after two to three years 18.89 to 19.61, after five 21.16; group H (crop specialist, head grower) at its top 24.86','17.54; 18.89; 19.61; 21.16; 24.86','EUR an hour','NL-HORTUS25')
r('es-cor','Spain, botanic garden of Córdoba, pay 2026, a month: labourer 1,910.11; specialist labourer 1,968.32; gardener second class 2,021.70; first class 2,076.53; foreman 2,131.40; head of unit 2,335.45; 59.85 for a Sunday or holiday, 159.43 a month for transport','1910.11; 1968.32; 2021.70; 2076.53; 2131.40; 2335.45; 59.85; 159.43','EUR a month','ES-COR-JB26')
r('fr-ah','France, horticultural worker: pots plants, bedding, bulbs, cut flowers; fills pots by machine, sows, takes cuttings; spaces plants, shades by moving curtains; takes off buds and side shoots, pinches tips, growth regulators, stakes; drip watering; sorts, labels, packs orders; busiest before holidays','list','text','FR-LAV-AH')
r('fr-ch','France, head of horticultural crops: production plan, daily tasks, supplies; programme of watering and feeding; daily readings of moisture inside and outside; finds insects and diseases, decides on treatment; trains staff; takes part in the choice of species and varieties; heavier work at frost','list','text','FR-LAV-CH')
r('in-nhb','India, National Horticulture Board, senior horticulture officer, 2023: level 6, 35,400 to 1,12,400; 25 posts; up to 30 years of age, with exceptions; bachelor in horticulture or a neighbouring subject, a master preferred; first paper 150 questions in two hours, no marks taken off, about ten candidates for each post go on to a written paper of 100 marks','35400; 112400; 25; 30; 150; 10; 100','INR a month; posts; years; questions; marks','IN-NHB23')
r('in-ubkv','India, West Bengal, horticulture degree 2026--27: four years; general candidates need at least 60 % in the last school examination and 60 % in each of physics, chemistry and biology (or agriculture, horticulture); only those who passed in 2025 or 2026','4; 60; 60','years; %','IN-UBKV26')
r('us-mcp','United States, Montgomery Parks, horticulturist, December 2026: 55,685 to 98,621 a year; designs beds, chooses plants for pollinators and wildlife, soil tests, leads crews, diagnoses pests; bachelor in horticulture and one year, or five years of study and practice together; driving licence; state pesticide licence within twelve months for some posts','55685; 98621; 1; 5; 12','USD a year; years; months','US-MCP-H')
r('us-mcpt','United States, Montgomery Parks, horticulture support technician: 43,756 to 77,497 a year; planting, watering, soil tests, samples of sick plants, records of fertilisers and pesticides','43756; 77497','USD a year','US-MCP-T')
r('us-mcp2','United States, Montgomery Parks: 417 parks, more than 1,000 staff; each planted tree gets two years of care: pruning, water, mulch, a fence against deer','417; 1000; 2','parks; persons; years','US-MCP-H')
r('us-mid','Calculation from horti:us-mcp: middle of the range, (55,685 + 98,621) / 2','77153','USD a year','US-MCP-H')
b=2455038; q=[round(b*x) for x in (1.0315,1.0640,1.1677)]
r('id-won',f'Indonesia, Central Java, minimum wage 2026 of the district of Wonosobo, {b:,}; times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,}' for x in q),f'{b}-{q[2]}','IDR a month','ID-JATENG-UMK26')
four(c,'fr',((24000,25999),(26000,27999),(30000,34999),(35000,39999)),'year','',2023,'EEEE',('scipay:fr-691c','scipay:fr-691c','scipay:fr-471b','scipay:fr-471b'),'Most frequent pay band of 2023: vegetable and flower workers, then production technicians.',('band of workers, 23 to 26 years','band of workers, 27 to 30 years','band of technicians, 23 to 26 years','band of technicians, 35 to 38 years'),desc=('band of workers in vegetables and flowers aged 23 to 26 (scipay:fr-691c)','the same workers aged 27 to 30','band of production technicians in farming aged 23 to 26, the lowest published (scipay:fr-471b)','the same technicians aged 35 to 38'),src='FR-LAV-CH',unit='EUR a year')
four(c,'nl',(17.54,(18.89,19.61),21.16,24.86),'hour',1976,2026,'AAAA','horti:nl-yr farmp:nl-gt farmp:nl-gtf','Greenhouse agreement, group G, 38 hours; after ten years group H, crop specialist.')
four(c,'es',(2021.70,2021.70,2076.53,2131.40),'month',14,2026,'AAAA','horti:es-cor','Botanic garden of Córdoba: gardener of the second class, first class, foreman; 14 payments counted, supplements left out.')
four(c,'pt',(985,985,1065,1065),'month',14,2026,'AAAA','farmp:pt-rib','Farm agreement of Ribatejo: technicians, then graduates; one region.')
four(c,'br',(2607.70,(2714.61,2941.77),3062.39,4387.56),'month',13,2026,'EEEE','farmp:br-tae farmp:br-step','No pay of nurseries found; technical staff of the federal universities.',('class C, step 1, assumed','class C, steps 2 to 4, assumed','class C, step 5, assumed','class D, step 9, assumed'),desc=('class C of the technical staff of federal universities (farmp:br-tae), step 1, assumed for a nursery assistant','class C, steps 2 to 4, assumed','class C, step 5, assumed','class D (technician), step 9, assumed after a move up'),src='ES-COR-JB26',unit='BRL a month')
four(c,'in',(35400,(36500,37600),41100,47600),'month',12,2023,'SSSS','horti:in-nhb scipay:in-l6','National Horticulture Board, senior horticulture officer, level 6, basic pay, one cell a year.')
four(c,'id',(b,)+tuple(q),'month',12,2026,'SEEE',('horti:id-won',)+('horti:id-won indpay:id-sen',)*3,'Legal minimum of the district of Wonosobo, first year of work.',('',)+('minimum of the district times the seniority of the civil service',)*3,desc=('',)+('minimum of the district times the seniority growth of the civil service (horti:id-won)',)*3,src='ID-JATENG-UMK26',unit='IDR a month')
sa(c,'4','for a graduate of a technical course')
four(c,'us',(43756,55685,(55685,77153),(77153,98621)),'year','',2026,'SSEE',('horti:us-mcpt','horti:us-mcp','horti:us-mcp horti:us-mid','horti:us-mcp horti:us-mid'),'One park service in Maryland: technician, then horticulturist.',('','','lower half of the range','upper half of the range'),desc=('','','lower half of the published range (horti:us-mcp, horti:us-mid)','upper half of the published range (horti:us-mcp, horti:us-mid)'),src='US-MCP-H',unit='USD a year')
four(c,'uk',((25862,26406),27366,28000,42000),'year','',2026,'SSGG',('horti:uk-app','horti:uk-pay','horti:uk-ncsm','horti:uk-ncsm'),'Botanic gardens in Scotland; then a horticultural manager at the start and with experience.')
d=dict(slug=S,title='Horticulturist',no=78,prefix=p,codes='O*NET-SOC 45-2092, 19-1013; ISCO-08 6113, 6112; SOC 2020 5112, 1211; ROME A1414; CBO 6130',art='a horticulturist',plural='horticulturists',
img='horticulturist-cuttings',cap='A cutting has no roots yet; it needs moist air until it makes them.',
glance=[('The job','Raises plants from seed and cuttings and grows them under glass or in collections.','horti:uk-nur, horti:fr-ah'),
('Route in','A course or degree in horticulture, with practice beside it.','horti:uk-ncs, horti:in-ubkv'),
('Licence','None for the job; a certificate for spraying in France, a state licence in Maryland for some posts.','farmst:fr-certi, horti:us-mcp'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','35 to 45 a week; weekends in turn, for plants drink on Sundays too.','horti:uk-nur, horti:uk-ncs'),
('Employers','Nurseries, greenhouses, garden centres, botanic gardens, parks.','horti:uk-ncs, horti:us-mcp')],
job=[("A tray of soil, two hundred leaves in rows, and a promise: in six weeks this will be two hundred plants. Horticulturists make plants, by the thousand for sale or one by one for a collection.",'horti:uk-nur, horti:fr-ah'),
('Making new ones.',"Seed is the oldest way. A cutting gives a copy of the mother plant, a clump can be pulled apart, and a piece of tissue in a glass jar can start a whole row.",'horti:uk-nur, horti:fr-ah'),
('Potting.',"A machine fills the pots, hands put in the seedlings. Later they are moved to bigger pots and further apart, so that leaves do not shade each other.",'horti:fr-ah'),
('Climate.',"Under glass the weather is made. Curtains slide over the plants when the sun is too strong, and every day the moisture inside and outside is read off.",'horti:fr-ah, horti:fr-ch'),
('Shaping.',"The tip of a young shoot is pinched off and the plant grows bushy. Side buds are removed so that one flower gets everything.",'horti:fr-ah'),
('Health.',"Insects, fungus, or simply hunger? The grower reads the leaf. Living enemies of the pest are used beside sprays.",'horti:fr-ah, horti:fr-ch, horti:uk-nur'),
('Names.',"In a botanic garden a plant without a label is nearly worthless. Origin, date and place are kept in a database, and the label is checked against it.",'horti:uk-nur, horti:nl-hor'),
('Growing to a date.',"In flower nurseries the year is built backwards from the days on which people give flowers.",'horti:fr-ah'),
('Beds in public parks.',"In Maryland the park horticulturist draws the planting, picks species that feed bees and butterflies, tests the soil and leads the crew that digs.",'horti:us-mcp'),
('Orders.',"When a crop is ready it is sorted, labelled and packed, and the order leaves the same nursery that sowed the seed. In a garden centre the grower also stands behind the counter and advises.",'horti:fr-ah, horti:uk-ncsm'),
('Keeping things clean.',"A sick plant is taken out at once and new arrivals are watched. In a collection from all over the world a single pest could cost what cannot be bought again.",'horti:uk-herb, horti:uk-nur'),
('Showing others.',"Students, volunteers, visitors and customers all ask questions. Answering is part of the post.",'horti:uk-nur, horti:uk-ncsm')],
people='34/70/52, 42/80/62, 28/66/46, 38/78/58, 24/62/42',reason=(99,13,102,12),why='classifying plants and reading early signs; between the gardener and the plant scientist',
day=[('7.00.',"Greenhouse three. Warm, wet, 22 degrees. Glasses fog over at once.",'horti:fr-ch'),
('7.10.',"Readings: moisture inside, moisture outside. One curtain is stuck half open. A stick helps.",'horti:fr-ch, horti:fr-ah'),
('8.00.',"Cuttings. Knife, leaf, powder, soil. Four hundred before the break.",'horti:uk-nur, horti:fr-ah'),
('10.15.',"White dots under a leaf. Hand lens. They have legs.",'horti:fr-ah'),
('10.40.',"A paper tube of tiny wasps, hung between the pots. The smallest colleagues on the site.",'horti:uk-nur'),
('12.00.',"The curator needs forty of a plant that has never flowered here. By spring, please.",'horti:uk-nur'),
('14.00.',"School class. ``Can you eat that one?'' No. Not that one either.",'horti:uk-nur, horti:nl-hor'),
('15.30.',"Labels. Two pots with the same number. Database, date of sowing, a sigh of relief: twins.",'horti:uk-nur')],
routes=[("Some come from a farm college, some from a biology degree, some from a flat full of house plants. All of them learn the craft by doing it again and again.",'horti:uk-ncs, horti:nl-hor'),
('Apprenticeship.',"At Logan, in the mild south-west of Scotland, an apprentice learns for two years among plants of the southern hemisphere. Attitude counts for more than experience, and there is no upper age limit.",'horti:uk-app'),
('The Wisley diploma.',"Two years of paid work in twelve garden teams, with lectures and plant identification tests. A certificate of level 2 and six months of practice come first.",'horti:uk-dip'),
('Courses beside a job.',"Certificates in horticulture can be taken at centres all over Britain or online, and lead up to a master's award of the same society.",'horti:uk-ncs, horti:uk-mh'),
('Degree in India.',"Four years. In West Bengal general candidates need 60 per cent overall and again in physics, chemistry and biology.",'horti:in-ubkv'),
('From botany.',"Amsterdam took biologists too, if they agreed to earn a gardener's diploma in the first year.",'horti:nl-hor'),
('French farm colleges.',"The two-year course in plant production is one way to a greenhouse. The lead grower usually rises from the benches, for the job page expects somebody able to do every task that is handed out.",'farmst:fr-pn, horti:fr-ch2'),
('Direct entry.',"British employers also take people who have done some gardening or worked in a shop, and let them study part-time later.",'horti:uk-dir'),
('What is learned.',"Plant names, propagation, soils and feeding, pests and their enemies, climate under glass, and in the end budgets and staff.",'horti:uk-dip, horti:uk-ncsm')],
fig1=routes(['Compulsory\\\\ school','Apprenticeship','College or\\\\ degree','Practice under\\\\ glass','Horticulturist','Crop or collection\\\\ specialist','Own\\\\ nursery']),
fig1led='horti:uk-ncs, horti:uk-app, horti:uk-ncsm',fig1cap='Usual routes to the greenhouse.',
rt=dict(fr=("farm-college diploma in plant production (\\loc{BTSA})",'2 years','secondary-school diploma','farmst:fr-pn'),
nl=("a gardener's diploma; or a degree and the diploma in the first year",'not fixed','secondary school','horti:nl-hor'),
es=(r"\loc{Técnico en Jardinería y Floristería}",'2,000 hours','lower secondary certificate, or test from 17','gardn:es-tp'),
pt=("two-year higher technical course at a farm college",'2 years','secondary school','farmst:pt-esac'),
br=("free technical course in farming",'2 years','secondary school','farmst:br-senar'),
**{'in':("Bachelor in horticulture",'4 years','science subjects; entrance test','horti:in-ubkv')},
id=("practice on a farm or in a nursery",'on the job','none','horti:id-won'),
sa=("degree or technical course in agriculture",'2 to 4 years','secondary school','scipay:sa-g4'),
us=("Bachelor in horticulture, or five years of study and practice",'4 to 5 years','secondary school','horti:us-mcp'),
uk=("apprenticeship, college, or the Wisley diploma",'2 to 3 years','some GCSEs; level 2 certificate','horti:uk-dip')),
sel=[("A garden centre may take people straight from a hobby or from a shop. A famous garden, or a public post with a title, asks for proof.",'horti:uk-dir, horti:in-nhb'),
('India.',"The National Horticulture Board offered 25 posts in 2023. Stage one is 150 questions in two hours; about ten people for each post are let through to a written paper.",'horti:in-nhb'),
('Age.',"The same notice sets 30 as the upper limit, with exceptions for several groups.",'horti:in-nhb'),
('Antibes.',"The farm college on the French Riviera had 24 places for plant production in 2026 and 73 applicants. Of these 51 could receive an offer, and 10 came.",'farmst:fr-pn'),
('Wisley.',"Applications for the next diploma are open for four weeks in January 2027.",'horti:uk-dip'),
('Edinburgh.',"At least two years with plants for a permanent post in the nursery. A spraying certificate and a tractor certificate are welcome extras.",'horti:uk-nur'),
('Maryland.',"A bachelor's degree and one year of practice, or five years of both together.",'horti:us-mcp')],
st=dict(fr=('Farm college, Antibes, plant production','24 places, 73 applicants','farmst:fr-pn'),
nl=('Botanic garden of Amsterdam','degree or diploma asked','horti:nl-hor'),
es=('Training centres','--','gardn:es-tp'),
pt=('Farm college of Coimbra, organic farming','36 places','farmst:pt-esac'),
br=('Senar centres','places for people from the country','farmst:br-senarv'),
**{'in':('Uttar Banga farm university','60 per cent at school','horti:in-ubkv')},
id=('none found','--','horti:id-won'),
sa=('none found','--','scipay:sa-g4'),
us=('Montgomery Parks, Maryland','degree and 1 year','horti:us-mcp'),
uk=('Wisley diploma','level 2 and 6 months of practice','horti:uk-dip')),
meas="Pay before tax of employees in nurseries, greenhouses, parks and botanic gardens. The Spanish, British and American rows show single employers. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('The Netherlands.',"The greenhouse agreement grades jobs by points. A crop specialist belongs to the highest group with a printed scale, up to \\eur{24.86} an hour.",'horti:nl-yr, farmp:nl-gtf'),
('In a plant collection.',"Amsterdam paid its collection specialist between \\eur{3026} and \\eur{4523} a month in 2025 for a full week of 36 hours.",'horti:nl-hor'),
('Córdoba.',"The botanic garden prints its own table: \\eur{2021.70} a month for a gardener of the second class, \\eur{2335.45} for the head of a unit, and in between \\eur{2131.40} for a foreman.",'horti:es-cor'),
('United Kingdom.',"\\gbp{27366} for the horticulturist in Edinburgh. The student at Wisley had \\gbp{23810}, less than the apprentice at Logan.",'horti:uk-pay, horti:uk-dipp, horti:uk-app'),
('Sundays in Spain.',"The plus of \\eur{59.85} is paid for each Sunday or public holiday worked; transport brings \\eur{159.43} a month more.",'horti:es-cor'),
('Managers.',"The British careers service puts them at \\gbp{28000} at first and \\gbp{42000} later.",'horti:uk-ncsm'),
('United States.',"In Maryland a wide range for one post, from \\usd{55685} to \\usd{98621}. Its technicians begin at \\usd{43756}.",'horti:us-mcp, horti:us-mcpt'),
('India.',"\\inr{35400} a month at the horticulture board, before allowances.",'horti:in-nhb'),
('Weak spots.',"Nurseries in Brazil, Indonesia and Saudi Arabia publish nothing that could be used. Their rows rest on public scales and a legal minimum.",'farmp:br-tae, horti:id-won, scipay:sa-g4')],
cond=[('Warm and damp.',"Most production is under cover, in greenhouses and tunnels; some flowers are cut in the open.",'horti:fr-ah'),
('Seasons.',"The weeks before feast days are the longest. A frost night brings the head grower back to the nursery.",'horti:fr-ah, horti:fr-ch'),
('Records.',"Every batch has its paper: date, origin, feed, treatment. New staff in Edinburgh need to be at ease with computers for that reason.",'horti:uk-nur, horti:us-mcpt'),
('Weekends.',"British nurseries and garden centres work in turns on evenings, Saturdays and Sundays; Wisley students as well.",'horti:uk-ncs, horti:uk-dipp'),
('Body.',"Standing and walking for hours, bending, reaching, loads of up to 22 kilograms.",'horti:us-lift'),
('Substances.',"Sprays and fertilisers are used under rules, and written down each time.",'horti:us-mcpt, horti:uk-nur'),
('Machines above and below.',"A chainsaw and an aerial platform are part of the work in Amsterdam, a tractor may be in Edinburgh.",'horti:nl-hor, horti:uk-nur'),
('Volunteers.',"Amsterdam has more of them, about 80, than employees. Teaching them patiently is written into the post.",'horti:nl-hor'),
('Living heritage.',"Edinburgh keeps nearly 60,000 plants on 29 hectares. The garden began in 1670 with medicinal plants. Those in the famous glasshouses are waiting for the end of a long repair.",'horti:uk-coll'),
('Climate.',"The beds at Amsterdam are being replanted with one question in mind: what will still grow there later?",'horti:nl-hor')],
fig2=moves(['Assistant','Horticulturist','Crop or collection\\\\ specialist','Head grower or\\\\ curator'],['Garden\\\\ design','Plant\\\\ breeding','Garden\\\\ centre','Teaching and\\\\ writing']),
fig2led='horti:uk-ncsm, horti:fr-ch, horti:nl-hor',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('Head grower.',"Draws up the production plan, hands out the day's work, programmes water and feeding, and helps to choose next year's varieties.",'horti:fr-ch'),
('Manager.',"Stock, budgets, seasonal staff and prices with wholesalers. Less soil under the nails.",'horti:uk-ncsm'),
('Collection specialist.',"Responsible for a part of a garden: what is planted, where it came from, what it is used for in teaching and research.",'horti:nl-hor'),
('Public service in India.',"The written paper for a senior officer shows what the post is about: fruit from dry land to cold hills, grafting, greenhouses, storage and export.",'horti:in-syl'),
('One\'s own nursery.',"Often with a speciality: trees, one family of perennials, vegetables under plastic.",'horti:uk-ncsm'),
('Parks.',"In Montgomery County 417 parks need planting plans, and each new tree two years of care.",'horti:us-mcp2'),
('Words and pictures.',"Some leave the greenhouse for garden books, broadcasts or design.",'horti:uk-ncsm')],
rel=[r"\textbf{Gardener and groundskeeper} (\cref{ch:gardener}): looks after what the nursery has raised.",r"\textbf{Market gardener} (\cref{ch:market-gardener}): grows to eat, not to look at.",
r"\textbf{Plant breeder} (\cref{ch:plant-breeder}): makes the new variety that is multiplied here.",r"\textbf{Botanist} (\cref{ch:botanist}): studies the plants of the collection.",
r"\textbf{Greenkeeper} (\cref{ch:greenkeeper}): one crop only, a few millimetres high."],
prompt="""A horticulturist of about forty-five, of South Asian appearance, in a plain dark apron over a checked shirt, stands at a bench in a bright greenhouse and sets a small leaf cutting into a tray of dark soil, rows of small green plants around, soft light through shaded glass.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('fr-ch2','France, head of horticultural crops: must be able to carry out every task handed to the staff; solid knowledge of how plants work, soils and feeding','rule','text','FR-LAV-CH')
r('us-lift','United States, Montgomery Parks, horticulturist: long periods of standing and walking, bending, reaching; often loads under 49 pounds (22.2 kg); extended hours, evenings, weekends','49; 22.2','pounds; kg','US-MCP-H')
r('in-syl','India, National Horticulture Board, syllabus: fruit of the tropics, dry land, subtropics and temperate zones; scion and rootstock; greenhouses and high technology; vegetables of cool and warm seasons; seed; spices; storage, ripening, export; statistics','list','text','IN-NHB23')
r('uk-dir','United Kingdom, horticultural worker: direct application with experience in gardening, horticulture or retail; part-time course or training on the job afterwards','rule','text','UK-NCS-HW')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
