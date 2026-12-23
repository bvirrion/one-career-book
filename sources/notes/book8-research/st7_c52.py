from h import *
from fin import fin
S='cartographer'; p='carto'
c=C(S,p,'cartographer',52,intro="Pay counts from the first post after the degree. Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`), GIS analyst (`gisa`), statistician (`stat:br-ibge`), meteorologist (`metr:es-sum`, same method).\nCodes (not printed): O*NET-SOC 17-1021.00; ISCO-08 2165; SOC 2020 2455; CBO 2148-05.\nNot read or not used: admiralty.co.uk vacancies, emploi-collectivites.fr, esri.com (403), hidrografico.pt recruitment files (closed to Claude by robots.txt), info.nga.mil, natmo.gov.in, jdih.big.go.id (no answer), geoportal.big.go.id (404), documents.dadesobertes.gencat.cat (offers withdrawn, 404), rdvemploipublic.fr, travail-industrie.com (refused earlier), jobsgopublic.com and brightnetwork.co.uk (terms, 403), Survey of India staff lists (named persons, not opened), itjobswatch.co.uk and other job portals.")
s=c.src; r=c.row
s('UK-PROSP-CART','Prospects, job profile, cartographer','https://www.prospects.ac.uk/job-profiles/cartographer')
s('UK-NCS-CART','National Careers Service, cartographer','https://nationalcareers.service.gov.uk/job-profiles/cartographer')
s('UK-OS-ASST','Ordnance Survey, vacancy, assistant cartographer, June 2026 (Built In)','https://builtin.com/job/assistant-cartographer-2/9560153')
s('UK-ECO-UKHO','eco magazine, notice of the UK Hydrographic Office, junior geospatial specialist, 2026','https://ecomagazine.com/careers/ocean-career-uk-hydrographic-office-junior-geospatial-specialist-2/')
s('FR-CIDJ-CART','CIDJ, youth information centre, cartographer','https://www.cidj.com/s-orienter/metiers/cartographe')
s('FR-IGN-ISGN','IGN, national mapping institute, guide for the external competition for engineers, 2026','https://www.ign.fr/publications-de-l-ign/institut/nous_rejoindre/concours/2026-Guide_candidat_ISGN_sur_titres.pdf')
s('CH-SWISSTOPO','swisstopo, Swiss Federal Office of Topography, how a map is created','https://www.swisstopo.admin.ch/en/map-production')
s('US-CIA-CART','CIA, a day in the life of a cartographer','https://www.cia.gov/stories/story/a-day-in-the-life-of-a-cia-cartographer')
s('US-USAJ-NGA','USAJOBS, National Geospatial-Intelligence Agency, cartographer, maritime GIS analyst, October 2026','https://www.usajobs.gov/job/889211200')
s('US-USAJ-CART14','USAJOBS, US Geological Survey, cartographer, May 2026','https://www.usajobs.gov/job/869398500')
s('US-NOAA-CART','NOAA, National Ocean Service, portrait of a cartographer, 2021','https://oceanservice.noaa.gov/profiles/2021/jason-woolard.html')
s('NL-KAD-CAO','Kadaster, land registry and mapping agency, collective agreement with the pay scales of 1 July 2026 (FNV)','https://www.fnv.nl/getmedia/4b1c8820-638f-4c62-9808-8797ab5edd52/1304-Kadaster-cao-2020-v141119.pdf?ext=.pdf')
s('ES-BOE-16942','BOE-A-2026-16942, appointments to the corps of technical engineers in topography, July 2026','https://boe.es/boe/dias/2026/08/04/pdfs/BOE-A-2026-16942.pdf')
s('ES-BOE-24137','BOE-A-2026-24137, competition for the corps of technical engineers in topography, November 2026','https://www.boe.es/boe/dias/2026/11/18/pdfs/BOE-A-2026-24137.pdf')
s('IN-SOI-CADRE','Survey of India, restructuring of the group B and C cadre, posts and pay levels','https://www.surveyofindia.gov.in/documents/annexure-b.pdf')
r('uk-tasks','United Kingdom, tasks: decides what should appear on a map; designs maps, layouts and symbols; compares sources; simplifies the content when the scale gets smaller; looks at pairs of aerial photographs in three dimensions; checks proofs; maintains databases','list','text','UK-PROSP-CART')
r('uk-pay','United Kingdom, same page, pay guide: from 24,000 a year at the start (not used, under the legal minimum of 2026 for a full-time week), 33,000 on average with experience, 43,000 to 61,000 at senior level','24000; 33000; 43000-61000','GBP a year','UK-PROSP-CART')
r('uk-cond','United Kingdom, same page: usually nine to five in an office, longer before publication; a small profession in which vacancies travel by word of mouth; not all posts carry the name; graded promotion in the public service, freelance work for the experienced','9-17','hours','UK-PROSP-CART')
r('uk-need','United Kingdom, same page: degree in geography, earth sciences, surveying, or graphic design, computing; no degree in cartography alone; training on the job; postgraduate courses in GIS and cartography; a portfolio of own maps','rule','text','UK-PROSP-CART')
r('uk-emp','United Kingdom, same page: Ordnance Survey, Hydrographic Office, ministries, planning departments, the armed forces, publishers, GIS and survey companies, oil and utilities; charities look for volunteers to map disaster areas','list','text','UK-PROSP-CART')
r('uk-ncs','United Kingdom, careers service: 37 to 42 hours a week; apprenticeships at levels 3, 6 and 7; 45,000 a year for the experienced','37-42; 45000','hours; GBP a year','UK-NCS-CART')
r('uk-os','United Kingdom, Ordnance Survey, assistant cartographer, June 2026: 26,451 a year; no experience asked; updates maps with new roads and buildings, simplifies, checks; about two years to the post of cartographer; an online test of the ability to learn and a two-hour session on site; five days a week in the office at first; 28 days of holiday; more than 230 years of mapping','26451; 2; 2; 28; 230','GBP a year; years; hours; days; years','UK-OS-ASST')
r('uk-ukho','United Kingdom, Hydrographic Office in Taunton, 2026: junior geospatial specialist, 28,109 a year; training for a group that starts together in September; teams of ten to twelve; sailors\' safety depends on the charts','28109; 10-12','GBP a year; people','UK-ECO-UKHO')
r('fr-cidj','France: two directions, the topographer\'s map of land and sea and the geographer\'s map of what people do; works for IGN, councils, railways, power companies; also at technician level, for example for the soils of vineyards and farms; 2,000 to 2,300 a month for a beginning engineer; five years of study or a two-year technical diploma','2000-2300','EUR a month','FR-CIDJ-CART')
r('fr-isgn','France, national mapping institute IGN, 2026: external competition on degrees for engineers of geographic sciences and computing, in specialities from earth science to artificial intelligence; master\'s level; three grades','7; 3','level; grades','FR-IGN-ISGN')
r('ch-steps','Switzerland, federal topographic office: aerial photographs, laser scanning for the terrain, a landscape model in three dimensions, from it a cartographic model; the content is simplified so that it can be read; partly automatic; every summit, street and house is shown','list','text','CH-SWISSTOPO')
r('ch-job','Switzerland, same page: the profession of cartographer no longer exists under that name; geomaticians do the work, with classical cartography as part of their training; the look of the paper maps goes back to General Dufour','rule','text','CH-SWISSTOPO')
r('us-cia','United States, cartographer at the CIA: eight to ten projects at once in different stages; most are maps that tell a story; meetings with analysts, then with designers and editors about colours, type and content; the task is to choose the right way to show the data; reached straight from college','8-10','projects','US-CIA-CART')
r('us-nga','United States, geospatial intelligence agency, cartographer for nautical charts, October 2026: 57,736 to 101,097 a year; compares foreign charts, notices to mariners, images and depths; has to tell colours and shades apart and see well close up; top secret clearance; no telework','57736-101097','USD a year','US-USAJ-NGA')
r('us-need','United States, federal service: degree in cartography, or 30 semester hours in cartography and related science and mathematics, 6 to 15 of them mathematics or statistics; or four years of experience','30; 6-15; 4','semester hours; years','US-USAJ-NGA; US-USAJ-CART14')
r('us-gs14','United States, Geological Survey, May 2026, cartographer GS-14, 107,446 to 139,684 a year: plans how The National Map is delivered, base maps, services in the cloud','107446-139684','USD a year','US-USAJ-CART14')
r('us-noaa','United States, NOAA cartographer: maps from aerial images after hurricanes, floods and earthquakes; after Hurricane Michael in 2018 a relative found on the agency\'s images the word HELP laid out with fallen trees by a stranded family','2018','year','US-NOAA-CART')
r('nl-kad','Netherlands, Kadaster, land registry and mapping agency, scale 9 from 1 July 2026, one step a year, 36 hours a week: 3,637.37 step 0; 3,970.97 step 2; 4,127.39 step 3; 4,424.46 step 5; 5,010.64 last step (9)','3637.37; 3970.97; 4127.39; 4424.46; 5010.64; 36','EUR a month; hours','NL-KAD-CAO')
r('es-post','Spain, July 2026: newly appointed technical engineers in topography at the national geographic institute: post level 22, specific supplement 5,720.82 a year','22; 5720.82','level; EUR a year','ES-BOE-16942')
r('es-sum','Spain, sum for that post: base pay A2 1,199.52 x 12 + 874.83 x 2, level 22 637.73 x 14, supplement 5,720.82, together 30,792.94; each three years of service add 585.96: 31,378.90 with one, 32,550.82 with three','30792.94; 31378.90; 32550.82','EUR a year','ES-BOE-16942; ES-USAL-26')
c.src('ES-USAL-26','Universidad de Salamanca, state amounts of base pay, seniority and post level of civil servants, 2026','https://www.usal.es/files/basicas_ptgas_funcionario.pdf')
r('es-comp','Spain, November 2026: competition for the corps of technical engineers in topography, 51 places open to all and 15 for internal promotion; several examinations, one of them in English, written and oral','51; 15','places','ES-BOE-24137')
r('in-soi','India, Survey of India, national mapping agency: surveyor pay level 6, 35,400 to 112,400 a month; officer surveyor level 7, proposed for level 8; draughtsmen are not replaced when they retire, their posts become surveyors\' posts','6; 7; 35400-112400','levels; INR a month','IN-SOI-CADRE')
four(c,'fr',((2000,2300),(2047.88,2300),2300,2648.46),'month',12,2026,'GEEE',('carto:fr-cidj','carto:fr-cidj scipay:fr-ie','carto:fr-cidj','scipay:fr-ie'),'Careers service, beginning engineer at the mapping institute; then the scale of a public study engineer.',('','between the scale of a public study engineer and the top of the guide','top of the guide assumed','step of a public study engineer assumed'),desc=('','second step of a public study engineer (scipay:fr-ie) to the top of the careers guide (carto:fr-cidj)','top of the careers guide for beginners (carto:fr-cidj)','public study engineer after ten years (scipay:fr-ie)'),src='FR-CIDJ-CART; FR-JUR-106',unit='EUR a month')
four(c,'nl',(3637.37,(3970.97,4127.39),4424.46,5010.64),'month',12,2026,'EEEE','carto:nl-kad','Land registry and mapping agency, scale 9 of its own agreement, one step a year.','scale 9 of the mapping agency assumed',desc='scale 9 of the land registry and mapping agency (carto:nl-kad), one step a year, scale assumed for a cartographer',src='NL-KAD-CAO',unit='EUR a month')
four(c,'es',(30792.94,(30792.94,31378.90),31378.90,32550.82),'year','',2026,'SSSS','carto:es-sum carto:es-post','National geographic institute, technical engineer in topography, level 22.')
pt_ts(c,'gisa:pt-barc','Municipality of Barcelos, graduate for the geographic and cartographic information system.')
four(c,'br',(9919.94,(10665.13,10834.98),11360.97,13305.80),'month',13,2026,'SSSS','stat:br-ibge occth:br-13','National institute of geography and statistics, technologist with a bachelor\'s; 13 payments.')
ind(c,'6','carto:in-soi','Survey of India, surveyor, pay level 6, basic pay without allowances.')
idn(c,'','Civil service, basic pay of a graduate in grade III; allowances come on top.','EEEE','assumed for a graduate mapping surveyor, no pay for the post found')
sa(c,'8','for a mapping specialist with a degree')
four(c,'us',(57736,(61722,74678),(74678,89508),101097),'year','',2026,'SEEE',('carto:us-nga','carto:us-nga scipay:us-gs','carto:us-nga scipay:us-gs','carto:us-nga'),'Geospatial intelligence agency, from the bottom to the top of the pay band; federal grades between.',('','grades GS-9 and GS-11 assumed','grades GS-11 and GS-12 assumed','top of the band assumed'),desc=('','first step of GS-9 and of GS-11','first step of GS-11 and of GS-12','top of the pay band of the agency (carto:us-nga)'),src='OPM-GS26; US-USAJ-NGA',unit='USD a year')
four(c,'uk',(26451,(28109,33000),(33000,43000),(43000,61000)),'year','',2026,'SGGG',('carto:uk-os','carto:uk-ukho carto:uk-pay','carto:uk-pay','carto:uk-pay'),'Ordnance Survey at first, then the Hydrographic Office and the figures of the careers service.')
d=dict(slug=S,title='Cartographer',no=52,prefix=p,codes='O*NET-SOC 17-1021.00; ISCO-08 2165; SOC 2020 2455; CBO 2148-05',art='a cartographer',plural='cartographers',
img='cartographer-relief-proof',cap='A proof on the light table. On paper a crowded valley shows at once.',
glance=[('The job','Decides what a map shows and how, and draws it on the computer from surveys, aerial photographs and data.','carto:uk-tasks, carto:ch-steps'),
('Route in',"Degree in geography, geomatics or surveying, sometimes design; the craft itself is mostly learnt at work.",'carto:uk-need, carto:uk-os'),
('Licence','None; the national agencies recruit by examination or test.','carto:es-comp, carto:fr-isgn, carto:uk-os'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Office hours, 36 to 42 a week, more before a map goes to print.','carto:nl-kad, carto:uk-ncs, carto:uk-cond'),
('Status','Employee, above all of national mapping agencies, sea-chart offices and armed forces; a few freelances.','carto:uk-emp, carto:uk-cond')],
job=[("A photograph from the air shows everything, and that is exactly what makes it useless on a hike. A map leaves out. Which path stays, which barn goes, how wide may a road be drawn so that it can still be seen? The cartographer decides.",'carto:uk-tasks, carto:ch-steps'),
('From the air to the sheet.',"In Switzerland an aircraft takes the pictures and scans the heights with a laser. Out of that grows a model of the landscape in three dimensions, out of the model a cartographic one, and only then the map.",'carto:ch-steps'),
('Generalising.',"This is the heart of the craft. When the scale gets smaller, five bends of a river have to become three, a village a few squares, and the whole must still be true. Computers do a part of it, people the rest.",'carto:ch-steps, carto:uk-tasks'),
('Design.',"Colours, line widths, symbols, type. A name must not cover the bridge it belongs to.",'carto:uk-tasks, carto:us-cia'),
('Keeping up.',"New roads, new houses, a moved coastline. At the British mapping agency beginners start with such changes.",'carto:uk-os'),
('Charts for ships.',"The safety of ships depends on them. The offices for sea charts compare depths, foreign charts, satellite images and the notices to mariners, and correct without end.",'carto:us-nga, carto:uk-ukho'),
('Maps that tell a story.',"Where do people flee to, how does a disease spread, along which roads do goods travel? Such maps are made for newspapers, ministries and secret services. One cartographer at the CIA has eight to ten of them in work at once.",'carto:us-cia, carto:fr-cidj'),
('After a disaster.',"When a hurricane has passed, the American ocean service publishes fresh aerial images. In 2018 somebody found on them the word HELP, laid out with fallen trees by relatives who were cut off.",'carto:us-noaa'),
('A name that is disappearing.',"The Swiss agency says that the profession of cartographer no longer exists: today geomaticians do the work. Others write geospatial specialist. The task has remained.",'carto:ch-job, carto:uk-ukho, carto:uk-cond')],
people='54/90/74, 50/88/70, 16/58/36, 40/80/61, 26/66/46',reason=(111,12,104,12),why='spatial and visual judgement, some mathematics, great care with detail',
day=[('8.30.',"A mapping agency, the sheet with the new bypass. Overnight the program has inserted the road and shifted what was in the way. On the screen, one farm now lies on the wrong side of the stream.",'carto:uk-os, carto:ch-steps'),
('9.15.',"The aerial photograph beside the map. Farm back where it belongs, the stream pushed a hair to the left. At this scale a hair is four metres.",'carto:uk-tasks'),
('10.30.',"Coffee with the colleague from surveying. Is the track behind the quarry still open? Nobody knows. A note for the next field visit.",'carto:uk-tasks'),
('11.00.',"Names. The new roundabout has one, and the only free place is across a contour line. Smaller type, two words on two lines.",'carto:uk-tasks'),
('13.30.',"Meeting about another product, a thematic map for a ministry. The colour for danger is red, but red is already the motorway.",'carto:us-cia'),
('15.00.',"A proof from the printer, a metre wide, on the table under the lamp. What looked airy on the screen is a tangle on paper. Eight corrections in pencil.",'carto:uk-tasks'),
('16.45.',"Sheet saved, list ticked, handed on for checking by somebody who has not seen it before. That person always finds something.",'carto:uk-os')],
routes=[("Almost nobody studies cartography alone. The subject sits inside geography, geomatics and surveying, and the rest is learnt from colleagues.",'carto:uk-need, carto:uk-os'),
('Geography.',"The common degree in Britain and the United States. The CIA's cartographer liked the presentation of maps better than the analysis of data, and was recruited on campus.",'carto:uk-need, carto:us-cia'),
('Engineering.',"Brazil has a degree in cartographic engineering, Spain and Portugal have geomatics, Indonesia a bachelor in cartography and remote sensing.",'gisa:br-unesp, gisa:es-upm, gisa:pt-geo, gisa:id-ugm'),
('Counted hours.',"The American federal service wants a degree in the subject or 30 semester hours of cartography and related science, of which 6 to 15 in mathematics or statistics. Four years of experience can stand in for them.",'carto:us-need'),
('Straight from school.',"Britain has apprenticeships from technician to degree level. The mapping agency hires assistants without any experience and tests how fast they learn.",'carto:uk-ncs, carto:uk-os'),
('Competitions.',"In France and Spain the state's map-makers are civil servants. The French competition is on degrees, the Spanish one a series of examinations, English included.",'carto:fr-isgn, carto:es-comp'),
('A folder of maps.',"Own maps, even of invented islands, show more than a certificate. Volunteers also map disaster areas for charities.".replace('even of invented islands, show more than a certificate','shown at the interview, help'),'carto:uk-need, carto:uk-emp'),
('Good eyes.',"For sea charts at the American agency one must distinguish colours and their shades.",'carto:us-nga')],
fig1=routes(['Upper\\\\ secondary school','Bachelor in geography\\\\ or geomatics','Apprenticeship or\\\\ technical diploma',"Master's in GIS or\\\\ cartography",'Cartographer','Senior cartographer,\\\\ specialist','Head of a map series\\\\ or product']),
fig1led='carto:uk-need, carto:uk-ncs, carto:fr-cidj',fig1cap="Usual routes. Most of the craft is learnt in the first two years at work.",
rt=dict(fr=(r"\loc{diplôme d'ingénieur} or \loc{master} in geomatics; \loc{BTS} for technicians",'5 or 2 years',r"\loc{Parcoursup}, competition for the school",'carto:fr-cidj, carto:fr-isgn, gisa:fr-geod'),
nl=("bachelor in geography or an applied degree in geomatics",'3 or 4 years',r"\loc{vwo}, or \loc{havo} for the applied degree",'scideg:nl-ba'),
es=(r"\loc{grado en Ingeniería Geomática}, then the state's competition",'4 years + preparation',r"\loc{Bachillerato} and entrance exam",'gisa:es-upm, carto:es-comp'),
pt=(r"\loc{Engenharia Geoespacial} or \loc{Geografia}",'3 years','national access contest','gisa:pt-geo, gisa:pt-barc'),
br=(r"\loc{Engenharia Cartográfica e de Agrimensura}",'5 to 8 years',r"\loc{Enem} or \loc{vestibular}",'gisa:br-unesp, carto:br-years'),
**{'in':("BSc or BTech in geography, geoinformatics or civil engineering",'3 to 4 years','class 12; own entrance tests','gisa:in-nrsc, scideg:in-12')},
id=(r"\loc{Kartografi dan Penginderaan Jauh}, \loc{sarjana}",'4 years','school record, national test or own test','gisa:id-ugm, dev:id-s1'),
sa=("bachelor in geography or surveying",'4 years','school marks and two national tests','dev:sa-bach'),
us=("bachelor with 30 semester hours in cartography and related subjects",'4 years','own selection by each university','carto:us-need'),
uk=("BSc in geography or surveying, or an apprenticeship",'3 years','A levels, or a contract with an employer','carto:uk-need, carto:uk-ncs')),
sel=[('Spain, the corps.',"51 places open to all in the competition of November 2026, 15 more for civil servants of lower grades. That is large for so small a profession.".replace(' That is large for so small a profession.',''),'carto:es-comp'),
('Yogyakarta.',"100 places a year in cartography and remote sensing, one of the few first degrees that carry the word in the name.".replace(', one of the few first degrees that carry the word in the name',''),'gisa:id-ugm'),
('São Paulo state.',"Unesp has 26 places in cartographic engineering, on its campus in Presidente Prudente.",'gisa:br-unesp'),
('Madrid.',"A mark of 7.280 out of 14 was enough for geomatic engineering in 2026.",'gisa:es-upm'),
('Lisbon.',"20 places in geospatial engineering for 2026.",'gisa:pt-geo'),
('Edinburgh.',"In 2025 the BSc in geography made offers to 43~\\% of the applicants from the rest of the United Kingdom and Ireland, the MA to 61~\\%.",'gisa:uk-edin'),
('Southampton.',"The British mapping agency sorts its applicants by a short letter, a learning test on the computer and two hours among the cartographers.",'carto:uk-os'),
('A small world.',"In Britain many vacancies travel by word of mouth, and by no means all of them say cartographer.",'carto:uk-cond')],
st=dict(fr=('Géodata Paris, the school of the mapping institute','competition; paid places for civil servants','gisa:fr-geod, carto:fr-isgn'),
nl=('Universities, geography','diploma of the right school type','scideg:nl-ba'),
es=('Corps of technical engineers in topography','51 places open to all (2026)','carto:es-comp'),
pt=(r'Universidade de Lisboa, \loc{Engenharia Geoespacial}','20 places; last mark 114.8 out of 200','gisa:pt-geo'),
br=(r'Unesp, \loc{Engenharia Cartográfica e de Agrimensura}','26 places (2026)','gisa:br-unesp'),
**{'in':('National Remote Sensing Centre, project posts','for graduates in geoinformatics (2026)','gisa:in-nrsc')},
id=(r'Universitas Gadjah Mada, \loc{Kartografi dan Penginderaan Jauh}','100 places','gisa:id-ugm'),
sa=('Public universities, bachelor','school marks and two national tests','dev:sa-bach, scideg:sa-ksu'),
us=('Geospatial intelligence agency, Springfield','degree or four years of experience','carto:us-need'),
uk=('Ordnance Survey, assistant cartographer','learning test and a session of two hours','carto:uk-os')),
meas="Pay before tax, counted from the first post after the degree. The figures come mostly from national mapping agencies, the largest employers. The Spanish ones are added up from base pay, post level, supplement and seniority; bonuses for results are left out, as are the French, Indian and Indonesian allowances. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c)+', carto:uk-emp',
pay=[('Britain.',"\\gbp{26451} for an assistant at Ordnance Survey, \\gbp{28109} for a beginner at the Hydrographic Office, both in 2026. Senior people earn \\gbp{43000} to \\gbp{61000}.",'carto:uk-os, carto:uk-ukho, carto:uk-pay'),
('United States.',"\\usd{57736} to \\usd{101097} for a maker of sea charts. A federal cartographer who plans the national map for the whole country earns from \\usd{107446}. The median of the occupation is \\usd{81390}.",'carto:us-nga, carto:us-gs14, scipay:us-171021'),
('Netherlands.',"The land registry, which also makes the maps, has an agreement of its own. Scale 9 runs from \\eur{3637.37} to \\eur{5010.64} a month for 36 hours.",'carto:nl-kad'),
('Spain.',"\\eur{30792.94} a year for a new civil servant in the corps, and \\eur{585.96} more for every three years of service.",'carto:es-sum'),
('Brazil.',"\\brl{9919.94} a month at the start in the institute for geography and statistics, \\brl{13305.80} after ten years.",'stat:br-ibge')],
cond=[('Where.',"At a desk, in a team. The land one draws is seen on screens more often than on foot.".replace(' The land one draws is seen on screens more often than on foot.',''),'carto:uk-cond'),
('Hours.',"37 to 42 a week in Britain, 36 at the Dutch agency. Before a deadline for printing it can be later.",'carto:uk-ncs, carto:nl-kad, carto:uk-cond'),
('From home.',"Possible in part at Ordnance Survey after the first months. For secret work at the American agency, not at all.".replace('after the first months','once the training is over'),'carto:uk-os, carto:us-nga'),
('Responsibility.',"A sailor trusts the depth on the chart. Everything is therefore checked by a second person, and corrections go out all year.".replace(' Everything is therefore checked by a second person, and corrections go out all year.',' The British office tells its beginners so on the first page.'),'carto:uk-ukho'),
('What is hard.',"Small steps, strict rules, a great many of them. The number of employers is limited, and moving house may be the price of a better post.",'carto:uk-os, carto:uk-cond, carto:uk-relo'),
('What people like.',"To make something beautiful that is also right. The cartographer of the CIA says that every map asks for another way to show its data.",'carto:us-cia')],
fig2=moves(['Assistant,\\\\ trainee','Cartographer','Senior cartographer,\\\\ product manager','Head of mapping'],['GIS analysis,\\\\ web maps','Remote sensing,\\\\ photogrammetry','Graphic design,\\\\ publishing','Surveying']),
fig2led='carto:uk-os, carto:uk-cond, carto:uk-tasks, carto:uk-need',fig2cap='Common moves. Dashed: neighbouring fields.',
lead=[('Two years to the title.',"At Ordnance Survey an assistant can expect to become a cartographer after about two years, with more freedom and wider tasks.",'carto:uk-os'),
('Responsibility for a product.',"A series of walking maps, an atlas, an app: with it come costs, printers, deadlines and staff.".replace('A series of walking maps, an atlas, an app: with it','With seniority'),'carto:uk-tasks'),
('Planning for a nation.',"At the top of the American service somebody works out how the maps of the whole country reach their users, more and more through the cloud.",'carto:us-gs14'),
('Specialising.',"Three-dimensional models, moving maps, aerial photographs, geographic databases.",'carto:uk-relo'),
('Freelance.',"Experienced cartographers draw for publishers and other map firms at a fee they negotiate.",'carto:uk-cond, carto:uk-relo'),
('Agencies in change.',"India no longer replaces its draughtsmen when they retire; their posts go to the surveyors.",'carto:in-soi')],
rel=[r"\textbf{GIS analyst} (\cref{ch:gis-analyst}): asks questions of the same data.",r"\textbf{Remote sensing scientist} (this book): reads the images from which maps are made.",
r"\textbf{Land surveyor} (Book 1): measures in the field what the map will show.",r"\textbf{Graphic designer} (Book 13): type, colour and layout for other messages.",
r"\textbf{Geologist} (\cref{ch:geologist}): draws maps of what lies under the soil.",r"\textbf{Oceanographer} (\cref{ch:oceanographer}): supplies depths and currents."],
prompt="""A bright room in a mapping agency: a cartographer, a man of about sixty of Middle Eastern appearance with a short white beard and glasses pushed up on his forehead, in a
dark blue cardigan, bends over a large printed relief map of mountains on a lit table and points with a pencil at a valley. A young woman of East Asian appearance next to him
holds a magnifying lens. The map shows only shaded relief, forests and rivers, without any writing. A window with plane trees behind. Landscape format, realistic photograph
style, ordinary natural faces, not any real person. No readable text, no numbers, no logo or brand.""")
r('uk-relo','United Kingdom, Prospects, career paths: people in small firms may have to move to advance; specialities such as photogrammetry, three-dimensional pictures and animated maps; freelance supply to other map companies and publishers, at a negotiated fee','rule','text','UK-PROSP-CART')
r('br-years','Brazil, Unesp 2026: length of the degree in cartographic engineering','5-8','years','BR-UNESP-MAN2026')
c.src('BR-UNESP-MAN2026','Universidade Estadual Paulista (Unesp), ``Vestibular Unesp 2026: Manual do Candidato\'\'','https://vestibular.unesp.br/Home/manualdocandidato/vestibular-unesp-2026----manual-do-candidato.pdf')
u=finish(c); fin(d,c,u)
