from h import *
from fin import fin
from uu import U
S='animal-scientist'; p='animsc'
c=C(S,p,'animal scientist',82,intro="Pay counts from the first paid year as an animal scientist; feed firms, research and advice are all included. Shared rows: `scipay`, `farmp`, `agadv`, `indpay`, `minw`.\nCodes (not printed): O*NET-SOC 19-1011.00; ISCO-08 2132; SOC 2020 2112; ROME A1303; CBO 2233-10.\nNot read: findajob.dwp.gov.uk (error page), careers.ahdb.org.uk, cranswick.plc.uk and two pages of wur.nl (withdrawn), academictransfer.com (robots.txt bars AI readers).")
s=c.src; r=c.row
s('US-ONET-ANIM','O*NET OnLine, 19-1011.00, animal scientists',U['on-1011'])
s('UK-PROSPECTS-AN','Prospects (Jisc), job profile: Animal nutritionist, April 2026',U['as-pros'])
s('NL-WUR-PIG','Wageningen University & Research, vacancy, researcher in pig nutrition, 2026',U['as-wurv'])
s('ES-BOE-FEED','Official gazette of Spain, 13 February 2026, pay table 2025 of the feed industry',U['as-boe'])
s('ES-BOE-POULT','Official gazette of Spain, 6 April 2026, provisional pay table 2026, poultry farms and other animals',U['pf-tab'])
s('BR-UFRRJ-A','Nova Concursos, competition of the Universidade Federal Rural do Rio de Janeiro, 2026',U['as-ufrrj'])
s('BR-UFRRJ-B','Folha Dirigida, the same competition',U['as-ufrrjf'])
s('BR-EMATER26','EMATER-MG, notice of competition 01/2026',U['emat'])
r('us-tasks','United States, animal scientists: study what animals need to eat and what feeds are worth; better feeding, housing, hygiene, control of parasites and disease; advise producers; research on nutrition, breeding, management; effect of management, processing, feed and environment on the quantity and quality of eggs and milk; selection and crossing; genetic make-up of herds, heritability of traits; reports to scientists, producers and the public','list','text','US-ONET-ANIM')
r('us-ctx','United States, the same: more than 40 hours a week 78 %; e-mail every day 100 %, telephone every day 74 %; indoors, climate-controlled every day 43 %; in a vehicle every day 26 %, at least weekly 48 %; time pressure at least weekly 57 %; exactness extremely or very important 78 %; a lot of freedom to decide 52 %; highly competitive 43 %','78; 100; 74; 43; 26; 48; 57; 78; 52; 43','%','US-ONET-ANIM')
r('us-edu','United States, the same: education required of a new entrant: doctorate 43 %, master 22 %, bachelor 13 %','43; 22; 13','%','US-ONET-ANIM')
r('uk-job','United Kingdom, animal nutritionist: judges the chemical and food value of feeds, supplements, grass and forage; makes up diets and rations; compares the cost of feeding systems; tests; farm visits; new products; quality of feed; disorders caused by feeding, with vets; storage of feed; software; effects on the environment; pets, horses and zoo animals as well as livestock','list','text','UK-PROSPECTS-AN')
r('uk-pay','United Kingdom, animal nutritionists, 2026: 23,000 to 28,000 a year at the start; 32,000 to 39,000 after some three to five years; senior managers 35,000 to 50,000 and more; sales roles better paid, often with commission','23000-28000; 32000-39000; 35000-50000','GBP a year','UK-PROSPECTS-AN')
r('uk-hrs','United Kingdom, the same: about 40 hours a week, sometimes evening visits; weekends and shifts uncommon','40','hours a week','UK-PROSPECTS-AN')
r('uk-study','United Kingdom, the same: degree in animal science, nutrition, agriculture, veterinary or life science; voluntary register: associate for new graduates, full after three years of experience within five years, or without the degree after 7 to 10 years; farm experience helps but is not essential','3; 7-10','years','UK-PROSPECTS-AN')
r('uk-emp','United Kingdom, the same: feed and pet food firms, consultancies, farm colleges, universities, government, charities, zoos, vets; freelance possible with experience','list','text','UK-PROSPECTS-AN')
r('uk-next','United Kingdom, the same: within five to ten years specialist consultant, technical adviser, sales, marketing or product development; one species, such as poultry or horses; larger or international firms; doctorate; lecturing','5-10','years','UK-PROSPECTS-AN')
r('uk-min','Calculation from minw:uk-nlw: 12.71 x 37.5 hours x 52 weeks','24784.50','GBP a year','UK-PROSPECTS-AN')
r('nl-pig','Netherlands, Wageningen, researcher in pig nutrition, 2026: 3,554 to 7,337 a month for 36 hours, scales 10 to 12; master or doctorate; one year first, extension possible; group of about 45; Dutch at level C2, English B2; year-end bonus 8.3 %; less ammonia and methane through feed, on working farms; feed firms, ministries, farmers, campaign groups; public or confidential reports','3554; 7337; 36; 45; 8.3','EUR a month; hours; persons; %','NL-WUR-PIG')
r('es-feed','Spain, feed industry, final pay table 2025: graduate with a long degree 25,780.64 a year; with a shorter degree 24,937.28; technician without a degree 23,318.24; quality control 22,709.44; the seniority supplement has been abolished','25780.64; 24937.28; 23318.24; 22709.44','EUR a year','ES-BOE-FEED')
r('es-farm','Spain, poultry farms and farms of other animals, 2026: graduate with a long degree 31,703.85 a year; with a shorter one 28,399.65','31703.85; 28399.65','EUR a year','ES-BOE-POULT')
r('br-ufrrj','Brazil, federal rural university of Rio de Janeiro, competition of 2026: 2 posts of zootecnista, 5,215.39 a month, 40 hours; with the food allowance 6,407.39; degree in animal science and registration with the professional council; 60 questions, half of them on the subject; practical test of 100 points, at least 70 needed','5215.39; 6407.39; 2; 60; 70','BRL a month; posts; questions; points','BR-UFRRJ-A; BR-UFRRJ-B')
r('br-crmv','Brazil: animal scientists register with the regional council of veterinary medicine; the extension service of Minas Gerais had 1 post for them in 2026','1','post','BR-EMATER26')
four(c,'fr',((30000,34999),(40000,49999),(40000,49999),(50000,59999)),'year','',2023,'EEEE',('scipay:fr-385a',)*3+('animsc:fr-top scipay:fr-385a',),'Most frequent pay band of 2023, research and development engineers of the processing industries, feed among them.',('band at 19 to 22 years','band at 23 to 26 years','band at 23 to 26 years','lowest part of the open band from 27 years on'),desc=('band of research engineers of the processing industries aged 19 to 22 (scipay:fr-385a), age taken for experience','band at 23 to 26','band at 23 to 26','the open band "50,000 or more" from 27 years on, first 10,000 euros (animsc:fr-top)'),src='INSEE-BTS2023',unit='EUR a year')
r('fr-top','Assumption for the open band of scipay:fr-385a: 50,000 to 59,999','50000; 59999','EUR a year','INSEE-BTS2023')
four(c,'nl',(3554,(3932,4220),4749,5698),'month',12,2026,'SSSS','scipay:nl-wr26 animsc:nl-pig','Public farm research, scale 10, 36 hours, one step a year.')
four(c,'es',(24937.28,24937.28,25780.64,25780.64),'year','',2025,'AAAA','animsc:es-feed','Feed industry, technical staff: first with a shorter degree, then with a long one; no seniority supplement.')
four(c,'pt',(1499.15,1499.15,1499.15,2028.62),'month',14,2026,'EEEE','scipay:pt-ts','Degree career of the public service; no post for animal science read.',('first position assumed','first position assumed','first position assumed','third position assumed'),desc=('first position of the degree career (scipay:pt-ts), assumed','first position, assumed','first position, assumed','third position, assumed'),src='DGAEP-SRAP',unit='EUR a month')
four(c,'br',(5215.39,(5651.82,5883.55),6375.89,7794.61),'month',13,2026,'SSSS','animsc:br-ufrrj scipay:br-pcce','Federal rural university of Rio de Janeiro, 40 hours, degree posts, allowances left out.')
four(c,'in',INM['10'],'month',12,2026,'SSSS','agadv:in-sms scipay:in-l10','Farm science centres of Kashmir, specialist in animal science, level 10, basic pay.')
idn(c,'','Civil service, basic pay of a graduate; no pay of feed firms found.',kinds='EEEE',why='assumed for a graduate in animal science')
sa(c,'8','for a graduate in animal production')
four(c,'us',((44350,49770),(49770,68940),68940,103300),'year','',2025,'EEEE',('farmp:us-w4',)*4,'National pay survey of animal scientists, May 2025.',('lowest tenth to lower quarter','lower quarter to median','median assumed','upper quarter assumed'),desc=('10th to 25th percentile of animal scientists (farmp:us-w4), assumed','25th percentile to median','median','75th percentile'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',((24784.50,28000),32000,39000,50000),'year','',2026,'GGGG',('animsc:uk-pay animsc:uk-min','animsc:uk-pay','animsc:uk-pay','animsc:uk-pay'),'Careers site for graduates, animal nutritionist; the lowest figure for beginners raised to the legal minimum.')
d=dict(slug=S,title='Animal scientist',no=82,prefix=p,codes='O*NET-SOC 19-1011.00; ISCO-08 2132; SOC 2020 2112; ROME A1303; CBO 2233-10',art='an animal scientist',plural='animal scientists',
img='animal-scientist-barn',cap='Feed is weighed twice: before the meal and after it.',
glance=[('The job','Studies how farm animals are fed, bred and housed, and improves it.','animsc:us-tasks'),
('Route in','Degree in animal science, often a master\'s or a doctorate.','animsc:uk-study, animsc:us-edu'),
('Licence','None in most countries; registration in Brazil.','animsc:br-crmv, animsc:uk-study'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','About 40 a week in Britain; more than 40 for most in the United States.','animsc:uk-hrs, animsc:us-ctx'),
('Employers','Feed firms, research, universities, advisory services, zoos.','animsc:uk-emp, animsc:nl-pig, animsc:br-crmv')],
job=[("A vet looks after an animal that is ill. An animal scientist asks how the healthy ones can grow, give milk or lay eggs with less feed and less disease, and works on the ration, the shed and the choice of parents.",'animsc:us-tasks, animsc:uk-job'),
('Feeding.',"The largest field. Hay, silage, grain and by-products are analysed, and from the results the scientist works out a ration that keeps the animal healthy at a price the farmer can pay.",'animsc:uk-job, animsc:us-tasks'),
('Breeding.',"Which traits pass from cow to calf, and how strongly? The answer decides which animals become parents. Crossing two breeds is part of the work.",'animsc:us-tasks'),
('Housing and health.',"Space, light, hygiene, parasites. The scientist compares ways of keeping animals and says which one works.",'animsc:us-tasks'),
('Eggs, milk, meat.',"The scientist follows the product too: how feed, management and handling change what ends up in the carton or the bottle.",'animsc:us-tasks'),
('Trials.',"One diet is tested against another, in the laboratory and, where it is needed, with animals. The data decide. Work with live animals has to meet ethical rules.",'animsc:uk-job, animsc:us-tasks'),
('Cleaner air.',"In Wageningen researchers try to cut the ammonia and methane of pig farms through the feed, on real farms, without harm to the animals.",'animsc:nl-pig'),
('Not only farms.',"Dogs, cats, horses and zoo animals eat prepared feed as well. Animal nutritionists work for pet food makers, charities and zoos.",'animsc:uk-job'),
('When feeding goes wrong.',"Mouldy hay, a missing mineral, a sudden change of diet. Nutritionists look for the cause together with vets, and give advice on how to store feed.",'animsc:uk-job'),
('Money and climate.',"A cheaper mixture may cost milk later. The scientist compares whole feeding systems by price and food value, and more and more by what they do to soil, water and air.",'animsc:uk-job'),
('In a company.',"New products are planned with colleagues from sales. Many nutritionists visit customers and sell what they have developed.",'animsc:uk-job, animsc:uk-pay'),
('Advice.',"Farmers, vets and ministries ask. Public services in India and Brazil employ animal scientists next to agronomists.",'animsc:uk-job, agadv:in-sms, animsc:br-crmv'),
('Reports.',"Results go to other scientists, to producers and to the public, each in a different language. Some reports for firms stay confidential.",'animsc:us-tasks, animsc:nl-pig')],
people='46/84/66, 46/82/64, 28/70/48, 42/78/60, 22/60/40',reason=(108,12,109,12),why='nutrition, genetics and trials with animals; level with the agronomist, below the vet',
day=[('7.30.',"Barn office. Boots on, hair net on. The scales are being wiped down.",'animsc:us-tasks'),
('8.00.',"Pigs across the scales, one by one. Number 31 walks round it, twice, with interest.",'animsc:us-tasks'),
('9.45.',"What was left in the troughs, weighed. Group B leaves the pellets with rapeseed. Group B has opinions.",'animsc:uk-job'),
('11.00.',"Computer. A new ration with less protein and the same growth, on paper.",'animsc:uk-job, animsc:nl-pig'),
('13.00.',"Call with a feed firm. Price of soya up again. Is there a second recipe?",'animsc:uk-job'),
('14.30.',"Farm visit, dairy. Hay smells of cellar. ``How long has it been like that?'' Long.",'animsc:uk-job'),
('16.30.',"Draft of a report. One table for scientists, one sentence for farmers. The sentence takes longer.",'animsc:us-tasks, animsc:nl-pig')],
routes=[("The subject has its own degree in most countries, under names from animal science to zootechny. It combines nutrition, genetics, physiology, statistics and farm management.",'animsc:uk-study, animsc:br-ufrrj, animsc:us-tasks'),
('Bachelor in animal science.',"In Britain agriculture, veterinary science, biochemistry and zoology are accepted as well by many employers.",'animsc:uk-study'),
('Zootechny in Brazil.',"A degree of its own, separate from veterinary medicine. Graduates register with the veterinary council all the same.",'animsc:br-ufrrj, animsc:br-crmv'),
('Master\'s or doctorate.',"Research asks for them. Of those who know the American job, 43 per cent expect a doctorate from a newcomer, 22 a master's and 13 a bachelor's degree.",'animsc:us-edu, animsc:nl-pig'),
('Through veterinary study.',"The Indian posts for animal science want a master's degree in veterinary science or animal husbandry.",'agadv:in-sms'),
('A register by choice.',"British nutritionists can put their name on a voluntary register: as associates straight from university, in full after three years of practice.",'animsc:uk-study'),
('Farm experience.',"Welcome everywhere, required seldom. Employers also like to see a summer in a laboratory or a feed mill.",'animsc:uk-study, animsc:uk-exp'),
('Languages.',"The Dutch post wants Dutch at the highest level, for talks with pig farmers and the feed trade, and good English for the scientific papers.",'animsc:nl-pig'),
('Always more to learn.',"Journals, conferences, courses on new law. The register expects members to keep a record of it.",'animsc:uk-cpd')],
fig1=routes(['Secondary\\\\ school','Degree in\\\\ animal science','Farm or\\\\ laboratory work','Master\'s or\\\\ doctorate','Junior\\\\ nutritionist','Specialist for\\\\ one species','Technical\\\\ director']),
fig1led='animsc:uk-study, animsc:us-edu, animsc:uk-next',fig1cap='Usual routes to animal science.',
rt=dict(fr=("engineering degree in agronomy, animal production",'5 years','secondary-school diploma','scipay:fr-385a'),
nl=("Master's in animal sciences",'5 to 6 years in all','secondary school','animsc:nl-pig'),
es=("degree in agricultural engineering or veterinary science",'4 to 5 years','secondary school and entrance exam','animsc:es-feed'),
pt=("degree in animal science",'3 years','secondary school','scipay:pt-ts'),
br=("degree in animal science (zootecnia), registration",'5 years','secondary school and entrance exam','animsc:br-ufrrj'),
**{'in':("Master's in animal husbandry or veterinary science",'6 to 7 years in all','science subjects; entrance test','agadv:in-sms')},
id=("degree in animal husbandry",'4 years','secondary school','scipay:id-pns3'),
sa=("degree in animal production",'4 years','secondary school','scipay:sa-g8'),
us=("Master's or doctorate in animal science",'6 to 9 years in all','secondary school','animsc:us-edu'),
uk=("degree in animal science or nutrition",'3 to 4 years','A levels or equivalent','animsc:uk-study')),
sel=[("Feed firms choose graduates who understand figures and can talk to a farmer. Public posts are filled by examination.",'animsc:uk-study, animsc:br-ufrrj'),
('Rio de Janeiro.',"A paper of 60 questions, half of them on the subject, and then a practical test in which 70 points of 100 are needed. Two posts in 2026.",'animsc:br-ufrrj'),
('Minas Gerais.',"One single post for an animal scientist in the notice of 2026, next to 13 for agronomists.",'animsc:br-crmv, agadv:br-ex'),
('Kashmir.',"Four of the 21 specialists wanted in 2026 were for animal science, as many as for agronomy.",'agadv:in-sms'),
('Wageningen.',"A master's degree or a doctorate, knowledge of pig feeding, and some research, or at least the wish to do it. People without a long list of papers are invited to apply too.",'animsc:nl-pig'),
('Competition.',"More than two in five American animal scientists call their field highly competitive.",'animsc:us-ctx'),
('Britain.',"Jobs appear in the farming press and with a few specialised agencies.",'animsc:uk-exp')],
st=dict(fr=('Schools of agronomy','--','scipay:fr-385a'),
nl=('Wageningen, pig nutrition','master\'s or doctorate','animsc:nl-pig'),
es=('Schools of agricultural engineering','--','animsc:es-feed'),
pt=('Farm schools of the polytechnics','--','scipay:pt-ts'),
br=('Federal rural university, Rio','70 of 100 points in the practical test','animsc:br-ufrrj'),
**{'in':('Farm science centres, Kashmir','4 posts for animal science','agadv:in-sms')},
id=('Faculties of animal husbandry','--','scipay:id-pns3'),
sa=('Farm faculties','--','scipay:sa-g8'),
us=('Farm faculties of the states','--','animsc:us-edu'),
uk=('Voluntary register of nutritionists','3 years of practice','animsc:uk-study')),
meas="Pay before tax of employees in research, feed firms and public services; commissions on sales are not counted. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('United States.',"Half of all animal scientists earned less than \\usd{68940} in 2025, and one in four more than \\usd{103300}. The lowest tenth stayed under \\usd{44350}.",'farmp:us-w4'),
('The Netherlands.',"From \\eur{3554} a month up to \\eur{7337}, depending on experience, for 36 hours of research on pig feed. A year-end bonus of 8.3 per cent is added.",'animsc:nl-pig'),
('Spain.',"The feed industry has a simple table: \\eur{25780.64} a year with a long degree, \\eur{24937.28} with a shorter one, whatever the years of service.",'animsc:es-feed'),
('On the farm.',"Large poultry and livestock farms in Spain pay graduates more: \\eur{31703.85}.",'animsc:es-farm'),
('United Kingdom.',"\\gbp{23000} to \\gbp{28000} at the start, \\gbp{32000} to \\gbp{39000} after three to five years. Selling pays better than handling animals.",'animsc:uk-pay'),
('Brazil.',"\\brl{5215.39} a month at a federal university, \\brl{6407.39} with the food allowance.",'animsc:br-ufrrj'),
('India.',"\\inr{56100} a month for the specialist in a farm science centre, a step more each year.",'agadv:in-sms, scipay:in-l10'),
('Quality control.',"Somebody without a degree can also build a career in a feed mill: \\eur{22709.44} a year in quality control, \\eur{23318.24} as a technician.",'animsc:es-feed'),
('Weak spots.',"The French figures come from a wider group of research engineers. In Portugal, Indonesia and Saudi Arabia only the scale of the public service is known.",'scipay:fr-385a, scipay:pt-ts, scipay:id-pns3, scipay:sa-g8')],
cond=[('Hours.',"Nearly eight in ten American animal scientists work more than 40 hours a week. In Britain 40 is normal, with an evening visit now and then.",'animsc:us-ctx, animsc:uk-hrs'),
('Three places of work.',"Office or laboratory, barn, car. A quarter of the Americans drive every day, another half at least once a week.",'animsc:us-ctx'),
('Pressure.',"More than half meet a deadline every week. E-mail comes every day, for all of them.",'animsc:us-ctx'),
('Exactness.',"Rations, laboratory values and weights leave little room for error. Nearly eight in ten call exactness very important or more.",'animsc:us-ctx, animsc:uk-job'),
('Smell, dust, noise.',"More than four in ten work indoors in a controlled climate every day. The rest of the time there are sheds, feed stores and yards.",'animsc:us-tasks'),
('Between interests.',"Feed firms, farmers, ministries and campaign groups all take part in Dutch projects on pig feed. The researcher keeps in touch with each of them.",'animsc:nl-pig'),
('Freedom.',"About half say they have a lot of freedom to decide. For nine in ten, working well in a team is very important or more.",'animsc:us-ctx, animsc:us-team'),
('Weekends.',"British careers advisers call weekend and shift work uncommon for nutritionists.",'animsc:uk-hrs'),
('First contracts.',"The Dutch post starts with one year. Extension depends on the work and on the money.",'animsc:nl-pig')],
fig2=moves(['Junior\\\\ nutritionist','Animal\\\\ scientist','Specialist for\\\\ one species','Technical\\\\ director'],['Sales','University\\\\ teaching','Advice','Product\\\\ development']),
fig2led='animsc:uk-next, animsc:uk-pay',fig2cap='Common moves. Dashed: neighbouring work.',
lead=[('One species.',"Poultry, horses, dairy cows: after some years most nutritionists are known for one.",'animsc:uk-next'),
('Consultant.',"Within five to ten years many advise as specialists, some as freelancers with their own clients.",'animsc:uk-next, animsc:uk-emp'),
('Sales and products.',"The better-paid side of the feed trade, with commission.",'animsc:uk-pay, animsc:uk-next'),
('Research and teaching.',"With a doctorate, at a university, an institute or a farm college.",'animsc:uk-next'),
('Three scales.',"The Dutch post covers three pay scales, so a researcher can grow in it for years without changing jobs.",'animsc:nl-pig'),
('The register.',"Associates of the British register are expected to become full members within three to five years.",'animsc:uk-reg'),
('Abroad.',"Feed firms are international. Willingness to move speeds things up.",'animsc:uk-next')],
rel=[r"\textbf{Agricultural adviser} (\cref{ch:agricultural-adviser}): brings the results to the farm.",r"\textbf{Agronomist} (\cref{ch:agronomist}): the same for crops.",
r"\textbf{Plant breeder} (\cref{ch:plant-breeder}): selection in the field.",r"\textbf{Dairy farmer} (\cref{ch:dairy-farmer}): milks the cows that eat the ration.",
r"\textbf{Poultry farmer} (\cref{ch:poultry-farmer}): one species, large numbers."],
prompt="""An animal scientist of about forty, of West African appearance, wearing plain blue overalls and rubber boots, crouches beside a feeding trough in a light, clean cattle barn and lets feed run through one hand, a plain clipboard under the arm, two calm brown cows behind a rail, soft daylight from the side.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('uk-exp','United Kingdom, animal nutritionist: experience in feed, livestock production, farm business or laboratory work is valued; shadowing, internships; vacancies in the farming press and with specialised agencies','list','text','UK-PROSPECTS-AN')
r('uk-cpd','United Kingdom, the same: courses on new law and new science, journals, conferences; members of the register keep a record of their training','list','text','UK-PROSPECTS-AN')
r('us-team','United States, animal scientists: work in a team very or extremely important 91 %','91','%','US-ONET-ANIM')
r('uk-reg','United Kingdom, voluntary register of nutritionists: associates usually reach full registration within three to five years','3-5','years','UK-PROSPECTS-AN')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
