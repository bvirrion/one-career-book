from h import *
from fin import fin
S='landscape-gardener'; p='lscap'
c=C(S,p,'landscape gardener',76,intro="Pay counts from the first paid year in a landscape firm. Shared rows: `farmp`, `minw`, `scipay`, `indpay`.\nCodes (not printed): O*NET-SOC 37-3011.00, 37-1012.00; ISCO-08 6113, 7112; SOC 2020 5113; ROME A1203; CBO 6220-10.\nNot read: osha.gov/landscaping (403), findajob.dwp.gov.uk (errors), pages with a French classification of the branch (404).")
s=c.src; r=c.row
PS='https://dossier.parcoursup.fr/Candidats/public/fiches/afficherFicheFormation?g_ta_cod='
s('FR-UNEP24','Unep, key figures 2024 of the landscape firms, Normandy, with national totals','https://documents.lesentreprisesdupaysage.fr/pub/documents/UNEPCC24-REGIONS-2024-Normandie.pdf')
s('FR-UNEP24NA','Unep, key figures 2024 of the landscape firms, Nouvelle-Aquitaine','https://draaf.nouvelle-aquitaine.agriculture.gouv.fr/IMG/pdf/unep_chiffres_cles_2024_nouvelle-aquitaine.pdf')
s('FR-LAV-MACON','L\'Aventure du vivant, job page, landscape mason','https://www.laventureduvivant.fr/metiers/macon-du-paysage')
s('FR-LAV-CHEFP','L\'Aventure du vivant, job page, landscape crew leader','https://www.laventureduvivant.fr/metiers/chef-dequipe-paysagiste')
s('FR-PAY26','Landscape firms (IDCC 7018), pay scales 2026','https://www.juristique.org/conventionnel/salaires-entreprises-paysage-2026')
s('FR-PS26-AP-ANGERS','Parcoursup, BTSA Aménagements paysagers, Angers Le Fresne (session 2026)',PS+'5922')
s('FR-PS26-AP-ANTIBES','Parcoursup, BTSA Aménagements paysagers, Antibes (session 2026)',PS+'2247')
s('FR-PS26-AP-RODILHAN','Parcoursup, BTSA Aménagements paysagers, Rodilhan near Nîmes (session 2026)',PS+'3983')
s('FR-PS26-AP-EVREUX','Parcoursup, BTSA Aménagements paysagers, Évreux (session 2026)',PS+'3702')
s('FR-MSA-CTN4','MSA, accidents and diseases at work, landscape firms and farm contractors, 2020--2024','https://statistiques.msa.fr/wp-content/uploads/2026/03/Rapport-CTN-4-2020-2024.pdf')
s('NL-CAO-HOV','Agreement for landscape gardeners (Hoveniersbedrijf), 1 October 2024 to 30 June 2026, tables of 1 January 2026','https://www.fnv.nl/getmedia/2e0efde2-daa5-485b-b4a2-7184f0ae7cbe/506-hoveniersbedrijf-in-nederland-cao-01-10-2024-tm-30-06-2026-v10062025.pdf?ext=.pdf')
s('ES-BOE-2227','BOE-A-2026-2227, State gardening agreement 2025--2030','https://www.boe.es/boe/dias/2026/01/30/pdfs/BOE-A-2026-2227.pdf')
s('PT-BTE26','Boletim do Trabalho e Emprego no. 26 of 15 July 2026: ANEFA and SETAAB','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('US-CSLB-FF','Contractors State License Board of California, Fast Facts, choosing the right landscaper, 2025','https://www.cslb.ca.gov/Resources/GuidesAndPublications/Fast_Facts-Landscaping_2025.pdf')
s('US-CSLB-REQ','Contractors State License Board of California, before applying for a license','https://www.cslb.ca.gov/Contractors/Applicants/Contractors_License/Exam_Application/Before_Applying_For_License.aspx')
s('US-ONET-LIC','O*NET OnLine, licence details, landscaping contractor, California','https://www.onetonline.org/link/licenseinfo?id=06-6998')
s('US-ONET-SUPL','O*NET OnLine, supervisors of landscaping, lawn service and groundskeeping workers','https://www.onetonline.org/link/summary/37-1012.00')
s('UK-NCS-LAND','National Careers Service, landscaper','https://nationalcareers.service.gov.uk/job-profiles/landscaper')
r('fr-unep','France 2024: 33,550 landscape firms, 8.5 billion euros of sales, 140,300 people at work','33550; 8.5; 140300','firms; EUR bn; persons','FR-UNEP24')
r('fr-norm','France, Normandy 2024: private customers 48 % of sales, firms 27, public contracts 24; creation of gardens 51 %, upkeep 47; 3.2 employees a firm; 11 % women; mean age of employees 34, of heads of firms 41.5; 40 % of firms report trouble finding permanent staff; 87 % open-ended contracts','48; 27; 24; 51; 47; 3.2; 11; 34; 41.5; 40; 87','%; persons; years','FR-UNEP24')
r('fr-na','France, Nouvelle-Aquitaine 2024: 58 % creation, 39 upkeep; 2.5 employees a firm; 13 % women; 75 % of jobs on site; 44 % of firms report trouble finding permanent staff','58; 39; 2.5; 13; 75; 44','%; persons','FR-UNEP24NA')
r('fr-macon','France, landscape mason: levels, pegs and digs, also with a digger; drains, sewers, sprinklers, cable ducts; topsoil and surfaces; low walls, stairs, paths of slabs, cobbles, stone or exposed concrete; ponds, waterfalls; pergolas, screens, decks, fences; lighting; reads site plans; careful finish; heavy materials; site reports, advice to customers','list','text','FR-LAV-MACON')
r('fr-chef','France, landscape crew leader: reads plans, shares out tasks, checks supplies and quality of plants, writes daily reports and hours, helps with the bill; plants, sows, light masonry, sprinklers; advises on plants; next: site manager, works manager, technical sales, own firm','list','text','FR-LAV-CHEFP')
r('fr-pay','France, landscape firms 2026, an hour: O1 12.12; O2 12.18; O3 12.30; O4 12.59; O5 12.95; O6 13.56; site managers TAM1 to TAM4 2,242, 2,352, 2,535, 2,756 a month','12.12-13.56; 2242-2756','EUR an hour; EUR a month','FR-PAY26')
r('fr-bts','France, BTSA Aménagements paysagers, two years after secondary school: plants, building techniques, running and costing of sites, share in a design project; at Angers 14 weeks of placement in three periods, city nature, computer drawing','2; 14; 3','years; weeks','FR-PS26-AP-ANGERS')
r('fr-ps1','France, Parcoursup 2026, Angers, landscape BTSA: places; applicants; could receive an offer; chose to enrol','32; 445; 231; 38','places; candidates','FR-PS26-AP-ANGERS')
r('fr-ps2','France, Parcoursup 2026, Antibes, landscape BTSA: places; applicants; ranked; could receive an offer; chose to enrol','32; 280; 234; 186; 26','places; candidates','FR-PS26-AP-ANTIBES')
r('fr-ps3','France, Parcoursup 2026, Rodilhan near Nîmes, landscape BTSA: places; applicants; ranked; could receive an offer; chose to enrol','24; 287; 230; 187; 31','places; candidates','FR-PS26-AP-RODILHAN')
r('fr-ps4','France, Parcoursup 2026, Évreux, landscape BTSA: places; applicants; ranked; could receive an offer; chose to enrol','16; 108; 71; 71; 14','places; candidates','FR-PS26-AP-EVREUX')
r('fr-msa','France 2024, landscape firms and farm contractors, accidents with time off by cause: contact with an object 27 %, machine 24.3, fall from a height 7.7, fall on the level 7.3; mean absence after a fall from a height 86 days','27.0; 24.3; 7.7; 7.3; 86','%; days','FR-MSA-CTN4')
r('fr-msa2','France 2024, the same firms, wounds 23.2 % of the accidents, bruises 19.8, sprains 15.1, strained backs 12.6, fractures 7.8','23.2; 19.8; 15.1; 12.6; 7.8','%','FR-MSA-CTN4')
r('nl-def','Netherlands, landscape agreement, groups: assistant II, landscape gardener (hovenier) III, landscape gardener A IV, all-round gardener and foreman V, foreman A VI; 37 hours a week, 1,930 a year; covers gardens, green maintenance, trees, green roofs and walls, indoor plants, golf turf','II; III; IV; V; VI; 37; 1930','groups; hours','NL-CAO-HOV')
r('nl-pay','Netherlands, same agreement, a month from 1 January 2026: III step 1 2,817.80, step 3 2,923.95, step 4 2,978.63, step 6 3,091.22; V step 5 3,391.98; VI step 10 4,006.36','2817.80; 2923.95; 2978.63; 3091.22; 3391.98; 4006.36','EUR a month','NL-CAO-HOV')
r('nl-bbl','Netherlands, same agreement: a young worker who learns the trade at a firm (levels 1 to 4) is paid for the school days, 7.4 hours each, at most 40 a year, during the first three years; an adult learner gets up to 1,000 for school costs','7.4; 40; 3; 1000','hours; days; years; EUR','NL-CAO-HOV')
r('nl-wea','Netherlands, landscape agreement: leader and worker judge together whether the weather allows the work; if not, the employer goes on paying; at most 9.5 hours a day with travel, without overtime','9.5','hours','NL-CAO-HOV')
r('es-pay','Spain, State gardening agreement 2026, base a month: assistant 1,249.48; gardener 1,302.77; skilled gardener and driver 1,371.12; foreman 1,433.70; seniority 26.86 after 2 years, 130.31 after 10; 15 payments','1249.48; 1302.77; 1371.12; 1433.70; 26.86; 130.31; 15','EUR a month','ES-BOE-2227')
r('es-yr','Calculation from lscap:es-pay, 15 payments: gardener 19,541.55; skilled gardener 20,566.80, with 26.86 20,969.70; foreman with 130.31 23,460.15','19541.55; 20566.80; 20969.70; 23460.15','EUR a year','ES-BOE-2227')
r('es-trades','Spain, same agreement: a group of trades of its own for work that completes the garden: ornamental paving, kerbs, steps of natural and artificial stone; trial period up to two months, three in firms of fewer than 25 people','2; 3; 25','months; persons','ES-BOE-2227')
r('pt-pay','Portugal, contractors for forestry, farming and environment 2026: machine and garden operators 959 a month; general foreman 1,011','959; 1011','EUR a month','PT-BTE26')
r('us-lic','United States, California 2025: any building work of 1,000 dollars or more with materials, or work with a permit or hired hands, needs a contractor licence (C-27 for landscaping): trellises, drainage, sprinklers, lights, outdoor kitchens and fireplaces, patios, paths, retaining walls, plants and turf, ponds, trees pruned above 15 feet; a gardener who only maintains needs none','1000; 15','USD; feet','US-CSLB-FF')
r('us-exp','United States, California: the licence asks at least four full years of experience at journey level or above within the last ten, certified by people who know it; two exams, law and business, and the trade; from 18 years','4; 10; 2; 18','years; exams','US-CSLB-REQ; US-ONET-LIC')
r('us-sup','United States, supervisors of landscaping crews: 95 % outdoors every day, 65 % more than 40 hours a week, 85 % on the telephone every day, 54 % under time pressure every day; plan by priorities and weather, inspect, estimate cost of labour, material and machines','95; 65; 85; 54','%','US-ONET-SUPL')
r('uk-ncs','United Kingdom, landscaper: 24,000 to 36,000; 38 to 42 hours, some weekends; prepares sites, works from the plan of a designer or landscape architect, plants, orders supplies, sows lawns, builds paths, walls, water features, rock gardens, advises; peat-free compost, electric tools, rainwater','24000; 36000; 38-42','GBP a year; hours','UK-NCS-LAND')
r('uk-ncs2','United Kingdom, landscaper, routes: agricultural college, apprenticeships level 2, 3 and 5 of two to three years, start as an assistant; experience of fencing or groundwork helps; next: supervisor, manager, own business, design, training others; apprentice wages of 15,600 and 16,640 a year in two advertisements','2; 3; 5; 2-3; 15600; 16640','level; years; GBP a year','UK-NCS-LAND')
r('uk-min',f'Calculation from minw:uk-nlw, 40 hours a week and 52 weeks: 12.71 x 2,080',f'{12.71*2080:.2f}','GBP a year','UK-NCS-LAND')
r('in-con','Calculation from minw:in-constr, 26 days a month, areas C to A: unskilled 14,690 to 21,840; semi-skilled 17,186 to 24,258; skilled 20,644 to 26,624; highly skilled 24,258 to 28,886','14690-28886','INR a month','MW-IN-SGC')
a=5729876; q=[round(a*x) for x in (1.0315,1.0640,1.1677)]
r('id-jkt',f'Calculation from minw:id-ump, Jakarta 2026, {a:,} a month, times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,}' for x in q),f'{a}-{q[2]}','IDR a month','MW-ID-UMP')
four(c,'fr',(12.51,(12.51,12.59),(12.59,12.95),13.56),'hour',1820,2026,'SAAA',('lscap:fr-pay minw:fr-smic',)*4,'Agreement of landscape firms, workers O4 to O6; at the start the legal minimum, above levels O1 to O3.')
four(c,'nl',(2817.80,(2923.95,2978.63),3091.22,3391.98),'month',12,2026,'AAAA','lscap:nl-pay lscap:nl-def','Landscape agreement, group III, after ten years the all-round gardener of group V; holiday allowance left out.')
four(c,'es',(19541.55,20566.80,20969.70,23460.15),'year','',2026,'AAAA','lscap:es-yr lscap:es-pay','State gardening agreement: gardener, skilled gardener, after ten years foreman.')
four(c,'pt',(959,959,959,1011),'month',14,2026,'AAAA','lscap:pt-pay farmp:pt-anefa','Agreement of forest, farm and environment contractors; after ten years general foreman.')
four(c,'br',(2181.63,2250.04,2407.90,2972),'month',13,2026,'EEEE',('farmp:br-pr',)*3+('farmp:br-cna',),'No pay of landscape firms found; regional minimum of Paraná.',('service workers of the regional minimum assumed','machine operators assumed','middle technicians assumed','mean of employees in agribusiness'),desc=('regional minimum of Paraná, services (farmp:br-pr), assumed for a landscape firm','regional minimum, industry and machine operators','regional minimum, technicians of middle level','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((14690,21840),(17186,24258),(20644,26624),(24258,28886)),'month',12,2026,'EEEE',('lscap:in-con minw:in-constr',)*4,'Legal minimum for construction in the central sphere, 26 days a month.',('unskilled class assumed','semi-skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('unskilled class of the construction minimum (lscap:in-con), assumed for a helper','semi-skilled class, assumed','skilled class, assumed for one who lays paths and walls','highly skilled class, assumed for a crew leader'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(a,)+tuple(q),'month',12,2026,'SEEE',('minw:id-ump',)+('lscap:id-jkt indpay:id-sen',)*3,'Legal minimum of Jakarta, first year of work.',('',)+('minimum of Jakarta times the seniority of the civil service',)*3,desc=('',)+('minimum of Jakarta times the seniority growth of the civil service (lscap:id-jkt)',)*3,src='MW-ID-UMP',unit='IDR a month')
four(c,'sa',(3560,(3890,4055),4690,6130),'month',12,2026,'EEEE',('indpay:sa-b farmp:sa-crf','indpay:sa-b farmp:sa-crf','indpay:sa-c farmp:sa-crf','indpay:sa-d farmp:sa-crf'),'Pay table of government wage earners, craftsmen; for Saudi nationals only.',('class B assumed','class B after two to three years','class C after two years, assumed','class D after four years, assumed'),desc=('class B of the craftsmen (indpay:sa-b, farmp:sa-crf), assumed','class B after two and three years','class C, which asks three years more, two years after the change','class D, which asks six years, four years after the change: 5,150 plus 4 times 245'),src='IP-SA-WAGE',unit='SAR a month')
four(c,'us',(31150,(36190,39150),46830,(47390,58430)),'year','',2025,'EEEE',('farmp:us-w3',)*4,'National wages of landscaping and groundskeeping workers; after ten years their supervisors.',('10th percentile','25th percentile to median','75th percentile','supervisors, 25th percentile to median'),desc=('10th percentile of landscaping workers (farmp:us-w3)','25th percentile to median','75th percentile','supervisors of landscaping, 25th percentile to median'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(26436.80,28562,32544,36000),'year','',2026,'SEEE',('lscap:uk-min minw:uk-nlw','scipay:uk-5113','scipay:uk-5113','lscap:uk-ncs'),'Legal minimum for 40 hours a week; then gardeners and landscape gardeners in the earnings survey of 2025.',('','median of the earnings survey','upper quarter of the earnings survey','experienced, careers service'),desc=('','median of gardeners and landscape gardeners (scipay:uk-5113)','75th percentile of the same survey','experienced pay by the careers service (lscap:uk-ncs)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Landscape gardener',no=76,prefix=p,codes='O*NET-SOC 37-3011.00, 37-1012.00; ISCO-08 6113, 7112; SOC 2020 5113; ROME A1203; CBO 6220-10',art='a landscape gardener',plural='landscape gardeners',
img='landscape-gardener-steps',cap='Half the work is stone: steps, walls and paths come before the plants.',
glance=[('The job','Builds gardens from a plan: ground, drains, paths, walls, water, then plants.','lscap:uk-ncs, lscap:fr-macon'),
('Route in','Helper in a firm, apprenticeship, or a two-year landscape course after school.','lscap:uk-ncs2, lscap:fr-bts'),
('Licence','A state licence for contractors in California; mostly none elsewhere in the sources read.','lscap:us-lic, lscap:uk-ncs'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','37 to 42 a week, sometimes a Saturday.','lscap:nl-def, lscap:uk-ncs'),
('Employers','Small landscape firms, on average about three employees in Normandy; many own a firm later.','lscap:fr-norm, lscap:uk-ncs2')],
job=[("A garden begins as a drawing and a muddy plot. The landscape gardener turns the first into the second's opposite: levels the ground, lays pipes, builds steps and paths, and plants at the very end.",'lscap:uk-ncs, lscap:fr-macon'),
('Marking out.',"Pegs, strings and a level instrument carry the plan onto the ground. Everything built later is measured from these points.",'lscap:fr-macon'),
('Digging.',"A mini digger shapes slopes and hollows. Earth is taken out, moved and filled in again, and topsoil goes on last.",'lscap:fr-macon'),
('What nobody sees.',"Drains, water pipes for the sprinklers, ducts for the cables of the lamps. They go in first.",'lscap:fr-macon'),
('Stone and concrete.',"Low walls, stairs, kerbs; paths of slabs, cobbles or concrete with the pebbles showing. Spain has a group of trades of its own for this in the agreement.",'lscap:fr-macon, lscap:es-trades'),
('Wood and metal.',"Decks, screens, pergolas and fences are assembled on site.",'lscap:fr-macon'),
('Water.',"Basins, ponds and small waterfalls are built in with the stonework, before anything is planted.",'lscap:fr-macon, lscap:uk-ncs'),
('Planting.',"Trees first, then shrubs, then what covers the ground. Turf is rolled out or sown.",'lscap:uk-ncs, lscap:fr-chef'),
('Roofs and walls.',"Green roofs, planted fronts of houses and indoor plants belong to the Dutch trade as well.",'lscap:nl-def'),
('Customers.',"In Normandy 48 per cent of sales come from private people, 27 from firms, 24 from towns and other public clients. Building new gardens and looking after existing ones share the year almost equally.",'lscap:fr-norm'),
('Afterwards.',"The customer is told how to look after the plants. Upkeep is work for the same firms: 47 per cent of it in Normandy, 39 in Nouvelle-Aquitaine.",'lscap:uk-ncs, lscap:fr-norm, lscap:fr-na'),
('One site, many trades.',"In the course of one garden the same crew drives a digger, lays pipes and cable ducts, mixes mortar, screws decks together and plants a hedge.",'lscap:fr-macon, lscap:fr-chef')],
people='32/68/48, 40/78/60, 40/76/58, 38/78/60, 22/58/40',reason=(95,13,99,12),why='reading plans, slopes and proportions; near the arborist, slightly above the gardener on spatial tasks',
day=[('7.00.',"The yard. Sand, cement, forty box plants, the digger on its trailer. Strap it. Strap it again.",'lscap:fr-macon, lscap:uk-ncs'),
('8.05.',"A back garden behind a terraced house. Everything must come through a passage 90 centimetres wide.",'lscap:fr-macon'),
('8.30.',"String, level, pegs. The plan says three steps. The slope says four.",'lscap:fr-macon, lscap:fr-chef'),
('9.15.',"Call to the designer. Four steps, then.",'lscap:uk-ncs, lscap:us-sup'),
('10.00.',"Digging. A cable that is on no drawing. Stop, spade, brush, photograph.",'lscap:fr-macon'),
('13.00.',"First step in its bed of mortar. Tap, look, tap. The rubber mallet has the last word.",'lscap:fr-macon'),
('15.20.',"Lorry with the maple. It is taller than ordered. The customer is delighted, the passage is not.",'lscap:fr-chef'),
('16.40.',"Hours, bags of cement, metres of pipe into the daily report. Rain from noon tomorrow: planting first, walls later.",'lscap:fr-chef, lscap:us-sup')],
routes=[("Firms take helpers who have worked on a building site, put up fences or looked after gardens. British employers set no fixed conditions.",'lscap:uk-ncs2'),
('Apprenticeship.',"In England at three levels: operative, supervisor, technical manager. Each takes two to three years.",'lscap:uk-ncs2'),
('A firm and a school.',"A young Dutch gardener in training is paid for the school day too, up to 40 days a year in the first three years. Adults who change trade get up to \\eur{1000} for fees and books.",'lscap:nl-bbl'),
('Two years after secondary school.',"The French landscape diploma \\loc{BTSA Aménagements paysagers} joins plant knowledge, building methods and the costing of a site. At Angers students spend 14 weeks in firms and learn to draw by computer.",'lscap:fr-bts'),
('Agricultural college.',"British colleges teach landscape construction beside practical horticulture.",'lscap:uk-ncs2'),
('From the building trades.',"The French job page asks a landscape mason for two trades at once: masonry, and knowing the plants.",'lscap:fr-macon'),
('Working up.',"From assistant to landscaper by training inside the firm.",'lscap:uk-ncs2'),
('Trial period.',"In Spain it may last two months for the manual crew, and three in firms of fewer than 25 people.",'lscap:es-trades'),
('What is learned.',"Plan reading and levels, soils, plants and their needs, masonry, sprinklers, machines, safety, and how to write an offer.",'lscap:fr-bts, lscap:fr-chef'),
('To run a site in California.',"Four years at skilled level or above in the last ten, confirmed by people who saw them, then one exam in law and business and one in the trade.",'lscap:us-exp')],
fig1=routes(['Secondary\\\\ school','Two-year\\\\ landscape course','Helper or\\\\ apprentice','Drawing and\\\\ costing','Landscape\\\\ gardener','Works\\\\ manager','Own\\\\ firm']),
fig1led='lscap:uk-ncs2, lscap:fr-bts, lscap:fr-chef',fig1cap='Usual routes into a landscape firm.',
rt=dict(fr=(r"\loc{BTSA Aménagements paysagers}",'2 years','secondary-school diploma','lscap:fr-bts'),
nl=("learning at a firm with a school day (\\loc{BBL})",'in steps, levels 1 to 4','lower secondary school','lscap:nl-bbl'),
es=(r"\loc{Técnico en Jardinería y Floristería}",'2,000 hours','lower secondary certificate, or test from 17','gardn:es-tp'),
pt=("practice with a contractor",'on the job','compulsory school','lscap:pt-pay'),
br=("practice; free technical courses of the rural service",'on the job; 2 years','none; secondary school','farmst:br-senar'),
**{'in':("skill council certificates; work with a mason",'in steps','18 years for the master level','gardn:in-mg')},
id=("practice in a landscape firm",'on the job','none','minw:id-ump'),
sa=("practice; craft classes by years of experience",'3 and 6 years','some primary school','farmp:sa-crf'),
us=("on-the-job training; contractor licence in some states",'4 years to the licence in California','18 years','lscap:us-exp'),
uk=("landscape construction apprenticeship",'2 to 3 years','some GCSEs','lscap:uk-ncs2')),
sel=[("Work on site is open to most. The two-year courses in France publish exact figures, and they are not easy to enter at first sight.",'lscap:uk-ncs2, lscap:fr-ps1'),
('Angers.',"445 people applied in 2026 for 32 places. Nobody was refused outright: all were ranked, 231 could receive an offer and 38 said yes.",'lscap:fr-ps1'),
('Rodilhan, near Nîmes.',"287 applicants, 24 places. 57 files were turned down, 187 people could have had a place.",'lscap:fr-ps3'),
('Antibes.',"280 applicants, 32 places, and 46 files turned down. Of those who could come, 26 did.",'lscap:fr-ps2'),
('Évreux.',"A small course: 108 applicants, 16 places, and an offer for each of the 71 who were ranked.",'lscap:fr-ps4'),
('How to read this.',"Applicants file many wishes at once. Schools therefore offer places far down their list, and the number of applicants alone makes a course look harder than it is.",'lscap:fr-ps1, lscap:fr-ps3'),
('Firms are looking.',"Four in ten landscape firms in Normandy, and 44 per cent in Nouvelle-Aquitaine, have trouble finding permanent staff.",'lscap:fr-norm, lscap:fr-na'),
('England.',"Two apprentice posts open on the day of access paid \\gbp{15600} and \\gbp{16640} a year.",'lscap:uk-ncs2')],
st=dict(fr=('Landscape courses at Angers, Rodilhan','445 for 32 places; 287 for 24','lscap:fr-ps1, lscap:fr-ps3'),
nl=('Vocational colleges with a firm','no figure found','lscap:nl-bbl'),
es=('Training centres','no figure found','gardn:es-tp'),
pt=('none found','--','lscap:pt-pay'),
br=('Rural training service','4,338 places, all subjects','farmst:br-senarv'),
**{'in':('Training partners of the skill council','no figure found','gardn:in-mg')},
id=('none found','--','minw:id-ump'),
sa=('none found','--','farmp:sa-crf'),
us=('Contractor licence, California','4 years of practice, 2 exams','lscap:us-exp'),
uk=('Agricultural colleges','no figure found','lscap:uk-ncs2')),
meas="Pay before tax of employees of landscape firms. What owners of a firm keep is not published in the sources read. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('The Netherlands.',"A \\loc{hovenier} starts at \\eur{2817.80} a month. An all-round gardener who also runs the site is at \\eur{3391.98} by the fifth step, and the top of the table for foremen is \\eur{4006.36}.",'lscap:nl-pay, lscap:nl-def'),
('Spain.',"Digger drivers and skilled gardeners stand on the same rung, \\eur{1371.12} a month, 15 times a year. A foreman has \\eur{1433.70}.",'lscap:es-pay'),
('France.',"Between a beginner on the legal minimum and the highest worker's level lies little more than one euro an hour. The larger step is the one to site manager, \\eur{2242} to \\eur{2756} a month.",'lscap:fr-pay, minw:fr-smic'),
('Portugal.',"\\eur{959} a month, 14 times a year, and \\eur{1011} for the foreman.",'lscap:pt-pay'),
('United Kingdom.',"The middle gardener or landscape gardener in full-time work earned \\gbp{28562} in 2025. One in four had more than \\gbp{32544}.",'scipay:uk-5113'),
('United States.',"One landscape worker in ten earned under \\usd{31150} in 2025, one in ten over \\usd{56730}. Among crew supervisors the middle is \\usd{58430}.",'farmp:us-w3'),
('Own firm.',"33,550 French firms share 8.5 billion euros of sales, a quarter of a million each on average, out of which plants, stone, machines and wages are paid.",'lscap:fr-unep, lscap:fr-sales'),
('Weak spots.',"Brazil, India, Indonesia and Saudi Arabia: legal minima or public tables of neighbouring trades.",'farmp:br-pr, lscap:in-con, minw:id-ump, farmp:sa-crf')],
cond=[('Where the law steps in.',"In California anybody may mow a lawn. A path, a wall, a sprinkler system or a bed of plants worth \\usd{1000} or more with materials may only be built by a licensed contractor.",'lscap:us-lic'),
('Weight.',"Slabs, sacks, root balls. The French job page names heavy materials and endurance in the same line as a precise finish.",'lscap:fr-macon'),
('Injuries.',"In French landscape firms and farm contractors a quarter of the accidents with time off come from machines, another quarter from contact with an object. Falls from a height are rarer, 8 per cent, but cost 86 days of absence.",'lscap:fr-msa'),
('What is hurt.',"Wounds in 23 per cent of the cases, bruises in 20, sprains in 15, a strained back in 13.",'lscap:fr-msa2'),
('Weather.',"Dutch crews and their leader decide together whether it is too wet or too cold. If work stops, wages do not.",'lscap:nl-wea'),
('Length of the day.',"The road to the site counts. Dutch days with travel end after nine and a half hours, or overtime begins.",'lscap:nl-wea'),
('Pressure.',"More than half of the American crew supervisors feel it every day. Two thirds work over 40 hours a week.",'lscap:us-sup'),
('A young trade.',"The mean age of employees in Normandy is 34.",'lscap:fr-norm'),
('Women.',"11 per cent of the workforce in Normandy, 13 in Nouvelle-Aquitaine.",'lscap:fr-norm, lscap:fr-na'),
('Contracts.',"87 per cent of employees in Normandy have an open-ended contract.",'lscap:fr-norm'),
('Materials.',"Compost without peat, electric tools and rainwater from a tank make the garden itself easier on nature.",'lscap:uk-ncs')],
fig2=moves(['Helper','Landscape\\\\ gardener','Crew leader,\\\\ site manager','Own firm'],['Garden\\\\ design','Tree\\\\ care','Plant and\\\\ stone sales','Teaching']),
fig2led='lscap:fr-chef, lscap:uk-ncs2',fig2cap='Common moves. Dashed: sideways.',
lead=[('Crew leader.',"Reads the plan, shares out the work, checks every tree that comes off the lorry, writes hours and materials down so that the bill can be made. And goes on digging.",'lscap:fr-chef'),
('Site and works manager.',"Several crews at once, offers and customers. A course in sales or management usually comes first.",'lscap:fr-chef'),
('Own firm.',"Many get there, and mostly stay small: the average firm has 3.2 employees in Normandy and 2.5 in Nouvelle-Aquitaine.",'lscap:fr-norm, lscap:fr-na'),
('Design.',"Some move from the spade to the drawing board and plan gardens for others to build.",'lscap:uk-ncs2'),
('Sales.',"Nurseries, stone dealers and makers of machines hire people who know the work.",'lscap:fr-chef'),
('Technician in a larger firm.',"In Spain the lowest class with a professional title starts at \\eur{1713.29} a month, a quarter more than a skilled gardener.",'lscap:es-grad'),
('Teaching.',"Training the next landscapers, in a firm or at a college.",'lscap:uk-ncs2')],
rel=[r"\textbf{Gardener and groundskeeper} (\cref{ch:gardener}): keeps the finished garden.",r"\textbf{Arborist} (\cref{ch:arborist}): called when the old tree must stay or go.",
r"\textbf{Greenkeeper} (\cref{ch:greenkeeper}): turf as a playing surface.",r"\textbf{Horticulturist} (\cref{ch:horticulturist}): raises the plants that arrive on the lorry.",
r"\textbf{Forester} (\cref{ch:forester}): plants for a hundred years."],
prompt="""A landscape gardener of about thirty-five, of Southern European appearance, a woman in plain work trousers, safety boots, gloves and knee pads, taps a sandstone step into place with a rubber mallet in a half-built garden; a small digger, string lines and potted shrubs waiting behind, dry autumn light.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('fr-sales','Calculation from lscap:fr-unep: 8.5 billion divided by 33,550 firms','253353','EUR a firm','FR-UNEP24')
r('es-grad','Spain, State gardening agreement 2026, base a month of a technician with a title (técnico titulado) 1,713.29; divided by 1,371.12 of the skilled gardener: 1.25','1713.29; 1.25','EUR a month; ratio','ES-BOE-2227')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
