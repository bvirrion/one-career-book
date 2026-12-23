from h import *
from fin import fin
S='forestry-worker'; p='forwk'
c=C(S,p,'forestry worker',72,intro="Pay counts from the first paid year in the forest. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 45-4011.00, 45-4021.00, 45-4022.00; ISCO-08 6210, 9215; SOC 2020 9112; ROME A1201, A1205; CBO 6320.\nNot read: the plan of the Indonesian forestry training agency (file too large).")
s=c.src; r=c.row
L='L\'Aventure du vivant (French Ministry of Agriculture), job page, '; U='https://www.laventureduvivant.fr/metiers/'
s('FR-LAV-SYLV',L+'planter and thinner',U+'agent-sylvicole')
s('FR-LAV-BUCH',L+'feller',U+'agent-dexploitation-forestiere')
s('FR-LAV-ENG',L+'driver of forest machines',U+'conducteur-dengins-forestiers')
s('FR-IDCC7025-11','Agreement IDCC 7025, contractors for farm, rural and forest work, amendment 11 of 7 January 2026, pay scales','https://www.juristique.org/wp-content/uploads/2026/02/avenant-11-du-7-janvier-2026-salaires-2026-travaux-agricoles-ruraux-forestiers.pdf')
s('FR-MSA-BOIS24','MSA, work accidents of employees in logging, 2024 and 2020--2024 (2026)','https://statistiques.msa.fr/wp-content/uploads/2026/08/Rapport-ATMP-Exploitation-bois-2024-SA.pdf')
s('FR-MSA-SYLV24','MSA, work accidents of employees in silviculture, 2024 (2026)','https://statistiques.msa.fr/wp-content/uploads/2026/08/Rapport-ATMP-Sylviculture-2024-SA.pdf')
s('NL-CAO-BOS','FNV, agreement Bos en Natuur, part for forestry, 1 July 2026 to 30 June 2028','https://www.fnv.nl/getmedia/fe73897f-8061-4f9a-85a5-bea69619e544/748-bos-en-natuur-bosbouw-cao-01-07-2026-tm-30-06-2028-v11092026.pdf')
s('ES-TODOFP-FOR','TodoFP (Spanish Ministry of Education), Técnico en Aprovechamiento y Conservación del Medio Natural','https://www.todofp.es/que-estudiar/familias-profesionales/agraria/aprovechamiento-conservacion-medio-natural.html')
s('ES-CCOO-FORCAT','CCOO, agreement for forest work in Catalonia, pay tables up to 2022','https://ccoo.app/convenio/convenio-colectivo-actividades-forestales-de-catalunya/')
s('UK-NCS-FOR','National Careers Service, forestry worker','https://nationalcareers.service.gov.uk/job-profiles/forestry-worker')
s('US-ONET-FOREST','O*NET OnLine, Forest and Conservation Workers','https://www.onetonline.org/link/summary/45-4011.00')
s('US-ONET-FALL','O*NET OnLine, Fallers','https://www.onetonline.org/link/summary/45-4021.00')
s('FAO-FOR42','FAO, estimates of employment in forests, April 2026','https://www.fao.org/newsroom/detail/new-research-provides-updated-estimates-on-global-forest-sector-employment/en')
s('ILO-FOR','ILO, forest work must be made safer, on the FAO-ILO-UNECE report','https://www.ilo.org/resource/news/forest-work-must-be-made-safer-and-healthier-says-new-fao-ilo-unece-report')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: ANEFA and SETAAB','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('ID-JATENG-UMK26','Government of Central Java, minimum wages 2026 of the province and its districts','https://jatengprov.go.id/publik/gubernur-ahmad-luthfi-tetapkan-ump-jawa-tengah-2026-rp2-327-38607/')
s('IP-SA-WAGE','Ministry of Human Resources, pay table of government wage earners','https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf')
r('fr-plant','France, planter and thinner: plants at the set spacing and in lines, protects trees from game by fences or one by one, keeps grass and brush down, first and second thinning, shapes and prunes young trees up to 8 metres, paths, ditches, forest roads; plants in winter; hours earlier in summer; moves every day; chainsaw, brush cutter, pole saw; reads maps, works out volumes and densities; may become feller or climber','8','metres','FR-LAV-SYLV')
r('fr-fell','France, feller: finds the trees marked by the forester, plans the order and direction of fall, clears the danger zone and the way back, cuts the notch, trims branches flush, sorts and measures the wood; conifers in summer, broad-leaved trees mostly in winter; small team, more and more not alone, for safety; map reading, sharpening, long walks; may become team leader, contractor or timber merchant','list','text','FR-LAV-BUCH')
r('fr-mach','France, machine driver: judges the site, slopes, ditches and wet ground, chooses the way; clears and ploughs plots; fells with a harvester, carries logs to the landing with a forwarder or skidder; checks and services, finds faults in hydraulics and mechanics; great responsibility because of the price of the machines; depends on dry or wet ground','list','text','FR-LAV-ENG')
r('fr-pay','France, contractors for logging, an hour from 2026: level I 12.02 and 12.20; II specialised 12.33 and 12.46; III qualified 12.59, 12.68, 12.87; IV highly qualified 13.30, 13.53, 13.85; technician and foreman 14.55 to 17.00; silviculture the same but for 12.68 and 13.53; levels I and II lie below the legal minimum of 12.51','12.02-17.00','EUR an hour','FR-IDCC7025-11')
r('fr-acc','France, employees in logging 2024: 15,240 people in the year, 11,600 on average, 797 firms, 94 per cent of the contracts with men; 958 accidents and occupational diseases, 879 with time off, 139 serious, 5 deaths; 53.3 with time off a million hours worked; in 2020 and later years up to 1,123','15240; 797; 94; 958; 879; 139; 5; 53.3','people; firms; per cent; cases','FR-MSA-BOIS24')
r('fr-acc2','France, employees in logging 2024, accidents: rate with time off 50.3 a million hours against 22.5 in all farm sectors; 100 days off on average; a branch in 16.4 per cent, the chainsaw in 10.7; bruises 25.8 per cent, wounds 21.5, fractures 12.3 of those with time off','50.3; 22.5; 100; 16.4; 10.7; 25.8; 21.5; 12.3','a million hours; days; per cent','FR-MSA-BOIS24')
r('fr-acc3','France, employees in logging 2024, task at the time of the accident: cutting trees or wood 26.6 per cent, walking to the place of work 10.0','26.6; 10.0','per cent','FR-MSA-BOIS24')
r('fr-firm','France, logging 2024: 797 firms, 93.3 per cent with fewer than ten employees; contracts: 59 per cent permanent, 36 fixed-term, 5 none','797; 93.3; 59; 36; 5','firms; per cent','FR-MSA-BOIS24')
r('fr-sylv','France, employees in silviculture 2024: 406 accidents and occupational diseases, 352 with time off, 64 serious, no death','406; 352; 64; 0','cases','FR-MSA-SYLV24')
r('nl-def','Netherlands, forestry agreement: beginner, moved to group II after a year; II practised forest worker, simple tasks with hand tools; III skilled worker, knows forestry and the care of nature; IV specialist, machine driver, foreman of 3 to 7; V foreman of more','II; III; IV; V','groups','NL-CAO-BOS')
r('nl-pay','Netherlands, forestry agreement, a month from 1 September 2026 by years in the post: group II 2,583.56 at 0, 2,901.45 at 1, 2,946.28 at 2; group III 3,019.29 at 0, 3,124.78 at 2, 3,181.22 at 3, 3,304.98 at 5, 3,364.22 at 6 and after; group IV 3,156.06 to 3,527.82; group V 3,283.91 to 3,705.16; 3.8 per cent more from 1 July 2027','2583.56; 3124.78; 3181.22; 3304.98; 3364.22; 3527.82; 3705.16','EUR a month','NL-CAO-BOS')
r('nl-wea','Netherlands, forestry agreement: rule for weather in which no work is possible; usual working time from 7 to 19','7-19','hours','NL-CAO-BOS')
r('es-jobs','Spain, course in the use and care of nature, jobs: harvester driver, tractor driver, chainsaw operator, cork stripper, worker at height in trees, tree nursery, spraying, grafting, replanting','list','text','ES-TODOFP-FOR')
r('es-cat','Spain, Catalonia, forest agreement, last table (2022), a year: worker 14,000; specialist 14,822.22; fire crews: specialist 19,928.65, skilled 20,654.52, foreman 21,392.97; up to 150 a month more while fighting fires','14000; 14822.22; 19928.65; 20654.52; 21392.97; 150','EUR a year; EUR a month','ES-CCOO-FORCAT')
r('pt-jobs','Portugal, contractors\' agreement: chainsaw operator fells and clears trees, measures, keeps the saw and protective gear; forest fire crew prevents fires and helps to fight them; cork strippers in the same class, 980 a month','980','EUR a month','PT-BTE26')
r('uk-ncs','United Kingdom, forestry worker: 26,000 at the start, 32,000 with experience; 37 to 42 hours between 8 and 18; college, level 3 apprenticeship as forest craftsperson, volunteering or direct application; certificate of competence for dangerous chainsaw work; driving licence; clears ground, fells, fences, paths, drains, pests, fire prevention; later supervisor, works manager, ranger','26000-32000; 37-42','GBP a year; hours','UK-NCS-FOR')
s('UK-FE-CRAFT','Forestry England, vacancy, Forest Craftsperson, closing 15 March 2026','https://careers.forestryengland.uk/jobs/job/Forest-Craftsperson/488')
r('uk-fe','England, Forestry England, permanent forest craftsperson, March 2026: 26,959 a year, 37 hours; supports the beat forester, checks and practical work in the forest','26959; 37','GBP a year; hours','UK-FE-CRAFT')
r('us-task','United States, forest and conservation workers: check equipment, fight fires and burn under direction, fire breaks, count and mark trees, explain rules to campers, plant, thin, spray, prune, fences, help surveys','list','text','US-ONET-FOREST')
r('us-fall','United States, fallers: judge twist, rot, lean and heavy limbs, clear an escape route, undercut, back-cut leaving enough sound wood, wedges, stop the saw and get to safety as the tree falls, cut to length, tag unsafe trees','list','text','US-ONET-FALL')
r('fao','World: about 42 million people work in forests and wood industries, 1.2 per cent of all employment, one quarter women (2022); 3.1 per cent fewer than in 2011','42; 1.2; 25; 3.1','million; per cent','FAO-FOR42')
r('ilo','World: forests are among the most dangerous places to work; climate change brings more extreme weather and fires; new machinery, robotics and artificial intelligence will replace some jobs with potentially safer ones and may bring new risks; life-long training needed','text','text','ILO-FOR')
a=2345695; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-min',f'Indonesia, Central Java, minimum wage 2026 of the district of Blora, {a:,} a month; times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'{a}-{ids[2]}','IDR a month','ID-JATENG-UMK26')
four(c,'fr',(12.51,12.59,12.87,(13.30,13.85)),'hour',1820,2026,'SEEE',('forwk:fr-pay minw:fr-smic','forwk:fr-pay','forwk:fr-pay','forwk:fr-pay'),'Agreement for forest contractors; at the start the legal minimum, above levels I and II.',('','level III, first step, assumed','level III, third step, assumed','level IV assumed'),desc=('','level III, qualified, first step (forwk:fr-pay)','level III, third step','level IV, highly qualified (forwk:fr-pay)'),src='FR-IDCC7025-11',unit='EUR an hour')
four(c,'nl',(2583.56,(3124.78,3181.22),3304.98,3364.22),'month',12,2026,'AAAA','forwk:nl-pay forwk:nl-def','Forestry agreement, group II at the start, group III skilled worker afterwards; holiday allowance left out.')
four(c,'es',(17094,17094,19928.65,21392.97),'year','',2026,'SSEE',('minw:es-smi','minw:es-smi','forwk:es-cat','forwk:es-cat'),'Legal minimum; the forest agreement of Catalonia read here ends in 2022, below it.',('','','specialist in a fire crew, table of 2022','foreman of a fire crew, table of 2022'),desc=('','','specialist in a fire crew, Catalonia 2022 (forwk:es-cat)','foreman of a fire crew, Catalonia 2022 (forwk:es-cat)'),src='ES-CCOO-FORCAT',unit='EUR a year')
four(c,'pt',(935,980,980,980),'month',14,2026,'AAAA','farmp:pt-anefa forwk:pt-jobs','Agreement of forest and farm contractors: worker, then chainsaw operator or fire crew; 14 payments, meal allowance left out.')
four(c,'br',(2105.34,2105.34,(2443,2972),2972),'month',13,2026,'SSEE',('farmp:br-pr','farmp:br-pr','farmp:br-cna','farmp:br-cna'),'Regional minimum of Paraná, which names forestry workers.',('','','from the mean of the self-employed in agribusiness to that of employees','mean of employees in agribusiness'),desc=('','','from the mean of the self-employed to that of employees in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12636,13962),(12636,13962),(12896,15262),(13988,16562)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('unskilled class assumed','unskilled class assumed','semi-skilled class assumed','skilled class assumed'),desc=('legal minimum of the unskilled class (farmp:in-month), assumed','the same','semi-skilled class, assumed','skilled class, assumed'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,*ids),'month',12,2026,'SEEE','forwk:id-min','Legal minimum of the district of Blora, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district times the seniority growth of the civil-service scale (forwk:id-min)',src='ID-JATENG-UMK26',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),4280,5100),'month',12,2026,'EEEE',('farmp:sa-ordp farmp:sa-ord',)*4,'Pay table of government wage earners, ordinary group with farm workers; for Saudi nationals only.',('class A, as farm workers, assumed','class A after two years to class B, assumed','class C, assumed','class C after four years, assumed'),desc=('class A of the ordinary group (farmp:sa-ordp), assumed','class A after two years to class B','class C','class C after four years'),src='IP-SA-WAGE',unit='SAR a month')
four(c,'us',(33780,37440,43680,(45760,52100)),'year','',2025,'EEEE',('farmp:us-w2',)*4,'National wages of forest and conservation workers.',('10th percentile','25th percentile','median','from the 75th percentile to the median of fallers'),desc=('10th percentile of forest and conservation workers (farmp:us-w2)','25th percentile','median','from the 75th percentile to the median of fallers'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(25775.88,26959,(26000,32000),32000),'year','',2026,'SSEE',('minw:uk-nlw cropf:uk-basis','forwk:uk-fe','forwk:uk-ncs','forwk:uk-ncs'),'Legal minimum for 39 hours a week, then a forest craftsperson of the public forest body, 37 hours.',('','','from starting to experienced pay by the careers service','experienced, careers service'),desc=('','','between starting and experienced pay','experienced pay by the careers service (forwk:uk-ncs)'),src='UK-NCS-FOR',unit='GBP a year')
d=dict(slug=S,title='Forestry worker',no=72,prefix=p,codes='O*NET-SOC 45-4011.00, 45-4021.00, 45-4022.00; ISCO-08 6210, 9215; SOC 2020 9112; ROME A1201, A1205; CBO 6320',art='a forestry worker',plural='forestry workers',
img='forestry-worker-felling',cap='A felled spruce is measured before it leaves the wood.',
glance=[('The job','Plants, thins, fells and moves trees, and keeps forests safe and passable.','forwk:fr-plant, forwk:fr-fell'),
('Route in','Farm or forest school, an apprenticeship, or hired and trained on site.','forwk:uk-ncs, forwk:es-jobs'),
('Licence','A chainsaw certificate in Britain for dangerous cuts; a driving licence.','forwk:uk-ncs'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 to 42 a week in Britain; earlier starts in summer.','forwk:uk-ncs, forwk:fr-plant'),
('Risk','More than twice as many accidents an hour as in farming as a whole (France).','forwk:fr-acc2')],
job=[("A forest that supplies timber is worked at every age. Somebody plants it, thins it, prunes it and in the end cuts it down.",'forwk:fr-plant, forwk:fr-fell'),
('Planting.',"In winter, in lines, at the distance the forester has set. Then comes protection against game: a fence round the plot, or a guard on every tree.",'forwk:fr-plant'),
('Clearing.',"Grass and brush would smother the young trees. Where no machine can get in, the planter clears them with a brush cutter.",'forwk:fr-plant'),
('Thinning and pruning.',"Some trees go in a first thinning, more in a second, so that the rest have room. Young broad-leaved trees are shaped to grow straight. Branches come off up to eight metres high, depending on the age of the stand.",'forwk:fr-plant'),
('Felling.',"The forester has marked the trees. The feller looks at each: does it lean, is it rotten, where are the heavy branches? A notch on the side where it should fall, a cut from behind, wedges. Then the saw stops and the feller walks away along the path cleared beforehand.",'forwk:fr-fell, forwk:us-fall'),
('Machines.',"A harvester grips a trunk, saws it off, strips it and cuts it to length. A forwarder carries the logs to the road. Drivers choose the way so that nothing sinks in or tips over.",'forwk:fr-mach'),
('Upkeep.',"Saws are sharpened and repaired by those who use them. A driver checks oil, grease and worn joints before and after each site, and mends what breaks on the spot.",'forwk:fr-plant, forwk:fr-mach'),
('Counting.',"Felled wood is measured and sorted by quality. The worker can estimate the volume of a standing tree, the density of a stand and the area of a plot.",'forwk:fr-fell, forwk:fr-plant'),
('Fire.',"Crews cut firebreaks, clear brush and help to put fires out. In Portugal they have a job title of their own.",'forwk:pt-jobs, forwk:us-task'),
('Paths and visitors.',"Footpaths, cycle tracks, signs, gates, ditches, camp sites. In American forests the workers also explain the rules on fires and vehicles to visitors.",'forwk:uk-ncs, forwk:us-task')],
people='18/52/32, 50/86/70, 24/62/42, 46/84/64, 24/58/42',reason=(91,13,95,12),why='judging trees, ground and danger; few words, much body',
day=[('6.40.',"November, still dark. Headlamps, diesel, thermos. The map is on the bonnet: plot 14, spruce, 60 marked.",'forwk:fr-fell'),
('7.30.',"First light. Helmet, visor, trousers with cut protection. Sharpen the chain, fifteen strokes a side.",'forwk:fr-fell, forwk:uk-ncs'),
('7.50.',"It leans to the left. Way back cleared behind, on the right. Notch. A shout. Saw. A crack, a rush of air, the ground jumps.",'forwk:us-fall, forwk:fr-fell'),
('9.40.',"Nine down. Trim the branches, flush, one side, roll, the other. Tape, chalk, length on the butt.",'forwk:fr-fell'),
('11.30.',"One tree hangs in its neighbour. Nobody walks under it. Red tape round it, call the machine.",'forwk:us-fall'),
('12.15.',"Soup at the tailgate. The forwarder driver has found a wet hollow and takes the long way.",'forwk:fr-mach'),
('14.45.',"Wind rises, the crowns begin to swing. End of felling. Pile branches, count logs.",'forwk:fr-fell, forwk:nl-wea'),
('16.10.',"Hands smell of resin. Thirty-one trees, all fingers.",'forwk:fr-fell')],
routes=[("Two doors lead in: a course with a certificate, or a contractor who needs hands for the planting season.",'forwk:uk-ncs, forwk:fr-plant'),
('Britain.',"Courses in forestry and tree care at agricultural colleges, an apprenticeship as forest craftsperson at level 3, or a direct application. Volunteering counts as experience. For dangerous work with the chainsaw a certificate of competence is needed.",'forwk:uk-ncs'),
('France.',"Farm schools teach forestry, at school or as an apprenticeship. A planter can become a feller or a climber with further training.",'forwk:fr-plant, forwk:fr-fell'),
('Spain.',"The middle-grade course in the use and care of nature covers harvester driving, chainsaw work, cork stripping, work at height and tree nurseries.",'forwk:es-jobs'),
('Portugal.',"The farm college at Coimbra has two-year courses in forest operations, 20 places, and in the defence of forests, 31.",'farmst:pt-esac'),
('Netherlands.',"The agreement describes the ladder in words. A beginner moves up after one year at the latest, to simple tasks with hand tools. A skilled worker knows forestry and the care of nature.",'forwk:nl-def'),
('Up on the machine.',"A driver learns to handle slopes and sand gently, and picks up hydraulics, electrics and welding on the way. The Spanish course trains harvester and tractor drivers directly.",'forwk:fr-mach, forwk:es-jobs'),
('Learning by season.',"Broad-leaved trees are cut mostly in winter, conifers in summer, planting is winter work. A beginner needs the whole year to have seen all of it.",'forwk:fr-fell, forwk:fr-plant')],
fig1=routes(['Any school\\\\ certificate','Forest school or\\\\ apprenticeship','Season as\\\\ planter','Chainsaw\\\\ certificate','Forestry\\\\ worker','Feller or\\\\ driver','Foreman or\\\\ contractor']),
fig1led='forwk:uk-ncs, forwk:fr-plant, forwk:fr-fell',fig1cap='Usual routes into the forest.',
rt=dict(fr=(r"\loc{CAPA} or \loc{bac pro} in forestry",'2 to 3 years','lower secondary school','farmst:fr-len, forwk:fr-fell'),
nl=(r"\loc{mbo} in forest and nature; practice",'2 to 4 years','school certificate, or none','stappr:nl-roa-bbl3-level, forwk:nl-def'),
es=(r"\loc{Técnico} in the use and care of nature",'middle grade','lower secondary certificate or test','forwk:es-jobs'),
pt=("technical course in forest operations; practice",'2 years; none','secondary school, or test from 23','farmst:pt-esac'),
br=("practice; courses of the rural training service",'on the job','none','farmst:br-senar'),
**{'in':("practice",'on the job','none','farmp:in-month')},
id=("forestry vocational school, or practice",'3 years; none','lower secondary school','scipay:id-hutan'),
sa=("practice",'on the job','none; primary school for the higher class','farmp:sa-ord'),
us=("training on the job",'weeks to months','none, or high school','bls:agricultural-workers'),
uk=("college, apprenticeship or direct",'0 to 2 years','GCSEs for the apprenticeship; chainsaw certificate','forwk:uk-ncs')),
sel=[("Contractors look for people who come back after the first week of rain. Marks matter for the schools, and there mainly in the courses for technicians.",'forwk:fr-plant, farmst:fr-fb'),
('France, forest management.',"The two-year course after school is sought after: 352 applicants for 27 places at Bazas in 2026.",'farmst:fr-fb'),
('Portugal.',"Coimbra opens a forest course when at least 15 students have enrolled.",'farmst:pt-esac'),
('Indonesia.',"The forestry ministry announced 70,000 posts for 2026, from 18 years of age and open to leavers of forestry vocational schools. 60,000 are for forest police and 5,465 for brigades against forest fires.",'scipay:id-hutan'),
('Britain.',"A free virtual work-experience programme and volunteering with the forest and tree charities show whether the work suits.",'forwk:uk-ncs2'),
('What employers ask.',"Balance, strength, stamina for long walks, reading a map, looking after a saw. And caution: knowing when to leave a tree standing.",'forwk:uk-ncs, forwk:fr-fell')],
st=dict(fr=('Bazas, two-year technician course','27 places for 352 applicants (2026)','farmst:fr-fb'),
nl=(r'\loc{mbo} colleges','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=('Farm and forest schools, middle grade','no figure found','forwk:es-jobs'),
pt=('Escola Superior Agrária de Coimbra','20 places forest operations, 31 forest defence','farmst:pt-esac'),
br=('Rural training service','no figure found','farmst:br-senar'),
**{'in':('On the job','--','farmp:in-month')},
id=('State forestry vocational schools','no figure found','scipay:id-hutan'),
sa=('On the job','--','farmp:sa-ord'),
us=('On the job','--','bls:agricultural-workers'),
uk=('Agricultural colleges, level 2 and 3','no figure found','forwk:uk-ncs')),
meas="Pay before tax of forestry workers, or of farm workers where a country has no pay table for the forest. Piece rates and meal allowances are not counted. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Netherlands.',"The forest has its own agreement. A practised worker starts at \\eur{2583.56} a month, a skilled one reaches \\eur{3364.22} after six years, a machine driver \\eur{3527.82}. Another 3.8 per cent is agreed for July 2027.",'forwk:nl-pay, forwk:nl-def'),
('France.',"Forest contractors pay by level. The two lowest have been overtaken by the legal minimum of \\eur{12.51} an hour. A qualified feller gets at least \\eur{12.59}, a highly qualified one \\eur{13.30} to \\eur{13.85}, a foreman from \\eur{14.55}.",'forwk:fr-pay, minw:fr-smic'),
('Portugal.',"Chainsaw operators, forest fire crews and cork strippers stand in the same class, \\eur{980} a month. A forest worker without a speciality gets \\eur{935}.",'forwk:pt-jobs, farmp:pt-anefa'),
('Brazil.',"Paraná sets a minimum of \\brl{2105.34} a month and names forestry workers in it.",'farmp:br-pr'),
('United States.',"The middle for forest and conservation workers was \\usd{43680} in 2025. Machine operators had \\usd{49740} and fallers \\usd{52100}. The best-paid tenth of fallers earned over \\usd{82360}.",'farmp:us-w2'),
('Spain.',"The last table of the Catalan forest agreement found dates from 2022. Its ordinary wages lie below today's legal minimum; only the fire crews are above.",'forwk:es-cat, minw:es-smi'),
('On top.',"Catalan fire crews may get up to \\eur{150} a month more in a month of fighting fires.",'forwk:es-cat'),
('United Kingdom.',"\\gbp{26000} at the start and \\gbp{32000} with experience, says the careers service. The public body Forestry England advertised a permanent post of forest craftsperson at \\gbp{26959} in March 2026, for 37 hours a week.",'forwk:uk-ncs, forwk:uk-fe')],
cond=[('Danger.',"Forests are among the most dangerous places to work, says a report of three United Nations bodies. In French logging 879 cases needed time off in 2024 and five people died, among some 15,000 employees.",'forwk:ilo, forwk:fr-acc'),
('What injures.',"More often a branch than the saw: 16 per cent of the accidents against 11. Whoever is hurt is away for 100 days on average.",'forwk:fr-acc2'),
('How it happens.',"One accident in four happens while a tree is being cut, one in ten on foot, on the way through the wood. Bruises come first, then cuts, then broken bones. Per hour worked, loggers are hurt more than twice as often as people in farm work of all kinds.",'forwk:fr-acc3, forwk:fr-acc2'),
('Planting is safer.',"In French silviculture nobody died in 2024, though 352 cases needed time off.",'forwk:fr-sylv'),
('Weather.',"Rain, heat and frost are part of it. Dutch employers have a rule for days on which no work is possible. A warmer climate brings more storms and more fires.",'forwk:nl-wea, forwk:ilo'),
('Always elsewhere.',"The site changes with every contract, and the drive with it.",'forwk:fr-fell, forwk:fr-plant'),
('Not alone.',"For safety many fellers work in pairs or small teams.",'forwk:fr-fell'),
('Small firms.',"French logging had 797 employers in 2024, and 93 in a hundred had fewer than ten people. Contracts are often short: a third are for a fixed term.",'forwk:fr-firm'),
('Who does it.',"42 million people work with forests and wood worldwide, a quarter of them women. In French logging 94 per cent of the contracts are with men.",'forwk:fao, forwk:fr-acc')],
fig2=moves(['Planter','Feller or\\\\ driver','Foreman','Contractor or\\\\ works manager'],['Tree climber\\\\ in towns','Forest\\\\ ranger','Fire crew','Sawmill or\\\\ timber yard']),
fig2led='forwk:fr-plant, forwk:fr-fell, forwk:uk-ncs',fig2cap='Common moves. Dashed: other work with trees and wood.',
lead=[('Machine driver.',"Many leave the saw for the cab, with its heating and its price tag. Drivers need to know hydraulics as well as trees.",'forwk:fr-mach'),
('Foreman.',"In the Dutch agreement a leader of three to seven people stands in group IV, of more in group V, up to \\eur{3705.16} a month.",'forwk:nl-pay, forwk:nl-def'),
('One\'s own firm.',"French fellers become forest contractors or timber merchants once they have learned to run a business.",'forwk:fr-fell'),
('Ranger or manager.',"In Britain experience leads to supervisor, works manager or ranger.",'forwk:uk-ncs'),
('New tools.',"New machines and robots replace some jobs, potentially with safer ones, and may bring risks of their own. The three United Nations bodies ask for training throughout working life.",'forwk:ilo'),
('Into town.',"Planters who like height train as climbers and look after trees in streets and gardens.",'forwk:fr-plant')],
rel=[r"\textbf{Forester} (\cref{ch:forester}): marks the trees and plans the forest.",r"\textbf{Arborist} (\cref{ch:arborist}): the single tree, often above a roof.",
r"Agricultural machinery technician (Book 2): repairs the harvester.",r"\textbf{Farm worker} (\cref{ch:farm-worker}): fields and animals, often on the next plot."],
prompt="""A forestry worker of about thirty, of South American appearance, in helmet with raised visor, ear protection and work trousers, kneels beside the trunk of a felled spruce in a cool autumn forest and measures it with a tape; a chainsaw,
switched off, lies on the moss. Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('uk-ncs2','United Kingdom, forestry worker: free virtual work experience for students; volunteering with Trees for Cities, The Tree Council, Forestry England, National Trust, Woodland Trust','list','text','UK-NCS-FOR')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
