from h import *
from fin import fin
S='gardener'; p='gardn'
c=C(S,p,'gardener and groundskeeper',75,intro="Pay counts from the first paid year in a town's garden crew. Shared rows: `farmp`, `farmst`, `minw`, `scipay`, `indpay`.\nCodes (not printed): O*NET-SOC 37-3011.00; ISCO-08 6113, 9214; SOC 2020 5113, 9111; ROME A1203; CBO 6220-10.\nNot read: kew.org (robots.txt), sp.senac.br and nqr.gov.in (no connection), withdrawn job offers in France, the Netherlands and England.")
s=c.src; r=c.row
s('FR-FPT-C1','Town employees of France, scale C1 (category C) 2026','https://www.juristique.org/salaires-fonction-publique-territoriale/salaires-fpt-00057')
s('FR-HUN','Choisir le service public, town of Huningue, gardener','https://choisirleservicepublic.gouv.fr/offre-emploi/jardinier-paysagiste-hf---commune-de-huningue-reference-O068260707001411/')
s('FR-LAV-JARD','L\'Aventure du vivant (French Ministry of Agriculture), job page, gardener of green spaces','https://www.laventureduvivant.fr/metiers/jardinier-despaces-verts')
s('FR-FC-38386','France compétences, RNCP38386, CAPa Jardinier paysagiste','https://www.francecompetences.fr/recherche/rncp/38386/')
s('FR-MSA-CTN4','MSA, accidents and diseases at work, landscape firms and farm contractors, 2020--2024','https://statistiques.msa.fr/wp-content/uploads/2026/03/Rapport-CTN-4-2020-2024.pdf')
s('NL-CAOGEM26','Cao Gemeenten 2025--2027, text with the interim change of July 2026, salary table of 1 July 2026','https://www.caogemeenten.nl/static/upload/raw/eb3e2804-77ae-40ed-a266-3d98bbe07d52/Tekst+cao+gemeenten+2025-2027+met+tussentijdse+wijziging+juli+2026+voor+SZW.pdf')
s('ES-BOE-2227','BOE-A-2026-2227, State gardening agreement 2025--2030','https://www.boe.es/boe/dias/2026/01/30/pdfs/BOE-A-2026-2227.pdf')
s('ES-TODOFP-JF','TodoFP, Técnico en Jardinería y Floristería','https://www.todofp.es/que-estudiar/familias-profesionales/agraria/jardineria-floristeria.html')
s('BR-JAND26','Town of Jandira (São Paulo), competition 01/2026, posts and pay, as listed by Agrobase','https://www.agrobase.com.br/concursos/2026/prefeitura-jandira-sp-concurso-01-2026/')
s('IN-ASCI-MG','Agriculture Skill Council of India, qualification pack AGR/Q0801 Master Gardener, version 4.0','https://asci-india.com/QP_MC/QP/Amenity%20horticulture%20&%20Landscaping/Master%20Gardener/AGR_Q0801_v4.0%20Master%20Gardener.pdf')
s('VH-ID-JT','Government of Central Java, minimum wages 2026 of the province and its districts','https://jatengprov.go.id/publik/gubernur-ahmad-luthfi-tetapkan-ump-jawa-tengah-2026-rp2-327-38607/')
s('IN-7CPC-NII','Pay matrix of the Seventh Pay Commission, compilation of the National Institute of Immunology','https://www.nii.res.in/sites/default/files/2023-10/7TH_CPC_INFORMATION_%26_GOVERNMENT_ORDERS.pdf')
s('SA-RIY-PARKS','Riyadh Municipality, new parks, 15 March 2025','https://alriyadh.gov.sa/en/news/newgardens')
s('US-WICH','City of Wichita, Gardener I, September 2026','https://www.governmentjobs.com/careers/wichita')
s('US-HOU','City of Houston, Gardener, December 2026','https://www.governmentjobs.com/careers/houston')
s('US-RAL','City of Raleigh, Historic Cemetery Gardener, December 2026','https://www.governmentjobs.com/careers/raleighnc')
s('US-NYC2','New York City Parks, Gardener, level II, 2026','https://www.nycgovparks.org/opportunities/jobs')
s('US-NYC1','New York City Parks, Gardener, level 1, seasonal, April to September 2026','https://www.nycgovparks.org/opportunities/jobs')
s('US-ONET-GRD','O*NET OnLine, Landscaping and Groundskeeping Workers','https://www.onetonline.org/link/summary/37-3011.00')
s('UK-ABER','Aberdeen City Council, Gardener, August 2026','https://www.myjobscotland.gov.uk/councils/aberdeen-city-council/jobs/gardener-484722')
s('UK-EDIN','City of Edinburgh Council, Senior Gardener, July 2026','https://www.myjobscotland.gov.uk/councils/city-edinburgh-council/jobs/senior-gardener-openspace-team-bankhead-depot-479668')
s('UK-DUND','Dundee City Council, Gardener, June 2026','https://www.myjobscotland.gov.uk/')
s('UK-ARGYLL','Argyll and Bute Council, Seasonal Gardener on Islay, April 2026','https://myjobscotland.gov.uk/councils/argyll-bute-council/jobs/seasonal-gardener-465887')
s('UK-NCS-GARD','National Careers Service, gardener','https://nationalcareers.service.gov.uk/job-profiles/gardener')
s('UK-CUBG','Cambridge University Botanic Garden, questions about the trainee scheme','https://www.botanic.cam.ac.uk/learning/certificate-botanical-horticulture/faqs-for-certificate-in-botanical-horticulture-trainee-horticultural-technician/')
import re,os
D='/tmp/claude-1000/s/466890632937/scratchpad/book8/dl9/'
U={l.split('\t')[0]:l.split('\t')[2].strip() for l in open(D+'urls.txt') if l.count('\t')>=2}
for i,(k,t,u) in enumerate(c.S):
    m={'US-WICH':'us-wich','US-HOU':'us-hou','US-RAL':'us-ral','US-NYC2':'us-nycg','US-NYC1':'us-nycg1','UK-ABER':'g-aber','UK-EDIN':'g-edi','UK-DUND':'g-dund'}.get(k)
    if m: c.S[i]=(k,t,U[m])
r('fr-c1','France, towns, scale C1 2026: steps 1 to 6 one year each, 7 to 9 three years, 10 four; index pay of steps 1 to 10 from 1,801.74 to 1,855.89, topped up to the legal minimum of 1,897.35; step 11 1,905.12; bonuses not included','1897.35; 1905.12','EUR a month','FR-FPT-C1')
r('fr-hun','France, town of Huningue, gardener, category C: hedges and shrubs, mowing, beds, young trees and greenhouse plants, weeding by pavements and walls, small fellings, watering and its automatic controls, paths, litter rounds; barriers for events, winter service on roads; driving licence, a tractor licence welcome; carrying loads','list','text','FR-HUN')
r('fr-lav','France, gardener of green spaces: works for a landscape firm or a town, under a crew leader; prepares soil, sows, plants, lays lawns; light masonry; trims for shape, hoes, clears leaves and moss, aerates lawns, feeds and waters, sets and repairs sprinklers; every weather; next: irrigation, tree pruning, masonry, sports turf, crew leader, own firm','list','text','FR-LAV-JARD')
r('fr-capa','France, CAPa Jardinier paysagiste, level 3, the first vocational diploma: prepare the site, planting and small works, upkeep, care of tools; also open to adults of 18 with two full years as a qualified worker; employers: landscape firms, green-space services of towns','3; 18; 2','level; years','FR-FC-38386')
r('fr-msa','France 2024, garden, landscape and reforestation firms: 58.3 accidents at work with time off for each million hours; all firms of the branch 42.2, farm contractors 23.9; mean absence in the branch 60 days; 17,527 apprentices in garden and landscape firms','58.3; 42.2; 23.9; 60; 17527','accidents a million hours; days; persons','FR-MSA-CTN4')
r('fr-msaage','France 2024, landscape firms and farm contractors: accidents with time off for each million hours by age, highest at 14 to 17, 62.6; 18 to 24 47.3; falling to 23.9 from 60','62.6; 47.3; 23.9','accidents a million hours','FR-MSA-CTN4')
r('nl-gem4','Netherlands, towns, scale 4 from 1 July 2026, a month for 36 hours: step 0 2,472; 1 2,486; 2 2,579; 3 2,672; 4 2,765; 5 2,858; 10 3,323; 11 3,416; scale 5: 2,472 to 3,579','2472; 2579; 2672; 2858; 3323; 3416; 3579','EUR a month','NL-CAOGEM26')
r('es-pay','Spain, State gardening agreement 2026, a month, base: labourer 1,184.00; assistant gardener 1,249.48; gardener 1,302.77; skilled gardener 1,371.12; master gardener and foreman 1,433.70; seniority 26.86 after 2 years, 74.45 after 6, 130.31 after 10; 15 payments','1184.00; 1249.48; 1302.77; 1371.12; 1433.70; 26.86; 74.45; 130.31; 15','EUR a month','ES-BOE-2227')
r('es-yr','Calculation from gardn:es-pay, 15 payments: labourer 17,760.00; assistant 18,742.20; gardener 19,541.55; gardener with 26.86 19,944.45; with 130.31 21,496.20','17760.00; 18742.20; 19541.55; 19944.45; 21496.20','EUR a year','ES-BOE-2227')
r('es-def','Spain, same agreement: the skilled gardener knows garden and house plants, reads plans, marks out the garden, fights common pests and drives a small vehicle; the foreman or master gardener leads the manual crew and checks its output','list','text','ES-BOE-2227')
r('es-tp','Spain, Técnico en Jardinería y Floristería: 2,000 hours; entry with the lower secondary certificate or a test from 17; gardens, sports fields, nurseries, flower shops','2000; 17','hours; years','ES-TODOFP-JF')
r('br-jand','Brazil, town of Jandira (São Paulo), competition 2026, 40 hours: gardener 1,793.60 a month, a post of the elementary-school level; next pay classes in the same list 1,958.10 and 2,316.84','1793.60; 1958.10; 2316.84; 40','BRL a month; hours','BR-JAND26')
r('in-mg','India, qualification Master Gardener, version 4.0 of May 2024: from 18 years; after a level 3 qualification and three years of experience, or level 3.5; raising saplings, preparing and laying out the garden, upkeep; homes, parks and hotels; stamina for long hours outdoors','18; 3; 3','years; level','IN-ASCI-MG')
r('in-l1','India, central matrix, level 1, basic pay a month, cells 1; 3; 4; 6; 11 (one cell a year)','18000; 19100; 19700; 20900; 24200','INR a month','IN-7CPC-NII')
r('sa-riy','Saudi Arabia, Riyadh: 87 new parks in three years, more than 700 in all, 615 before; more than 745,000 square metres','87; 700; 615; 745000','parks; m2','SA-RIY-PARKS')
r('us-wich','United States, Wichita, Gardener I, September 2026: 18.09 to 25.57 an hour; no experience required, six months welcome; truck licence within six months; Monday to Friday 7.00 to 15.30; flowers, shrubs, trees, turf, sweeping, snow, moving trees with a root ball, help with prescribed burns; loads of up to 150 pounds with a colleague','18.09-25.57; 6; 150','USD an hour; months; lb','US-WICH')
r('us-hou','United States, Houston, Gardener, December 2026: 19.32 to 19.61 an hour; two years of experience; Monday to Friday 6.30 to 15.30; loads of up to 80 pounds; heat, cold, wet, air pollution','19.32-19.61; 2; 80','USD an hour; years; lb','US-HOU')
r('us-ral','United States, Raleigh, gardener of the historic cemeteries, December 2026: 49,329 to 69,020 a year; six months of training after high school and one to three years of experience; beds, turf, places for pollinators, invasive plants, pesticides and their records, volunteers, tours, repair of monuments; often above 100 degrees Fahrenheit','49329-69020; 1-3; 100','USD a year; years; degrees F','US-RAL')
r('us-nyc2','United States, New York City Parks, Gardener level II 2026: 64,852 to 74,580 a year; open to gardeners already in the service; leads employees and volunteers, keeps records','64852-74580','USD a year','US-NYC2')
r('us-nyc1','United States, New York City Parks, seasonal gardener April to September 2026: 24.16 an hour; one year of experience or a certificate of a botanical garden, or 30 college credits, half of them in horticulture or a related subject; driving licence','24.16; 1; 30','USD an hour; years; credits','US-NYC1')
r('us-task','United States, groundskeepers, tasks by importance: mowing and edging, vehicles and powered tools, hand tools, pruning, litter, flower beds; also watering, repairs, leaves, paths and burial sites, snow and salt, spraying','list','text','US-ONET-GRD')
r('us-ctx','United States, groundskeepers asked: 65 % outdoors every day; 61 % work more than 40 hours; 73 % wear protective equipment every day; 32 % make decisions every day; 52 % say no contact with others','65; 61; 73; 52','%','US-ONET-GRD')
r('uk-aber','Scotland, Aberdeen, gardener, August 2026: 27,319 to 30,012 a year; 35 hours; vocational certificate level 3 or a City and Guilds in horticulture; parks, playing fields, cemeteries, housing estates','27319-30012; 35; 3','GBP a year; hours; level','UK-ABER')
r('uk-edin','Scotland, Edinburgh, senior gardener, July 2026: 27,257 to 29,850; 36 hours; helps train new starters, apprentices and students, stands in for the supervisor; long spells of heavy manual work in all weathers and beside moving traffic; rules for working alone','27257-29850; 36','GBP a year; hours','UK-EDIN')
r('uk-dund','Scotland, Dundee, gardener, June 2026: 29,614 to 31,813; 37 hours; horticulture certificate, certificates for herbicides (PA1, PA6), driving licence','29614-31813; 37','GBP a year; hours','UK-DUND')
r('uk-arg','Scotland, Argyll and Bute, seasonal gardener on Islay 2026: 27,529 to 27,992; 37 hours, 8.00 to 16.00','27529-27992; 37','GBP a year; hours','UK-ARGYLL')
r('uk-ncs','United Kingdom, gardener: 23,000 to 32,000; 37 to 42 hours; many self-employed; most work in spring and summer; college, T level, apprenticeships of 2 to 3 years, volunteering; next: head gardener, garden designer, horticultural manager, own business, groundsperson, tree surgeon','23000; 32000; 37-42; 2-3','GBP a year; hours; years','UK-NCS-GARD')
r('uk-cam','England, Cambridge University Botanic Garden, trainee gardeners: often well over 100 applications for 9 places; a level 2 certificate and practical experience asked; work from 7.30 or 8.00 beside the permanent staff','100; 9; 2','applications; places; level','UK-CUBG')
four(c,'fr',(1897.35,)*4,'month',12,2026,'SSSS','gardn:fr-c1','Category C of the towns, first grade: the legal minimum tops up the index; bonuses left out.')
four(c,'nl',(2472,(2579,2672),2858,3323),'month',12,2026,'EEEE','gardn:nl-gem4','Agreement of the towns, 36 hours a week; no open post with its scale could be read.',('scale 4 assumed',)*4,desc=('scale 4 of the towns, step 0 (gardn:nl-gem4), assumed for a gardener','scale 4, steps 2 and 3','scale 4, step 5','scale 4, step 10'),src='NL-CAOGEM26',unit='EUR a month')
four(c,'es',(17760,(18742.20,19541.55),19944.45,21496.20),'year','',2026,'AAAA','gardn:es-yr gardn:es-pay','State gardening agreement: labourer, then assistant gardener or gardener, then gardener with seniority.')
four(c,'pt',(934.99,934.99,983.00,1035.63),'month',14,2026,'SSEE','scipay:pt-ao','Public service, manual posts (assistente operacional), first position.',('','','second position assumed','third position assumed'),desc=('','','second position of the manual posts (scipay:pt-ao), assumed after five years','third position, assumed after ten years'),src='DGAEP-SRAP',unit='EUR a month')
four(c,'br',(1793.60,(1793.60,1958.10),1958.10,2316.84),'month',13,2026,'SEEE','gardn:br-jand','Town of Jandira (São Paulo), 40 hours; one town, not the country.',('','up to the next pay class of the town','next pay class of the town assumed','third pay class of the town assumed'),desc=('','from the entry pay to the next pay class in the list of the town (gardn:br-jand)','next pay class of the same list','third pay class of the same list'),src='BR-JAND26',unit='BRL a month')
four(c,'in',(18000,(19100,19700),20900,24200),'month',12,2026,'EEEE','gardn:in-l1','No official notice for a gardener (mali) read; central matrix, level 1, basic pay.',('level 1 assumed',)*4,desc='level 1 of the central matrix (gardn:in-l1), the lowest class of public employees, one cell a year, assumed for a gardener',src='IN-7CPC-NII',unit='INR a month')
a=3701709; q=[round(a*x) for x in (1.0315,1.0640,1.1677)]
r('id-sem',f'Calculation from veh:id-sem, minimum 2026 of the city of Semarang, {a:,}, times the seniority growth of indpay:id-sen: '+'; '.join(f'{x:,}' for x in q),f'{a}-{q[2]}','IDR a month','VH-ID-JT')
four(c,'id',(a,)+tuple(q),'month',12,2026,'SEEE',('veh:id-sem',)+('gardn:id-sem indpay:id-sen',)*3,'Legal minimum of the city of Semarang, first year of work.',('',)+('minimum of the city times the seniority of the civil service',)*3,desc=('',)+('minimum of the city times the seniority growth of the civil service (gardn:id-sem)',)*3,src='VH-ID-JT',unit='IDR a month')
four(c,'sa',(3000,(3250,3560),3890,4715),'month',12,2026,'EEEE','indpay:sa-a indpay:sa-b farmp:sa-ord','Pay table of government wage earners, ordinary group; for Saudi nationals only.',('class A assumed','from class A after two years to class B','class B after two years, assumed','class B after seven years, assumed'),desc=('class A (indpay:sa-a), assumed as for farm workers','class A after two years, or class B, which asks three years of experience','class B two years after the change','class B seven years after the change, 3,560 plus 7 times 165'),src='IP-SA-WAGE',unit='SAR a month')
r('us-yr','Calculation, 2,080 hours: 18.09 = 37,627.20; 19.32 = 40,185.60; 19.61 = 40,788.80','37627.20; 40185.60; 40788.80','USD a year','US-WICH; US-HOU')
four(c,'us',(37627.20,(40185.60,40788.80),(49329,59175),(64852,74580)),'year','',2026,'SSSS',('gardn:us-wich gardn:us-yr','gardn:us-hou gardn:us-yr','gardn:us-ral gardn:us-ralh','gardn:us-nyc2'),'Four city posts, each at the experience it asks for: Wichita, Houston, Raleigh, New York.')
r('us-ralh','United States, Raleigh, the same post: pay at hiring 49,329 to 59,175','49329-59175','USD a year','US-RAL')
four(c,'uk',(27319,(27319,30012),30012,(29614,31813)),'year','',2026,'SSSS',('gardn:uk-aber','gardn:uk-aber','gardn:uk-aber','gardn:uk-dund'),'City posts in Scotland: Aberdeen, then Dundee.')
d=dict(slug=S,title='Gardener and groundskeeper',no=75,prefix=p,codes='O*NET-SOC 37-3011.00; ISCO-08 6113, 9214; SOC 2020 5113, 9111; ROME A1203; CBO 6220-10',art='a gardener',plural='gardeners',
img='gardener-border',cap='Flower beds in a public park are planted by hand, along a string.',
glance=[('The job','Keeps parks, gardens, cemeteries and sports grounds planted, trimmed and clean.','gardn:uk-aber, gardn:us-task'),
('Route in','From school with no diploma, or by a gardening certificate or apprenticeship.','gardn:br-jand, gardn:uk-ncs, gardn:fr-capa'),
('Licence','None for gardening; a driving licence, and a certificate to spray.','gardn:uk-dund, farmst:fr-certi'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','35 to 42 a week, from early morning.','gardn:uk-aber, gardn:uk-ncs, gardn:us-hou'),
('Employers','Towns, landscape firms, hotels, botanic gardens, private households; many are self-employed.','gardn:fr-capa, gardn:in-mg, gardn:uk-ncs')],
job=[("The gardener keeps what somebody else has laid out. Beds, lawns, hedges, paths, benches, graves and playing fields change every week, and the crew goes round them all year.",'gardn:fr-hun, gardn:us-task, gardn:uk-aber'),
('Mowing.',"The first task by importance in the American survey of the trade: mowing and edging lawns. Behind it come driving the machines, hand tools, pruning, and picking up litter.",'gardn:us-task'),
('Beds.',"Digging, planting, hoeing, mulching, taking off dead flowers, then clearing the lot for the next season.",'gardn:uk-ncs, gardn:fr-lav, gardn:us-task'),
('Hedges and shrubs.',"Cut to a line or to a shape, by hand shears or with a motor. The French call the second kind ornamental pruning.",'gardn:fr-hun, gardn:fr-lav'),
('Weeds.',"They grow along kerbs, pavements and the feet of walls. That is a task of its own in the town of Huningue.",'gardn:fr-hun'),
('Water.',"Can, hose or buried pipes with a control box. Somebody has to set the clock, clean the nozzles and mend the leak.",'gardn:fr-lav, gardn:fr-hun, gardn:us-task'),
('Pests.',"Beds and lawns are watched for insects, disease and moss. Whoever sprays writes down what, where and how much.",'gardn:fr-lav, gardn:us-ral, gardn:us-wich'),
('Graves.',"Cemeteries belong to the round in many towns. In Raleigh the gardener of the historic cemeteries also shows visitors around and helps repair monuments.",'gardn:uk-aber, gardn:us-ral'),
('Winter.',"Leaves first. Then snow is shovelled, salt spread, machines are overhauled and shrubs cut back.",'gardn:us-task, gardn:fr-hun'),
('Everything else.',"Barriers for the town festival, urgent repairs, a hand for another crew. A town gardener is also the one who reports a broken bench or a dirty square.",'gardn:fr-hun'),
('Wild corners.',"Raleigh plants beds for bees and butterflies and fights plants that do not belong there. The French first diploma has a part on the care of natural areas.",'gardn:us-ral, gardn:fr-capa2'),
('Private gardens.',"Here the gardener works for one owner or a list of customers, and also clears overgrown plots, builds a rockery or a pond, puts up a fence.",'gardn:uk-ncs')],
people='28/64/44, 36/74/54, 34/70/52, 38/78/60, 24/60/40',reason=(91,13,95,12),why='shape, season and spacing of plants are pictured before planting; close to crop and forestry workers',
day=[('6.50.',"Depot. Two mowers, a trailer, the long hedge cutter. Frost on the windscreen, sun behind it.",'gardn:us-hou, gardn:us-task'),
('7.20.',"Town park, east gate. First the litter: cans, a glove, somebody's homework.",'gardn:us-task, gardn:fr-hun'),
('8.00.',"Four hundred tulips come out, bulbs in one crate, leaves in the other. Knees on a mat.",'gardn:fr-lav, gardn:uk-ncs'),
('10.15.',"New soil, rake, string. Salvias at a hand's distance, taller ones at the back. A passer-by asks what they are, and writes it down.",'gardn:fr-lav, gardn:uk-aber'),
('11.40.',"Sprinkler seven does not turn. Grit. It turns.",'gardn:fr-lav'),
('12.30.',"Bench in the shade, sandwiches. The apprentice wants to know why box dies.",'gardn:uk-edin'),
('13.10.',"Hedge along the main road, cones out, ear defenders on. A lorry passes much too close.",'gardn:uk-edin'),
('15.00.',"Blades washed, fuel written up. Tomorrow: the cemetery, before the funeral at eleven.",'gardn:uk-aber, gardn:fr-hun')],
routes=[("The door is low. Towns in Brazil and the United States hire people who finished elementary or high school, and teach the rest on the round.",'gardn:br-jand, gardn:us-wich'),
('First diploma.',"The French \\loc{CAPa Jardinier paysagiste} is the first rung of the vocational ladder. It covers planting, small building works, upkeep and care of the tools.",'gardn:fr-capa'),
('Apprenticeship.',"Two to three years in England, with a wage. In France garden and landscape firms had 17,527 apprentices in 2024.",'gardn:uk-ncs, gardn:fr-msa'),
('Technician course.',"In Spain gardening and floristry share one course of 2,000 hours, so its holders can also run a flower shop or a nursery.",'gardn:es-tp'),
('As an adult.',"Two full years as a qualified worker are enough to sit the French exam without going back to school.",'gardn:fr-capa'),
('Botanic gardens.',"They train their own people. New York accepts a certificate from one of the city's botanical gardens in place of a year of experience.",'gardn:us-nyc1, gardn:uk-cam'),
('Steps in India.',"The skill council ranks gardeners by level. A master gardener needs level 3 and three years of practice, or half a level more.",'gardn:in-mg'),
('Learning on the job.',"Experienced gardeners instruct the new ones, the apprentices and the students in Edinburgh, without being their boss.",'gardn:uk-edin'),
('Season work.',"New York takes on gardeners from April to September, the island of Islay for the summer. Many start like that.",'gardn:us-nyc1, gardn:uk-arg'),
('Volunteering.',"Charities that look after parks and nature reserves take beginners. The British careers service names them as a way in.",'gardn:uk-ncs')],
fig1=routes(['Compulsory\\\\ school','Gardening\\\\ certificate','Season\\\\ worker','Botanic garden\\\\ trainee','Town or firm\\\\ gardener','Head\\\\ gardener','Crew\\\\ leader']),
fig1led='gardn:fr-capa, gardn:us-nyc1, gardn:uk-cam, gardn:uk-ncs, gardn:es-def',fig1cap='Usual ways into the garden crew.',
rt=dict(fr=(r"\loc{CAPa Jardinier paysagiste}",'2 years','lower secondary school','gardn:fr-capa, farmst:fr-len'),
nl=("work with day release (\\loc{BBL}) at a landscape firm",'in steps','lower secondary school','arbor:nl-def'),
es=(r"\loc{Técnico en Jardinería y Floristería}",'2,000 hours','lower secondary certificate, or test from 17','gardn:es-tp'),
pt=("operator in public service; practice",'on the job','compulsory school','scipay:pt-ao'),
br=("competition of the town",'on the job','elementary school','gardn:br-jand'),
**{'in':("skill council certificates, levels 3 and 4",'in steps','18 years for the master level','gardn:in-mg')},
id=("practice in a town crew or a firm",'on the job','none','indpay:id-sen'),
sa=("practice in a town crew",'on the job','none; the public posts for Saudis','farmp:sa-ord'),
us=("on-the-job training; certificate of a botanical garden",'months','high school or less','gardn:us-wich, gardn:us-nyc1'),
uk=("horticulture apprenticeship, level 2 or 3",'2 to 3 years','some GCSEs','gardn:uk-ncs')),
sel=[("What is asked differs from town to town, from nothing at all to two certificates. The famous gardens choose among many.",'gardn:us-wich, gardn:uk-dund, gardn:uk-cam'),
('Cambridge.',"The university's botanic garden often counts well over 100 applications for nine trainee places. It asks for a level 2 certificate and for practice, because trainees work beside the staff from the first day.",'gardn:uk-cam'),
('Aberdeen.',"A town gardener needs a level 3 vocational certificate or a City and Guilds in horticulture.",'gardn:uk-aber'),
('Dundee.',"The same, and on top the two certificates for spraying weedkiller and a driving licence.",'gardn:uk-dund'),
('Houston.',"Two years of practice in landscaping, plant production or pest control, and a high-school diploma.",'gardn:us-hou'),
('Wichita.',"No practice asked, only a promise: the truck licence must be in the pocket within six months.",'gardn:us-wich'),
('France.',"Permanent town posts of the lowest grade are open to civil servants and to people on contract. Huningue asks for a driving licence and would like one for tractors.",'gardn:fr-hun'),
('Brazil.',"Towns choose by written competition, here together with bricklayers and gravediggers of the same school level.",'gardn:br-comp')],
st=dict(fr=('Agricultural colleges and apprentice centres','17,527 apprentices in the firms','gardn:fr-msa'),
nl=('Vocational colleges, with a firm','no figure found','arbor:nl-def'),
es=('Public and private training centres','2,000 hours; no figure for places found','gardn:es-tp'),
pt=('Municipal competitions','no figure found','scipay:pt-ao'),
br=('Town competitions','no figure found','gardn:br-jand'),
**{'in':('Training partners of the skill council','no figure found','gardn:in-mg')},
id=('none found','--','indpay:id-sen'),
sa=('Municipalities','more than 700 parks in Riyadh; no figure for posts','gardn:sa-riy'),
us=('Botanical garden certificates, New York','accepted for one year of practice','gardn:us-nyc1'),
uk=('Cambridge University Botanic Garden','over 100 applications for 9 places','gardn:uk-cam')),
meas="Basic pay before tax of gardeners employed by a town, or by a garden firm where the agreement of the firms is used. Bonuses are left out. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('France.',"The town scale starts below the legal minimum, so the town tops it up to \\eur{1897.35} a month. The steps pass that line only at the eleventh, nineteen years in. Bonuses and a move to a higher grade come on top.",'gardn:fr-c1, gardn:fr-c1y'),
('All French gardeners.',"Towns and firms together, the middle pay stays in the same band, \\eur{26000} to \\eur{27999} a year, from the age of 23 to 46.",'scipay:fr-631a'),
('Spain.',"The agreement has five rungs for the manual crew, from labourer at \\eur{1184} a month to master gardener at \\eur{1433.70}, paid 15 times.",'gardn:es-pay'),
('Scotland.',"Three cities, three prices in one summer: Edinburgh from \\gbp{27257}, Aberdeen from \\gbp{27319}, Dundee from \\gbp{29614}. The first is for a senior gardener.",'gardn:uk-edin, gardn:uk-aber, gardn:uk-dund'),
('United States.',"Wichita pays \\usd{18.09} an hour to a beginner. A gardener who has worked up to the second level in New York has \\usd{64852} to \\usd{74580} a year. The national middle for groundskeepers is \\usd{39150}.",'gardn:us-wich, gardn:us-nyc2, farmp:us-w3'),
('The Netherlands.',"The towns share one agreement. Its fourth scale runs from \\eur{2472} to \\eur{3416} a month for 36 hours, with one step a year.",'gardn:nl-gem4'),
('Brazil.',"\\brl{1793.60} a month in Jandira, near São Paulo, a tenth above the national minimum.",'gardn:br-jand, minw:br-sm'),
('Self-employed.',"Income follows the number of hours sold and the length of the contracts, and drops in winter. No reliable figure was found.",'gardn:uk-ncs'),
('Weak spots.',"India, Indonesia and Saudi Arabia: general scales for the lowest public grades, or the legal minimum of one city.",'gardn:in-l1, gardn:id-sem, farmp:sa-ord')],
cond=[('Weather.',"Two of three American groundskeepers are outdoors every working day. Houston names heat, cold, wet and bad air; Raleigh, days above 38 degrees.",'gardn:us-ctx, gardn:us-hou, gardn:us-ral'),
('Back and knees.',"Edinburgh writes of long spells of heavy manual work. Lifts of up to 36 kilograms are part of the job in Houston.",'gardn:uk-edin, gardn:us-hou'),
('Accidents.',"French garden and landscape firms counted 58 accidents with time off for every million hours in 2024, more than twice the rate of farm contractors.",'gardn:fr-msa'),
('The young most.',"In the same branch the rate is highest for workers under 18, at 62.6, and falls with every age group after that, to 23.9 from 60.",'gardn:fr-msaage'),
('Traffic.',"Verges and roundabouts are gardened between moving cars.",'gardn:uk-edin, gardn:us-ral'),
('Noise and blades.',"Ear defenders, gloves, safety shoes: 73 per cent of the Americans asked wear protection every day.",'gardn:us-ctx'),
('Start of the day.',"6.30 in Houston, 7.00 in Wichita and Raleigh, 7.30 in Cambridge. By mid-afternoon the gates of the depot close.",'gardn:us-hou, gardn:us-wich, gardn:us-ralt, gardn:uk-cam'),
('What wounds.',"Hedge trimmers cause 6 per cent of the accidents in these French firms and farm contractors, branches and stems 5, chainsaws 4. More than one accident in five is simply a wrong movement, without a fall or a blow.",'gardn:fr-msac'),
('People.',"Half of the Americans asked have no contact with the public at all. In a city park or a botanic garden it is the opposite: questions, complaints, volunteers.",'gardn:us-ctx, gardn:us-ral'),
('Alone or in a crew.',"Towns send crews of a few people. For the days on one's own Edinburgh has a set of rules.",'gardn:uk-edin'),
('Seasons.',"Most of the work falls in spring and summer. Seasonal contracts in New York end in September.",'gardn:uk-ncs, gardn:us-nyc1')],
fig2=moves(['Season\\\\ worker','Gardener','Crew leader,\\\\ foreman','Head\\\\ gardener'],['Tree\\\\ care','Sports\\\\ turf','Irrigation','Own\\\\ business']),
fig2led='gardn:fr-lav, gardn:uk-ncs, gardn:es-def',fig2cap='Common moves. Dashed: special skills and other work.',
lead=[('Skilled gardener.',"In Spain the step means reading plans, marking out a garden and choosing the treatment against a pest, alone.",'gardn:es-def'),
('Foreman or master gardener.',"Shares out the work, leads the crew and checks what is done.",'gardn:es-def'),
('Head gardener.',"In charge of a large private garden, a historic park or a whole district; from there the way leads to horticultural manager.",'gardn:uk-ncs'),
('A speciality.',"Sprinkler systems, tree pruning, garden walls, football pitches and golf courses each have short courses of their own in France.",'gardn:fr-lav'),
('Own business.',"Lawns and hedges for private customers need little capital. British gardeners also turn to garden design.",'gardn:uk-ncs'),
('Growing cities.',"Riyadh opened 87 parks in three years and now has more than 700.",'gardn:sa-riy')],
rel=[r"\textbf{Landscape gardener} (\cref{ch:landscape-gardener}): builds the garden that is then kept.",r"\textbf{Greenkeeper} (\cref{ch:greenkeeper}): one plant, grass, cut to the millimetre.",
r"\textbf{Horticulturist} (\cref{ch:horticulturist}): plants as a science and a collection.",r"\textbf{Arborist} (\cref{ch:arborist}): everything above head height.",
r"\textbf{Market gardener} (\cref{ch:market-gardener}): the same soil, for the kitchen."],
prompt="""A gardener of about fifty-five, of South Asian appearance, in a plain dark green work jacket, gloves and knee pads, kneels at a long flower bed in a town park and sets young blue salvias along a string; a wheelbarrow, a wet path and tall plane trees in early morning light behind.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('fr-c1y','Calculation from gardn:fr-c1: six steps of one year, three of three years and one of four bring the eleventh step after 6 + 9 + 4 years','19','years','FR-FPT-C1')
r('br-comp','Brazil, Jandira competition 2026: gardeners, bricklayers and gravediggers in the same group of the elementary-school level; written test on 21 February 2027','list','text','BR-JAND26')
r('us-ralt','United States, Raleigh, cemetery gardener: Monday to Friday from 7.00','7.00','time','US-RAL')
r('fr-msac','France 2024, landscape firms and farm contractors, accidents with time off: hedge trimmers 6.0 %, branches and stems 5.3, chainsaws 4.0; wrong movement without fall or blow 21.2','6.0; 5.3; 4.0; 21.2','%','FR-MSA-CTN4')
r('fr-capa2','France, CAPa Jardinier paysagiste, activities: upkeep of landscaped and natural areas; may work on the upkeep of natural areas','list','text','FR-FC-38386')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
