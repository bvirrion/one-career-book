from h import *
from fin import fin
S='arborist'; p='arbor'
c=C(S,p,'arborist',74,intro="Pay counts from the first paid year in a tree crew. Shared rows: `farmp`, `farmst`, `minw`, `forwk`.\nCodes (not printed): O*NET-SOC 37-3013.00; ISCO-08 6113; SOC 2020 9112, 5119; ROME A1201; CBO 6220.\nNot read: dda.gov.in, cgit.labour.gov.in, ndmc.gov.in (certificate or connection errors); hse.gov.uk/treework/safety-topics (404); the list of fatalities by name was not opened.")
s=c.src; r=c.row
s('FR-LAV-ELAG','L\'Aventure du vivant (French Ministry of Agriculture), job page, tree climber and pruner','https://www.laventureduvivant.fr/metiers/elagueur')
s('FR-FC-41391','France compétences, RNCP41391, certificate of specialisation Arboriste grimpeur','https://www.francecompetences.fr/recherche/rncp/41391/')
s('FR-PAY26','Landscape firms (IDCC 7018), pay scales 2026','https://www.juristique.org/conventionnel/salaires-entreprises-paysage-2026')
s('NL-CAO-HOV','Agreement for landscape gardeners (Hoveniersbedrijf), 1 October 2024 to 30 June 2026, tables of 1 January 2026','https://www.fnv.nl/getmedia/2e0efde2-daa5-485b-b4a2-7184f0ae7cbe/506-hoveniersbedrijf-in-nederland-cao-01-10-2024-tm-30-06-2026-v10062025.pdf?ext=.pdf')
s('ES-BOE-2227','BOE-A-2026-2227, State gardening agreement 2025--2030','https://www.boe.es/boe/dias/2026/01/30/pdfs/BOE-A-2026-2227.pdf')
s('ES-AGAJ0109','Lanbide, sheet of the professional certificate AGAJ0109, ornamental trees and palms','https://web.lanbide.eus/descargas/egailancas/certificados/ficha/AGAJ0109_FIR.pdf')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: ANEFA and SETAAB','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('UK-NCS-TREE','National Careers Service, tree surgeon','https://nationalcareers.service.gov.uk/job-profiles/tree-surgeon')
s('UK-HSE-TREE','Health and Safety Executive, treework','https://www.hse.gov.uk/agriculture/experience/treework.htm')
s('UK-AFAG41','AFAG paper 41/01, analysis of accident reports in forestry and arboriculture, December 2022','https://www.confor.org.uk/media/3424567/analysis-of-riddor-incidents-and-initial-notifications-involving-injuries-in-forestry-and-arboriculture-december-2022.pdf')
s('US-ONET-TREE','O*NET OnLine, Tree Trimmers and Pruners','https://www.onetonline.org/link/summary/37-3013.00')
s('ID-SIDO','InfoPublik, district of Sidoarjo, free pruning of dangerous trees, 4 September 2026','https://infopublik.id/kategori/nusantara/987300/antisipasi-pohon-tumbang-dlhk-sidoarjo-buka-layanan-pemangkasan-gratis')
s('ID-JATENG-UMK26','Government of Central Java, minimum wages 2026 of the province and its districts','https://jatengprov.go.id/publik/gubernur-ahmad-luthfi-tetapkan-ump-jawa-tengah-2026-rp2-327-38607/')
s('IP-SA-WAGE','Ministry of Human Resources, pay table of government wage earners','https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf')
r('fr-job','France, tree climber: judges age, health and strength of the tree and its surroundings, writes a method, prepares equipment; shaping, upkeep, health, architectural pruning; reaches the crown with a throw bag, ropes, ladder or platform; care of wounds, felling, cabling of old trees; always with a second person on the ground; daily travel; sap in spring, leaf fall in autumn, wind, frost, snow, drought','list','text','FR-LAV-ELAG')
r('fr-job2','France, tree climber: fit, no fear of heights, calm; knows the plants, detects disease and defects, gives advice; next steps team leader, works manager, manager of a town\'s trees, technician for urban trees, own firm','list','text','FR-LAV-ELAG')
r('fr-rncp','France, certificate Arboriste grimpeur, level 4: diagnosis, plan of work, pruning and cabling, dismantling and directional felling, rescue of a colleague; attention to nests and protected species; work always in pairs, each able to rescue the other in the tree; assessed in real working situations; by apprenticeship or continuing training, not as a full-time pupil; test of prerequisites by the centre','4','level','FR-FC-41391')
r('fr-firms','France, firms doing tree work outside forestry: 6,736 in 2017, near 50 per cent more in 11 years; 23 per cent mainly tree work; 22 per cent with apprentices; 74 per cent work for private people, 15 for firms, 9 for public bodies, 2 for large clients such as the railway and the power grid','6736; 50; 23; 22; 74; 15; 9; 2','firms; per cent','FR-FC-41391')
r('fr-pay','France, landscape firms 2026, an hour: O1 12.12; O2 12.18; O3 12.30; O4 12.59; O5 12.95; O6 13.56; site managers TAM1 to TAM4 2,242, 2,352, 2,535, 2,756 a month','12.12-13.56; 2242-2756','EUR an hour; EUR a month','FR-PAY26')
r('nl-def','Netherlands, landscape agreement, groups: assistant tree worker II, tree worker (boomverzorger) III, all-round tree worker V, foreman of tree workers VI; one step more each year on 1 January; 37 hours a week, 1,930 a year','II; III; V; VI; 37; 1930','groups; hours','NL-CAO-HOV')
r('nl-pay','Netherlands, same agreement, a month from 1 January 2026: II step 1 2,616.76; III steps 1 to 9 2,817.80, 2,870.88, 2,923.95, 2,978.63, 3,034.93, 3,091.22, 3,149.12, 3,208.63, 3,268.13; V 3,149.12 to 3,720.08; VI 3,391.98 to 4,006.36','2616.76; 2817.80-3268.13; 3149.12-3720.08; 3391.98-4006.36','EUR a month','NL-CAO-HOV')
r('nl-wea','Netherlands, landscape agreement: leader and worker judge together whether the weather allows the work; if it does not, the employer goes on paying; at most 9.5 hours a day with travel, without overtime','9.5','hours','NL-CAO-HOV')
r('es-pay','Spain, state gardening agreement 2026, base a month: assistant gardener 1,249.48; skilled gardener (oficial) 1,371.12; foreman 1,433.70; seniority of skilled workers 26.86 after 2 years, 74.45 after 6, 130.31 after 10; 15 payments of base and seniority; a further payment of 450 a year','1249.48; 1371.12; 1433.70; 26.86; 130.31; 15; 450','EUR a month','ES-BOE-2227')
r('es-yr','Calculation from arbor:es-pay, 15 payments without the 450: assistant 18,742.20; skilled 20,566.80; with 26.86 20,969.70; with 130.31 22,521.45','18742.20; 20566.80; 20969.70; 22521.45','EUR a year','ES-BOE-2227')
r('es-job','Spain, same agreement: the pruner (podador) is a skilled gardener who in the pruning season prunes and cleans all kinds of trees and palms by climbing or with machines and looks after the machines; work with the feet more than one metre up counts as dangerous, 14.42 a day more in 2026; at most 1,700 hours a year; a month of holiday','1; 14.42; 1700','metre; EUR a day; hours','ES-BOE-2227')
r('es-cert','Spain, certificate of the state employment system for ornamental trees and palms, level 3: 510 hours, among them 110 of work at height (40 climbing, 70 pruning) and 80 of practice; jobs: arborist, specialist in pruning at height, manager of trees and palms','510; 110; 40; 70; 80','hours','ES-AGAJ0109')
r('es-gear','Spain, state gardening agreement: two complete sets of work clothes a year, summer and winter, shoes included; signs, barriers, reflective clothing and other protection','2','sets','ES-BOE-2227')
r('pt-pay','Portugal, contractors for forestry, farming and environment 2026: gardeners and tree pruners 938 a month','938','EUR a month','PT-BTE26')
r('uk-ncs','United Kingdom, tree surgeon: 25,000 at the start, 37,000 with experience; 40 to 45 hours, weekends at short notice; university, college, arborist apprenticeship level 2 or forest craftsperson level 3, near two years; or start as a ground worker; certificate of competence for hazardous chainsaw work','25000; 37000; 40-45; 2','GBP a year; hours; years','UK-NCS-TREE')
r('uk-ncs2','United Kingdom, tree surgeon: pests, disease, damaged and unstable trees; climbing, felling, stumps; planting; fallen trees on roads, tracks and power lines; survey reports for clients; parks, streets, woods, railways; supervisor, arboricultural officer, own business, forestry management, climbing instructor','list','text','UK-NCS-TREE')
r('uk-min',f'Calculation from minw:uk-nlw, 40 hours a week and 52 weeks: 12.71 x 2,080',f'{12.71*2080:.2f}','GBP a year','UK-NCS-TREE')
r('uk-hse','Great Britain: 49 deaths in tree work in ten years','49','deaths','UK-HSE-TREE')
r('uk-afag','Great Britain, arboriculture, reported accidents 2016/17 to 2020/21, a selection and not a full count: 521, of them 5 deaths and 187 specified injuries; causes: moving machinery 23 per cent, falling objects 22, falls from height 17; falls caused 36 per cent of the specified injuries; most of these injuries were fractures (86 per cent)','521; 5; 187; 23; 22; 17; 36; 86','cases; per cent','UK-AFAG41')
r('uk-afag2','Great Britain, first notices of deaths in tree work, December 2020 to 2022: 15, of them 12 with a falling branch or tree on a chainsaw operator; one from an overhead power line','15; 12; 1','deaths','UK-AFAG41')
r('uk-ncs3','United Kingdom, tree surgeon: no apprenticeship vacancy in England listed on the day of access; volunteering with The Tree Council, Forestry England, Woodland Trust','0','vacancies','UK-NCS-TREE')
s('UK-HSE-TW','Health and Safety Executive, tree work, topics','https://www.hse.gov.uk/treework/index.htm')
r('uk-hse2','Great Britain, health topics of tree work: hearing loss from noise, vibration; aerial work, chainsaws, machinery','list','text','UK-HSE-TW')
r('us-task','United States, tree trimmers: climb with hooks and belts, bucket trucks, saws; lower branches by rope; clear power lines, remove limbs from wires; chippers, stump grinders; cable and brace; spray, feed, water; inspect for disease; advise the public; estimate the value of trees and plan budgets; train others','list','text','US-ONET-TREE')
r('id-sido','Indonesia, district of Sidoarjo, September 2026: two teams of ten, each with a lift truck and a lorry; free pruning on request after a visit to the tree; main roads first; more care near power lines; many reports from people and villages','2; 10','teams; people','ID-SIDO')
a=2607790; ids=[round(a*x) for x in (1.0315,1.0640,1.1677)]
r('id-min',f'Indonesia, Central Java, minimum wage 2026 of the district of Magelang, {a:,} a month; times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'{a}-{ids[2]}','IDR a month','ID-JATENG-UMK26')
four(c,'fr',(12.51,12.59,12.95,13.56),'hour',1820,2026,'SEEE',('arbor:fr-pay minw:fr-smic','arbor:fr-pay','arbor:fr-pay','arbor:fr-pay'),'Agreement of landscape firms; at the start the legal minimum, above levels O1 to O3.',('','level O4 assumed','level O5 assumed','level O6 assumed'),desc=('','level O4 (arbor:fr-pay), assumed for a certified climber','level O5, assumed','level O6, assumed'),src='FR-PAY26',unit='EUR an hour')
four(c,'nl',(2616.76,(2870.88,2923.95),3034.93,3268.13),'month',12,2026,'AAAA','arbor:nl-pay arbor:nl-def','Landscape agreement, assistant at the start, then tree worker, group III; holiday allowance left out.')
four(c,'es',(18742.20,20566.80,20969.70,22521.45),'year','',2026,'AAAA','arbor:es-yr arbor:es-pay','State gardening agreement, assistant at the start, then skilled gardener; danger bonus left out.')
four(c,'pt',(938,)*4,'month',14,2026,'AAAA','arbor:pt-pay farmp:pt-anefa','Agreement of forest and farm contractors, gardeners and tree pruners; 14 payments, meal allowance left out.')
four(c,'br',(2105.34,2105.34,(2181.63,2443),2972),'month',13,2026,'SSEE',('farmp:br-pr','farmp:br-pr','farmp:br-pr farmp:br-cna','farmp:br-cna'),'Regional minimum of Paraná for forestry workers.',('','','from the services minimum to the self-employed in agribusiness','mean of employees in agribusiness'),desc=('','','from the regional minimum for services (farmp:br-pr) to the mean of the self-employed in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12636,13962),(12896,15262),(13988,16562),(15262,18330)),'month',12,2026,'EEEE',('farmp:in-month minw:in-agri',)*4,'Legal minimum for farm work in the central sphere, 26 days a month.',('unskilled class assumed','semi-skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('unskilled class of the farm minimum (farmp:in-month), assumed for a ground worker','semi-skilled class, assumed','skilled class, assumed for a climber','highly skilled class, assumed for a crew leader'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,)+tuple(ids),'month',12,2026,'SEEE',('arbor:id-min',)*4,'Legal minimum of the district of Magelang, first year of work.',('',)+('minimum of the district times the seniority of the civil service',)*3,desc=('',)+('minimum of the district (arbor:id-min) times the seniority growth of the civil service',)*3,src='ID-JATENG-UMK26',unit='IDR a month')
four(c,'sa',(3000,3250,(3560,3890),4280),'month',12,2026,'EEEE',('farmp:sa-ordp farmp:sa-ord',)*4,'Pay table of government wage earners, ordinary group; for Saudi nationals only.',('class A assumed','class A after two years, assumed','class B assumed','class C assumed'),desc=('class A (farmp:sa-ordp), assumed as for farm workers','class A after two years, assumed','class B, at the start and after two years, assumed','class C at the start, assumed'),src='IP-SA-WAGE',unit='SAR a month')
four(c,'us',(37940,44840,50960,63900),'year','',2025,'EEEE',('farmp:us-w3',)*4,'National wages of tree trimmers and pruners.',('10th percentile','25th percentile','median','75th percentile'),desc=('10th percentile of tree trimmers (farmp:us-w3)','25th percentile','median','75th percentile'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(26436.80,(26436.80,31000),(31000,37000),37000),'year','',2026,'SEEE',('arbor:uk-min minw:uk-nlw','arbor:uk-min arbor:uk-ncs','arbor:uk-ncs','arbor:uk-ncs'),'Legal minimum for 40 hours a week, then the careers service.',('','from the legal minimum to the middle of the careers service range','upper half of the careers service range','experienced, careers service'),desc=('','from the legal minimum (arbor:uk-min) to the middle of the careers service range (arbor:uk-ncs)','upper half of the careers service range','experienced pay by the careers service'),src='UK-NCS-TREE',unit='GBP a year')
d=dict(slug=S,title='Arborist',no=74,prefix=p,codes='O*NET-SOC 37-3013.00; ISCO-08 6113; SOC 2020 9112, 5119; ROME A1201; CBO 6220',art='an arborist',plural='arborists',
img='arborist-crown',cap='Nobody climbs without a second person on the ground.',
glance=[('The job','Prunes, secures and takes down trees where people live, on a rope or from a lift.','arbor:fr-job, arbor:us-task'),
('Route in','Ground work first, then a climbing certificate; apprenticeships.','arbor:uk-ncs, arbor:fr-rncp'),
('Licence','Proof of chainsaw competence in Britain; elsewhere set by firms and safety law.','arbor:uk-ncs, arbor:fr-rncp'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 to 45 a week, more after a storm.','arbor:nl-def, arbor:uk-ncs'),
('Employers','Tree and landscape firms, towns, power and rail contractors; many work for themselves.','arbor:fr-firms, arbor:fr-job')],
job=[("The arborist looks after trees that stand among people: in gardens, streets and parks. The work is to keep them sound and safe, and to take them down, often piece by piece, when that is no longer possible.",'arbor:fr-job, arbor:fr-rncp'),
('Looking first.',"What species, what age, which wounds, which fungus at the foot? What lies underneath: a greenhouse, a road, a power line? Only then comes the plan.",'arbor:fr-job, arbor:fr-rncp'),
('Getting up.',"A small weighted bag on a thin line flies over a fork and pulls the climbing rope behind it. Where a lorry can stand, a lifting platform does the same job.",'arbor:fr-job, arbor:us-task'),
('Pruning.',"Young trees are shaped, roads, pavements and wires are kept clear, low and dead branches go. The aim is always the same: as little harm to the tree as possible, and a shape that suits the place.",'arbor:fr-job, arbor:fr-rncp'),
('Cabling.',"Heavy limbs of an old or weakened tree can be held by cables. The systems are checked and replaced over the years.",'arbor:fr-job, arbor:fr-rncp'),
('Taking down.',"Where there is no room to fell, the tree comes down in pieces, branch by branch on a rope, then the trunk in sections.",'arbor:fr-rncp, arbor:us-task'),
('Three looks.',"The French certificate asks for three examinations of every tree: at the first visit, on the day of work from the ground, and a last one up in the crown.",'arbor:fr-rncp'),
('Clearing.',"Branches go through the chipper, logs onto the lorry, the stump under the grinder. The site is raked clean.",'arbor:us-task, arbor:uk-ncs2'),
('Tree care.',"Watering, feeding, spraying against disease, planting and moving trees: in the United States these belong to the trade as well.",'arbor:us-task'),
('Advice.',"What a customer asks for is not always good for the tree. Arborists argue for a plan that suits both, write survey reports, and look for nests and protected species before they start.",'arbor:fr-job2, arbor:uk-ncs2, arbor:fr-rncp')],
people='30/66/46, 42/78/60, 40/76/58, 32/72/50, 22/58/38',reason=(94,13,98,12),why='reading the tree and picturing how a branch will swing',
day=[('7.15.',"Yard. Ropes run through the fingers, metre by metre, looking for a cut. Two saws, fuel, helmet, the chipper on the hook.",'arbor:fr-rncp'),
('8.00.',"A copper beech over a school roof. One walk around it. A bracket fungus on the north side. Hm.",'arbor:fr-job, arbor:fr-rncp'),
('8.25.',"The mallet says hollow, but only a hand's width. Plan stays, lighter crown, no climbing above the second fork.",'arbor:fr-rncp'),
('8.50.',"First throw misses. Second throw misses. Children at the window hold up marks out of ten.",'arbor:fr-job'),
('9.10.',"Up. From here the whole town is roofs and pigeons. Saw on, saw off, branch on the rope. ``Coming down!''",'arbor:us-task, arbor:fr-rncp'),
('12.30.',"Soup from the flask. The wind has turned. Is it still under the limit? They measure. One more hour.",'arbor:fr-job'),
('14.00.',"On the ground: chipper, rakes, a neighbour who wants the logs. And the chips. And a quotation.",'arbor:us-task, arbor:uk-ncs2'),
('16.20.',"Telephone. An ash across the road by the station. Everything back into the van.",'arbor:uk-ncs2, arbor:uk-ncs')],
routes=[("Most crews let people begin on the ground: dragging branches, feeding the chipper, watching the climber. Going up comes with training.",'arbor:uk-ncs'),
('Certificate after a first diploma.',"The French certificate for climbing arborists is taken as an apprentice or as a working adult, never as a full-time pupil. The training centre tests first whether the candidate is ready for it.",'arbor:fr-rncp'),
('Apprenticeship.',"British arborist apprenticeships last about two years. Many who join them have GCSEs in English and maths.",'arbor:uk-ncs'),
('Agricultural college.',"College courses in arboriculture and forestry, and T Levels in land management, lead to the same crews.",'arbor:uk-ncs'),
('Course by the hour.',"The Spanish state certificate for ornamental trees and palms has 510 hours. Forty of them teach climbing, seventy pruning at height.",'arbor:es-cert'),
('Gardener first.',"In Spain the pruner is by agreement a skilled gardener who climbs in the pruning season.",'arbor:es-job'),
('University.',"A foundation degree or a degree in arboriculture opens the door to town tree offices and consultancy.",'arbor:uk-ncs, arbor:uk-ncs2'),
('From the forest.',"British courses in forestry, countryside or woodland management also lead to tree surgery.",'arbor:uk-ncs'),
('What is learned.',"Species and their biology, diseases and defects, knots and ropes, saws, directional felling, and how to bring an injured colleague down from the crown.",'arbor:fr-job2, arbor:fr-rncp')],
fig1=routes(['Secondary\\\\ school','College or\\\\ first diploma','Ground\\\\ worker','Climbing\\\\ certificate','Arborist','Crew\\\\ leader','Own\\\\ firm']),
fig1led='arbor:uk-ncs, arbor:fr-rncp, arbor:fr-job2',fig1cap='Usual routes into the crown.',
rt=dict(fr=(r"\loc{Certificat de spécialisation Arboriste grimpeur}",'apprenticeship','a first diploma and a test','arbor:fr-rncp'),
nl=("training while working in a landscape or tree firm",'in steps','lower secondary school','arbor:nl-def'),
es=("state certificate for ornamental trees and palms",'510 hours','upper secondary school or a certificate','arbor:es-cert'),
pt=("technical course in forest operations; practice",'2 years; none','secondary school, or test from 23','farmst:pt-esac'),
br=("practice; courses of the rural training service",'on the job','none','farmst:br-senar'),
**{'in':("practice in a garden or tree crew",'on the job','none','minw:in-agri')},
id=("practice in a crew of the town or district",'on the job','none','arbor:id-sido'),
sa=("practice; intermediate or vocational school",'3 years','primary school','cropf:sa-mc'),
us=("on-the-job training in a tree firm",'in steps','none by law','arbor:us-task'),
uk=("arborist apprenticeship, level 2; college",'2 years','some GCSEs','arbor:uk-ncs')),
sel=[("No list of applicants and places was found for arborist courses in the ten countries. What is published are the conditions.",'arbor:fr-rncp'),
('France.',"Candidates are assessed on real sites. Safe working is a condition without which nothing counts, whatever the quality of the cuts.",'arbor:fr-rncp'),
('What the assessors watch.',"How the tree is judged, how rope and rescue gear are chosen and checked, how the plan is shared with the crew, how economically the climber moves from one place to the next.",'arbor:fr-rncp'),
('Spain.',"The state certificate stands at level 3 of the national system, which asks for upper secondary school or an earlier certificate.",'arbor:es-cert'),
('Firms that train.',"Of the French firms that do tree work, 22 per cent have apprentices. There were 6,736 such firms in 2017, half as many again as eleven years before.",'arbor:fr-firms'),
('Fitness and nerve.',"Balance, strength, concentration and calm at a height are named by the French and the British career services alike.",'arbor:fr-job2, arbor:uk-ncs'),
('Portugal.',"The forest course at Coimbra, a neighbour of this trade, has 20 places and opens with at least 15 students.",'farmst:pt-esac'),
('Britain.',"On the day this page was checked, the careers service listed no open arborist apprenticeship in England. Voluntary days with tree charities are its advice to newcomers.",'arbor:uk-ncs3')],
st=dict(fr=('Agricultural training centres','no figure found','arbor:fr-rncp'),
nl=('Firms, with day release at a college','no figure found','arbor:nl-def'),
es=('Centres of the state employment system','510 hours; no figure for places found','arbor:es-cert'),
pt=('Escola Superior Agrária de Coimbra','20 places in forest operations','farmst:pt-esac'),
br=('Rural training service','no figure found','farmst:br-senar'),
**{'in':('none found','--','minw:in-agri')},
id=('District services','--','arbor:id-sido'),
sa=('Vocational and intermediate schools','no figure found','cropf:sa-mc'),
us=('Tree firms','--','arbor:us-task'),
uk=('Colleges and apprenticeship firms','no figure found','arbor:uk-ncs')),
meas="Pay before tax of employed arborists. The income of those who work for themselves is not published in the sources read. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('The Netherlands.',"The landscape agreement has rungs for tree workers of its own: assistant, tree worker, all-round tree worker, foreman. A tree worker rises by one step each January, from \\eur{2817.80} to \\eur{3268.13} a month; the all-round group reaches \\eur{3720.08}.",'arbor:nl-def, arbor:nl-pay'),
('Spain.',"A skilled gardener who prunes has a base of \\eur{1371.12} a month, 15 times a year. With the feet more than a metre above the ground, \\eur{14.42} a day comes on top.",'arbor:es-pay, arbor:es-job'),
('France.',"The scale of the landscape firms runs from \\eur{12.12} to \\eur{13.56} an hour for workers, so its lowest three levels lie under the legal minimum of \\eur{12.51}. Site managers begin at \\eur{2242} a month.",'arbor:fr-pay, minw:fr-smic'),
('United Kingdom.',"The careers service gives \\gbp{25000} to \\gbp{37000}. At 40 hours a week the lower figure is less than the legal minimum of April 2026.",'arbor:uk-ncs, arbor:uk-min'),
('United States.',"The middle tree trimmer earned \\usd{50960} in 2025, the top tenth over \\usd{80310}. Groundskeepers, by comparison, stand at \\usd{39150}.",'farmp:us-w3'),
('Brazil.',"Paraná sets \\brl{2105.34} a month as the least for forestry workers without an agreement of their own, well above the national minimum.",'farmp:br-pr, minw:br-sm'),
('Portugal.',"\\eur{938} a month, 14 times a year, with no step for experience.",'arbor:pt-pay'),
('Weak spots.',"The Indian, Indonesian and Saudi rows are legal minima or general public scales, because no pay for tree workers was found there.",'farmp:in-month, arbor:id-min, farmp:sa-ord')],
cond=[('Risk.',"Britain counted 49 deaths in tree work within ten years. In a sample of 521 reported accidents, moving machines caused 23 per cent, falling objects 22 and falls 17.",'arbor:uk-hse, arbor:uk-afag'),
('Under the tree.',"Of 15 deaths first reported between the end of 2020 and 2022, 12 were chainsaw operators hit by a branch or a tree. One death came from an overhead power line.",'arbor:uk-afag2'),
('Never alone.',"French crews always work in pairs, and each of the two must be able to fetch the other out of the tree.",'arbor:fr-rncp'),
('Power lines.',"Around wires everything goes more slowly. The Indonesian district of Sidoarjo gives such trees extra time and sends two crews of ten with lift trucks.",'arbor:id-sido'),
('Injuries.',"Of the serious injuries in the British sample 86 per cent were broken bones. More than a third came from falls.",'arbor:uk-afag'),
('Bad weather.',"In the Netherlands the crew and its leader decide together whether the weather allows work. If it does not, pay goes on.",'arbor:nl-wea'),
('Seasons.',"Rising sap, nesting birds, frost, wind and drought all move the calendar.",'arbor:fr-job, arbor:fr-rncp'),
('Clothes and gear.',"Two full sets of work clothes a year, one for summer and one for winter, are the employer's duty in the Spanish agreement.",'arbor:es-gear'),
('Hours.',"37 a week in the Dutch agreement, 1,700 a year at most in the Spanish one, 40 to 45 a week in Britain with weekend calls at short notice.",'arbor:nl-def, arbor:es-job, arbor:uk-ncs'),
('Body.',"Noise and vibration from saws and chippers are the health topics the British authority names. Loading branches and logs is part of every job.",'arbor:uk-hse2, arbor:uk-ncs2')],
fig2=moves(['Ground\\\\ worker','Climber','Crew\\\\ leader','Own firm'],['Town tree\\\\ officer','Tree\\\\ inspector','Forestry','Climbing\\\\ instructor']),
fig2led='arbor:fr-job2, arbor:uk-ncs2',fig2cap='Common moves. Dashed: other work with trees or ropes.',
lead=[('Crew leader, then works manager.',"The usual ladder in French firms. The works manager visits customers, writes offers and plans several crews.",'arbor:fr-job2'),
('Own firm.',"About three quarters of the French tree firms work for private customers. Only 23 per cent live mainly from trees; the others also plant and maintain gardens.",'arbor:fr-firms, arbor:fr-job2'),
('Town trees.',"Towns employ arboricultural officers and tree technicians who keep the register, inspect and decide.",'arbor:fr-job2, arbor:uk-ncs2'),
('Consultant.',"Inspecting trees and writing survey reports for clients.",'arbor:uk-ncs2'),
('Public contracts.',"Railways, power grids and towns buy tree work too, though they make up a small share of the customers of French firms.",'arbor:fr-firms'),
('Sideways.',"Forestry, or teaching people to climb trees for pleasure.",'arbor:uk-ncs2')],
rel=[r"\textbf{Forestry worker} (\cref{ch:forestry-worker}): the same saw, in the forest.",r"\textbf{Forester} (\cref{ch:forester}): decides about whole stands.",
r"\textbf{Gardener and groundskeeper} (this book): what grows below the crown.",r"\textbf{Landscape gardener} (this book): plants the tree in the first place.",
r"\textbf{Plant scientist} (\cref{ch:plant-scientist}): how plants grow and what makes them ill."],
prompt="""An arborist of about thirty, of West African appearance, in a plain orange helmet, sits in a climbing harness on a rope high in the bare crown of a large beech and looks down to a colleague on the ground; roofs of a small town in soft morning light behind.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
