from h import *
from fin import fin
from uu import U
S='farm-manager'; p='farmm'
c=C(S,p,'farm manager',83,intro="Pay counts from the first paid year in charge of a farm for its owner; owners are not in the table. Shared rows: `farmp`, `farmst`, `cropf` (crop farmer), `agadv`, `indpay`.\nCodes (not printed): O*NET-SOC 11-9013.00; ISCO-08 1311; SOC 2020 1211; ROME A1416; CBO 1411-15.\nNot read: hlnsc.ac.uk (403), findajob.dwp.gov.uk (error page), jobs.rothamsted.ac.uk, sruc.ac.uk and youngcapital.nl (posts withdrawn), nationalcareers.service.gov.uk (no page of this name). The page of magnet.me answers 410 but serves the archived post.")
s=c.src; r=c.row
s('FR-LAV-RESP','L\'Aventure du vivant, job page, farm manager of a mixed farm',U['lm-responsable-dexploitation'])
s('FR-LAV-SECOND','L\'Aventure du vivant, job page, deputy manager of a mixed farm',U['lm-second-dexploitation-en-polyculture-elevage'])
s('NL-AGRIF-FARM','Magnet.me, Agrifirm, manager of a research farm for poultry and pigs, June 2026 (archived)',U['fm-nl1'])
s('NL-HERENB','Herenboeren Duinstreek, vacancy, farmer and farm manager, June 2026',U['fm-hb'])
s('US-ONET-9013B','O*NET OnLine, 11-9013.00, farmers, ranchers and other agricultural managers, details',U['on-9013'])
r('fr-job','France, farm manager: comes directly after the owner; decides methods and programme of the work within the rules set by the owner; shares out tasks among permanent and seasonal workers; checks; corrects when crops or animals do badly; supplies, upkeep of machines; records for tracing, hiring papers; technical and economic figures; suppliers, advisers; may buy and sell; has a say, no more, in the choice of products and goals','list','text','FR-LAV-RESP')
r('fr-cond','France, farm manager: often in the field, partly at a desk; the range of the post varies a lot, on some farms only the technical side; must know crops, livestock, all the equipment and computers; leads staff, is available and versatile','list','text','FR-LAV-RESP')
r('fr-next','France, farm manager: may become a partner in the farm or set up alone','rule','text','FR-LAV-RESP')
r('fr-second','France, deputy manager (second d\'exploitation): the same tasks one step below; the job page names 3 courses, taught at 351 schools; for the manager 7 courses at 442','3; 351; 7; 442','courses; schools','FR-LAV-SECOND; FR-LAV-RESP')
r('nl-res','Netherlands, cooperative, manager of a research farm for poultry and pigs, June 2026: 5,200 to 7,000 a month; one to five years of practice; professional degree level, preferably in farming; leads 6 of a team of 8, animal keepers and a deputy; animal trials by the rules; health, welfare; planning; technical installations; a house on the farm is possible, otherwise living nearby because of alarms; weekend alarm duty; year-end bonus 2.5 %, profit share','5200; 7000; 1-5; 6; 8; 2.5','EUR a month; years; persons; %','NL-AGRIF-FARM')
r('nl-hb','Netherlands, farm owned by about 280 households near Alkmaar, June 2026: farmer and manager for 32 to 38 hours; about 20 hectares of vegetables, potatoes, cereals, fruit, herbs, with cows and pigs; a colleague grows the vegetables; volunteers help; vocational training at level 4 at least; paid in group H of the agreement, step by years of experience; 25 farms of this kind','280; 32-38; 20; 25','households; hours; hectares; farms','NL-HERENB')
r('es-sal','Calculation from farmp:es-sal, 15 payments: foreman 1,284.02 x 15; graduates 1,774.74 x 15 and 2,322.08 x 15','19260.30; 26621.10; 34831.20','EUR a year','ES-SALAM-CAMPO')
r('us-tasks','United States, farm managers: decide how much land goes to which crop after looking at the market; negotiate sale, storage and transport; set times for sowing and care; direct breeding; watch over new buildings, fences, drains, wells, roads; inspect and repair; accounts, wages, reports required by law; react to insects, drought, fire','list','text','US-ONET-9013B')
r('us-kinds','United States, the same occupation covers nurseries for plants, fish hatcheries, honeybees and poultry','list','text','US-ONET-9013B')
r('us-num','United States: farmers, ranchers and farm managers, 788,700 at work; about a third of those with a job in the sector itself (33 %)','788700; 33','persons; %','US-ONET-9013B')
r('uk-wal','Calculation from farmp:uk-wal: grade E, manager, 16.23 an hour x 39 hours x 52 weeks','32914.44','GBP a year','UK-WAL-AG')
r('uk-up','Calculation from farmp:uk-ashe: median of farm managers 38,716.70 times the ratio of the 75th percentile to the median among farm workers (36,016.7/29,964 = 1.202)','46537','GBP a year','ONS-ASHE-T14')
r('sa-d','Calculation from indpay:sa-d: 5,150 at the start; 5,640 to 5,885; 6,375; 7,600','5150; 5640; 5885; 6375; 7600','SAR a month','IP-SA-WAGE')
q=[round(3203600*x,-2) for x in (1.0315,1.0640,1.1677)]
four(c,'fr',(15.79,15.79,17.07,18.87),'hour',1820,2026,'AAEE',('farmp:fr-pay farmp:fr-guide','farmp:fr-pay farmp:fr-guide','farmp:fr-pay farmp:fr-steps','farmp:fr-pay farmp:fr-steps'),'Farm agreement of July 2026, 35 hours a week; its guide places the head of an orchard on step 8.',('','','step 9 assumed','step 10 assumed'),desc=('','','step 9 of the farm agreement (farmp:fr-pay), assumed','step 10 of the farm agreement, assumed'),src='FR-IDCC7024-11',unit='EUR an hour')
four(c,'nl',(3096.07,(3362.20,3496.10),5200,7000),'month',12,2026,'AASE',('farmp:nl-ot farmp:nl-otf farmm:nl-hb','farmp:nl-ot farmp:nl-otf farmm:nl-hb','farmm:nl-res','farmm:nl-res'),'Agreement for open cultivation, group H, head of a farm; then a research farm for poultry and pigs.',('','','','top of the published range assumed'),desc=('','','','top of the published range (farmm:nl-res), assumed after ten years'),src='NL-AGRIF-FARM',unit='EUR a month')
four(c,'es',(19260.30,19260.30,26621.10,34831.20),'year','',2026,'AAEE','farmm:es-sal farmp:es-sal','Farm agreement of Salamanca: foreman, then the two classes of graduates.',('','','shorter degree assumed','long degree assumed'),desc=('','','class of graduates with a shorter degree (farmm:es-sal), assumed for a manager','class of graduates with a long degree, assumed'),src='ES-SALAM-CAMPO',unit='EUR a year')
four(c,'pt',(1023,1023,1086.50,1096),'month',14,2026,'AAEE','farmp:pt-al','Agreement of the farmers of Baixo Alentejo: farm supervisor, then a graduate.',('','','graduate with one supplement assumed','graduate with two supplements assumed'),desc=('','','class of graduates of the agreement (farmp:pt-al) with one supplement of 9.50, assumed','class of graduates with two supplements, assumed'),src='PT-BTE26',unit='EUR a month')
four(c,'br',(3181.39,(3447.61,3588.97),3889.29,8502),'month',13,2026,'EEEE',('farmp:br-tae',)*3+('farmp:br-cna',),'No pay of farm managers published; farm technicians of the federal universities, then the mean of employers in agribusiness.',('farm technician, step 1, assumed','farm technician, steps 3 and 4, assumed','farm technician, step 6, assumed','mean of employers in agribusiness assumed'),desc=('farm technician of a federal university, class D, step 1 (farmp:br-tae), assumed','class D, steps 3 and 4, assumed','class D, step 6, assumed','mean income of employers in agribusiness (farmp:br-cna), assumed'),src='BR-UFFS-TAE',unit='BRL a month')
four(c,'in',(35400,(36500,37600),41100,47600),'month',12,2026,'SSSS','farmp:in-kvk scipay:in-l6','Farm manager of a farm science centre, level 6, basic pay, one cell a year.')
four(c,'id',(3203600,)+tuple(q),'month',12,2024,'EEEE',('agadv:id-ix',)+('agadv:id-yr indpay:id-sen',)*3,'No pay of farm managers published; contract staff of the state, class for a degree.',('class IX assumed',)+('class IX with the seniority of the civil service',)*3,desc=('class IX of contract staff (agadv:id-ix), assumed',)+('the same times the seniority growth of the civil service (agadv:id-yr)',)*3,src='ID-INFRA-PPPK',unit='IDR a month')
four(c,'sa',(5150,(5640,5885),6375,7600),'month',12,2026,'EEEE','farmm:sa-d indpay:sa-d','No pay of farm managers published; government wage earners, highest class.','class D assumed',desc='class D of government wage earners (farmm:sa-d), assumed',src='IP-SA-WAGE',unit='SAR a month')
four(c,'us',((46670,54320),(59320,66300),89900,118860),'year','',2025,'EEEE',('farmp:us-w1',)*4,'National pay survey of May 2025: supervisors of farm workers, then farm managers.',('lower quarter of supervisors to lowest tenth of managers','median of supervisors to lower quarter of managers','median of managers','upper quarter of managers'),desc=('25th percentile of supervisors to 10th percentile of farm managers (farmp:us-w1)','median of supervisors to 25th percentile of managers','median of farm managers','75th percentile of farm managers'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(32914.44,32914.44,38716.70,46537),'year','',2026,'SSEE',('farmm:uk-wal farmp:uk-wal','farmm:uk-wal farmp:uk-wal','farmp:uk-ashe','farmm:uk-up'),'Legal farm wage of Wales, manager, 39 hours a week; then the national earnings survey of 2025.',('','','median of farm managers','median grown like the upper quarter of farm workers'),desc=('','','median of managers in farming and horticulture (farmp:uk-ashe)','median times the ratio of 75th percentile to median among farm workers (farmm:uk-up)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Farm manager',no=83,prefix=p,codes='O*NET-SOC 11-9013.00; ISCO-08 1311; SOC 2020 1211; ROME A1416; CBO 1411-15',art='a farm manager',plural='farm managers',
img='farm-manager-yard',cap='The day is shared out before the engines start.',
glance=[('The job','Runs a farm for its owner: work plan, staff, animals, crops, accounts.','farmm:fr-job'),
('Route in','Farm college or degree, and several years on farms.','farmm:nl-res, farmm:fr-second'),
('Licence','None; a certificate for work with pesticides.','farmst:fr-certi, farmst:us-pest'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Full-time, with alarm duty at night and at weekends where there are animals.','farmm:nl-res, farmm:nl-hb'),
('Employers','Farm owners, estates, cooperatives, research and teaching farms.','farmm:fr-job, farmm:nl-res, farmp:in-kvk')],
job=[("The land belongs to somebody else: a family, a company, a university, a group of households. The farm manager runs it for them, with their money and their staff, and explains the result at the end of the year.",'farmm:fr-job, farmm:nl-hb, farmp:in-kvk'),
('The plan.',"What is sown where, when the harvest starts, which animals are kept for breeding. The manager looks at the market first, then at the soil.",'farmm:us-tasks'),
('The people.',"Permanent workers and seasonal ones get their tasks in the morning. The manager checks the work, and changes the instructions when a field or a herd does worse than it should.",'farmm:fr-job'),
('Buying and selling.',"Seed, feed, spare parts. Grain and animals go the other way, and the price is negotiated together with storage and transport.",'farmm:fr-job, farmm:us-tasks'),
('Machines and buildings.',"Everything is inspected and repaired in time. When a barn, a drain or a road is built, the manager watches the builders.",'farmm:us-tasks'),
('Paper.',"Which field was treated with what, who was hired and when, where each animal went. The law wants it, and so do the buyers.",'farmm:fr-job, farmm:us-tasks'),
('Figures.',"Cost per hectare, litres per cow. The manager compares them with last year's and looks for the reason.",'farmm:fr-job'),
('When something happens.',"Insects, drought, fire, a pump that stops on a Sunday. Somebody has to decide at once with what is there.",'farmm:us-tasks, farmm:nl-res'),
('Where the owner decides.',"The large choices stay with the owner. In France the manager gives an opinion on what to grow and which goals to set; on some farms the post is purely technical.",'farmm:fr-job, farmm:fr-cond'),
('A farm for research.',"On a Dutch test farm for poultry and pigs the manager leads six people and sees that trials with animals keep to the rules.",'farmm:nl-res'),
('A farm with 280 owners.',"On 20 hectares near Alkmaar two farmers grow vegetables, potatoes, cereals and fruit and keep cows and pigs, all for the households that own the place. One of the two is the manager, and is mainly out on the land and with the animals.",'farmm:nl-hb'),
('The deputy.',"Larger French farms have a second in command, with the same list of tasks. The post comes with its own courses.",'farmm:fr-second'),
('Not always fields.',"Plant nurseries, fish hatcheries and beehives have managers too.",'farmm:us-kinds')],
people='40/78/60, 48/86/68, 32/72/52, 34/72/54, 20/56/36',reason=(100,13,102,12),why='planning, accounts and staff beside practical farming; above the farm worker, near the agricultural adviser',
day=[('5.50.',"Phone. Barn two, temperature alarm. Slippers, then boots.",'farmm:nl-res'),
('6.40.',"A fan with a feather in it. One feather.",'farmm:nl-res'),
('7.15.',"Yard. Five people, seven jobs. The new one gets the easy tractor and the difficult gate.",'farmm:fr-job'),
('9.00.',"Rapeseed, east side. Beetles. More than last week, fewer than feared. No spraying today.",'farmm:us-tasks, farmm:fr-job'),
('11.00.',"Grain buyer on the line. Pause. Longer pause. The price moves by four.",'farmm:us-tasks'),
('13.30.',"Office. Hiring papers for two pickers, a form about slurry, a form about the form.",'farmm:fr-job'),
('15.45.',"The owner comes by, in clean shoes. ``How are we doing?'' There is a folder for that.",'farmm:fr-job'),
('18.20.',"Last round. Fuel tank, gate, calves. The phone goes on the bedside table, loud.",'farmm:nl-res')],
routes=[("Two things have to come together, a training in farming and years of doing it. The posts read for this chapter ask for both, or for a clear start in both.",'farmm:nl-res, farmst:uk-ncsfw3'),
('Farm college.',"France counts seven courses that lead to the post, taught at 442 schools. Three of them, at 351 schools, prepare for deputy manager, one step below.",'farmm:fr-second'),
('Degree.',"India's farm science centres hire managers with a degree in agriculture. In the United States most farm managers of today are expected to have a bachelor's degree, though not all.",'farmp:in-kvk, cropf:us-deg'),
('From worker to manager.',"In England a farm worker can become supervisor and then assistant manager. That often means changing farms.",'farmst:uk-ncsfw3'),
('Assistant first.',"There is an English apprenticeship at level 4 for assistant farm managers.",'farmst:uk-ncsfr'),
('Learning to lead.',"The Dutch research farm takes people who have led a team, or who want to learn it. Practice with poultry or pigs counts for more.",'farmm:nl-res'),
('Practice alone.',"Of all who manage a farm in the European Union, owners included, 71 per cent have learned it only by doing. Fewer than one in ten have a full agricultural training.",'farmst:eu-train'),
('Certificates.',"Pesticides need one, in Europe as in the United States. First aid and safety are welcome.",'farmst:fr-certi, farmst:us-pest, farmm:nl-hb2'),
('Other skills.',"Computers for the figures, a knowledge of all the machines, and a hand for small repairs, from carpentry to welding and wiring.",'farmm:fr-cond, farmm:nl-hb2')],
fig1=routes(['Secondary\\\\ school','Farm college\\\\ or degree','Farm\\\\ worker','Assistant\\\\ manager','Farm\\\\ manager','Several\\\\ farms','Own farm or\\\\ partner']),
fig1led='farmst:uk-ncsfw3, farmst:uk-ncsfr, farmm:fr-next',fig1cap='Usual routes to managing a farm.',
rt=dict(fr=("farm-college diploma or professional bachelor's degree",'2 to 3 years','secondary-school diploma','farmm:fr-second'),
nl=("vocational training at level 4 or professional degree",'3 to 4 years','secondary school','farmm:nl-hb, farmm:nl-res'),
es=("higher technical diploma or degree in agricultural engineering",'2 to 4 years','secondary school','farmp:es-sal'),
pt=("higher technical course or degree",'2 to 3 years','secondary school','farmst:pt-esac'),
br=("farm technician's course or degree in agronomy",'2 to 5 years','secondary school','farmp:br-ufv'),
**{'in':("degree in agriculture",'4 years','science subjects; entrance test','farmp:in-kvk')},
id=("degree in agriculture or animal husbandry",'4 years','secondary school','agadv:id-ix'),
sa=("diploma or degree in agriculture",'2 to 4 years','secondary school','indpay:sa-d'),
us=("Bachelor's degree in farm management",'4 years','secondary school','cropf:us-deg'),
uk=("farm college, degree or apprenticeship",'2 to 4 years','GCSEs or A levels','farmst:uk-ncsfr')),
sel=[("Owners look for somebody who can organise, lead people and repair a pump. Practice on a similar farm is asked for more often than a mark.",'farmm:fr-cond, farmm:nl-hb2'),
('Near Alkmaar.',"The households wanted a farmer who can also work with a large group of volunteers. A network of neighbours, contractors and mechanics was a plus.",'farmm:nl-hb, farmm:nl-hb2'),
('Research farm.',"One to five years of practice, a professional degree or the same level, Dutch and English. And a home nearby, for the alarms.",'farmm:nl-res'),
('Kashmir.',"The public farm science centres fill the post by competition, with a degree in agriculture as the condition.",'farmp:in-kvk'),
('France.',"Versatile and available: these are the two words of the job page.",'farmm:fr-cond'),
('How many.',"The United States counts 788,700 farmers, ranchers and farm managers. The national statistics do not separate those who own from those who manage.",'farmm:us-num'),
('Women.',"They run 31.5 per cent of the farms of the European Union.",'farmst:eu-train')],
st=dict(fr=('Farm colleges','442 schools for 7 courses','farmm:fr-second'),
nl=('Farm colleges, level 4','--','farmm:nl-hb'),
es=('Farm schools','--','farmp:es-sal'),
pt=('Farm college of Coimbra','--','farmst:pt-esac'),
br=('Technical schools and farm faculties','--','farmp:br-ufv'),
**{'in':('Farm universities','6,002 places in the national test','farmst:in-icar')},
id=('Farm faculties','--','agadv:id-ix'),
sa=('Farm faculties','--','indpay:sa-d'),
us=('Farm faculties of the states','--','cropf:us-deg'),
uk=('Agricultural colleges','--','farmst:uk-ncsfr')),
meas="Pay before tax of employed managers. A house, a vehicle and a share of the profit are not counted; many posts include one of them. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('United States.',"The middle manager or farmer in paid work earned \\usd{89900} in 2025. One in ten passed \\usd{160020}, and one in ten stayed below \\usd{54320}.",'farmp:us-w1'),
('The Netherlands.',"\\eur{5200} to \\eur{7000} a month for a research farm, with 2.5 per cent at the end of the year and a share of the profit.",'farmm:nl-res, farmp:nl-ot'),
('United Kingdom.',"Wales is the only place in this table with a legal minimum for the post, \\gbp{16.23} an hour. The national median is \\gbp{38716.70} a year.",'farmp:uk-wal, farmp:uk-ashe'),
('France.',"The agreement gives points for responsibility, independence and leadership. The head of an orchard has 122, which is step 8 and \\eur{15.79} an hour.",'farmp:fr-guide, farmp:fr-pay'),
('India.',"\\inr{35400} a month at a farm science centre, rising by a step each year.",'farmp:in-kvk, scipay:in-l6'),
('Spain and Portugal.',"The agreements name a foreman or supervisor and pay little more than to a tractor driver. Graduates have a class of their own.",'farmp:es-sal, farmp:pt-al'),
('By years of service.',"In the Dutch group for the head of a farm pay goes up with every year of practice, from \\eur{3096.07} to \\eur{4428.39} a month after ten.",'farmp:nl-ot, farmm:nl-hb'),
('Weak spots.',"Brazil, Indonesia and Saudi Arabia: large farms have managers there, but no pay is published. The figures are those of technicians and public staff.",'farmp:br-tae, agadv:id-ix, farmm:sa-d')],
cond=[('Out and in.',"Much of the day is spent outside in every weather, the rest at a desk. How much of each depends on the farm.",'farmm:fr-cond, cropf:us-cond'),
('Freedom.',"American farmers and managers score 89 out of 100 for freedom to decide. Setting their own tasks and goals comes to 88.",'cropf:us-cond'),
('The house.',"A home on the farm often belongs to the post. It saves rent, and it is never far from work.",'farmm:nl-res'),
('Alarms.',"Ventilation, water, feed: the installations call when they fail, on Sundays as well.",'farmm:nl-res'),
('The seasons.',"Sowing and harvest set the hours. A 32-hour contract exists as well, on the farm of the households.",'farmm:us-tasks, farmm:nl-hb'),
('Between two sides.',"The owner sets the rules and the goals, the staff do the work. The manager stands between them and answers for the whole.",'farmm:fr-job'),
('Company.',"Managers often work far from any colleague of the same rank. The 45 farmers of the 25 Dutch household farms meet several times a year to compare notes and to study.",'farmm:nl-hb3'),
('Safety.',"The manager is responsible for others at work: tractors, animals, chemicals, slurry pits.",'farmm:fr-job, farmst:us-pest')],
fig2=moves(['Assistant\\\\ manager','Farm\\\\ manager','Manager of\\\\ several farms','Partner or\\\\ owner'],['Advice','Farm\\\\ supplies','Teaching','Contract\\\\ work']),
fig2led='farmm:fr-next, farmst:uk-ncsfr2, farmst:uk-ncsfw3',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('A larger farm.',"More land, more animals or a larger team.",'farmst:uk-ncsfw3, farmm:nl-res'),
('Partner.',"Some owners offer a share of the business. For people without land it is one of the few ways in.",'farmm:fr-next'),
('One\'s own farm.',"Others set up alone, with everything they have learned on somebody else's account.",'farmm:fr-next'),
('Consultant.',"Technology, feed, new sources of income: other farms pay for the experience.",'farmst:uk-ncsfr2'),
('More farms.',"An experienced hand can also become a contractor and work for several farms at once.",'farmst:uk-ncsfw3'),
('Trade.',"Firms for machinery, seed and feed like people who have had to use them.",'farmst:uk-ncsfw3')],
rel=[r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): the same work at one's own risk.",r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): animals first.",
r"\textbf{Farm worker} (\cref{ch:farm-worker}): where many managers began.",r"\textbf{Agricultural adviser} (\cref{ch:agricultural-adviser}): comes, advises and leaves.",
r"\textbf{Forester} (\cref{ch:forester}): the same task with trees."],
prompt="""A farm manager of about fifty-five, of European appearance, a woman with short grey hair, in a plain dark work jacket and rubber boots, stands in a farmyard at dawn and talks to three workers of different origins and ages in plain work clothes, a tractor with its lights on and a grain store behind them.
Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo or brand.""")
r('nl-hb2','Netherlands, the same farm: a plus: practice with cows and pigs, with organic and mixed farming, with machines; small repairs such as carpentry, welding, water and electricity; first-aid and safety certificates; a network of farmers, contractors and machinery firms in the area','list','text','NL-HERENB')
r('nl-hb3','Netherlands, the same farm: members are encouraged to help; more than 45 farmers of such farms, all employed by one association, meet several times a year for study days and exchange','45','farmers','NL-HERENB')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
