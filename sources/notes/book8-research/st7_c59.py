from h import *
from fin import fin
S='sustainability-consultant'; p='susc'
c=C(S,p,'sustainability consultant',59,intro="Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`), environmental consultant (`envc:*`), ecologist (`ecolo:es-ing`), GIS analyst (`gisa:*`).\nCodes (not printed): O*NET-SOC 13-1199.05; ISCO-08 2133, 2421; SOC 2020 2152; ROME A1303; CBO 2140-10.\nNot read or not used: magnet.me 1055960, 1061645, 1061644 (410), 1054728 (404), greenhouse.io pages of Greenplaces (empty), cleanenergyresourceteams.org (403), syr.gov, planning.org, climatechangecareers.com, cstep.in (404), agirpourlatransition.ademe.fr and consilium.europa.eu (403), recrutement.ademe.fr (no answer), fra.europa.eu (empty), jobs.makesense.org (its terms could not be read, its pay figures not used), travail-industrie.com, michaelpage.fr, jooble.org, getclera.com, indeed.com (not opened), salario.com.br (barred), jobs.ac.uk DTL346 (gone), National Careers Service (no such profile).")
s=c.src; r=c.row
s('UK-PROSP-SUS','Prospects, job profile, sustainability consultant, December 2026','https://www.prospects.ac.uk/job-profiles/sustainability-consultant')
s('UK-DUNDEE-SUS','Dundee City Council, vacancy, senior sustainability and climate change officer, 2026','https://myjobscotland.gov.uk/councils/dundee-city-council/jobs/senior-sustainability-climate-change-officer-466261')
s('UK-NOTT-ENV','University of Nottingham, vacancy, senior environmental officer, November 2026','https://www.jobs.ac.uk/job/DTM804/senior-environmental-officer-fixed-term-maternity-cover')
s('FR-ABC-GUIDE','Association Bilan Carbone, methodological guidelines, version 8','https://abc-transitionbascarbone.fr/wp-content/uploads/2022/03/guide-methodologique-en-v2.pdf')
s('EU-EP-OMNI','European Parliament, legislative train, reporting on sustainability, first omnibus package','https://www.europarl.europa.eu/legislative-train/package-simplification-business/file-first-omnibus-package-on-sustainability-proposal-amending-csrd-and-csddd')
s('EU-EP-DEAL','European Parliament, press release on the rules for sustainability reporting, December 2025','https://europarl.europa.eu/news/en/press-room/20251208IPR32080/deal-on-updated-sustainability-reporting-and-due-diligence-rules')
s('NL-HURACAN','Huracan Technical Advisory, vacancy, sustainability adviser, on Magnet.me, 2026','https://magnet.me/nl-NL/vacature/1053365/adviseur-duurzaamheid')
s('ES-BOE-17058','Boletín Oficial del Estado, pay tables 2025 and 2026 of the agreement of property agencies, July 2026','https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-17058')
s('US-NYC-SUS','New York City, Department of Design and Construction, vacancy, coordinator (sustainability), 2026','https://cityjobs.nyc.gov/job/788527')
s('US-DURANGO','City of Durango, vacancy, sustainability program manager, 2026','https://www.governmentjobs.com/careers/durangoco/jobs/newprint/5583183')
r('uk-tasks','United Kingdom, tasks: collects and analyses data on emissions, energy, water, waste to find a starting point; site visits; advises on standards and laws; strategies, targets, reports; compares costs and benefits; presents recommendations; works with architects, engineers, contractors; helps to prepare bids; budgets and deadlines','list','text','UK-PROSP-SUS')
r('uk-areas','United Kingdom, same page, fields: buildings; carbon and climate; company strategy and reporting; use of water and materials, waste; supply chains','5','fields','UK-PROSP-SUS')
r('uk-pay','United Kingdom, same page, pay guide (JustEng salary guide 2026): graduates 25,000 to 33,000 a year; two to five years of experience 33,000 to 48,000; five to ten years 48,000 to 65,000; principals and directors considerably more','25000-33000; 33000-48000; 48000-65000','GBP a year','UK-PROSP-SUS')
r('uk-cond','United Kingdom, same page: Monday to Friday, 9.00 to 17.30, longer before deadlines; travel to sites and clients, sometimes overnight; often partly from home; some fixed-term posts, freelance work with experience','9-17.30','hours','UK-PROSP-SUS')
r('uk-route','United Kingdom, same page: a degree is common; architecture, biology, building management, business, civil engineering, economics, environmental science, geography, mechanical engineering, sustainability, town planning; junior post with a two-year degree possible; degree apprenticeship as environmental practitioner (level 6); a postgraduate course is not usually needed','11; 6','subjects; level','UK-PROSP-SUS')
r('uk-comp','United Kingdom, same page: competition for graduate posts can be strong; placements, volunteering, measuring the waste of a student union or the footprint of a product as experience','rule','text','UK-PROSP-SUS')
r('uk-emp','United Kingdom, same page: small specialist firms to large ones, building and engineering firms, environmental and management consultancies; charities, universities, companies and government have teams of their own','list','text','UK-PROSP-SUS')
r('uk-up','United Kingdom, same page: first years with an experienced colleague; then small projects of one\'s own; later larger projects, junior staff, winning work; or a post inside a company, public policy, independence; rating schemes for buildings; membership and chartered status','list','text','UK-PROSP-SUS')
r('uk-dundee','United Kingdom, Dundee, senior sustainability and climate change officer, 2026: 48,926 to 54,598 a year, 37 hours, partly from home; carbon management, partners, data and scenarios on the way to net zero; reports and business cases','48926-54598; 37','GBP a year; hours','UK-DUNDEE-SUS')
r('uk-nott','United Kingdom, Nottingham, university, senior environmental officer, November 2026: 35,608 to 47,389 a year; projects with colleagues and students; environmental management systems; degree or proven experience','35608-47389','GBP a year','UK-NOTT-ENV')
r('fr-steps','France, method for a carbon inventory: raising awareness; setting the limits; collecting and using the data, usually for one year; plan of action; report. Collecting the data takes the most time. Averages are easy to find but very uncertain','5; 1','stages; year','FR-ABC-GUIDE')
r('fr-scope','France, same method: counts direct and indirect emissions, among them freight, travel of the staff to work, purchases, use and end of life of products; activity data are converted into carbon dioxide by emission factors; an outside consultant may help the project manager of the organisation','list','text','FR-ABC-GUIDE')
r('fr-case','France, same method, example of a drug company: a factory, a storage centre, offices and travelling sales staff','case','text','FR-ABC-GUIDE')
r('eu-rule','European Union, rules agreed in December 2025: only companies with more than 1,000 employees on average and more than 450 million euros of turnover have to report on social and environmental matters','1000; 450','employees; EUR million','EU-EP-OMNI')
r('eu-small','European Union, same rules: smaller companies may refuse to hand large ones more information than a voluntary standard lays down','rule','text','EU-EP-DEAL')
r('nl-hur','Netherlands, Amsterdam, consultancy for towns and provinces, 2026: 3,200 to 5,500 a month; at least five years of experience; turns abstract goals into plans that can be carried out, for example electric boats; talks with outside parties until a timetable stands','3200-5500; 5','EUR a month; years','NL-HURACAN')
r('es-imm','Spain, agreement of property agencies, 2026: technician for sustainability, certification and energy efficiency, at least 19,396.14 a year','19396.14','EUR a year','ES-BOE-17058')
r('us-nyc','United States, New York, 2026: coordinator for sustainability in the department that builds streets and sewers, 66,330 to 76,279 a year; data, tools, guidelines, workshops, certificates for projects; degree in civil engineering and one year of experience or a master\'s','66330-76279; 1','USD a year; year','US-NYC-SUS')
r('us-dur','United States, Durango, Colorado, 2026: sustainability program manager, 80,385 to 90,000 a year at the start, up to 112,538 later; at least five years of experience, a master\'s counts for up to two; grants, contractors, talks to the city council, some evenings and weekends','80385-90000; 112538; 5; 2','USD a year; USD a year; years; years','US-DURANGO')
four(c,'fr',(2240,(2315,2530),2850,(3275,3650)),'month',12,2026,'AAEE','envc:fr-syntec','Minimum of the agreement of consultancies: positions 1.2, 2.1, 2.2, 2.3 to 3.1.',('','','position 2.2 assumed','positions 2.3 to 3.1 assumed'),desc=('','','position 2.2 of the agreement (envc:fr-syntec) assumed','positions 2.3 to 3.1 of the agreement (envc:fr-syntec) assumed'),src='FR-PAYFIT',unit='EUR a month')
four(c,'nl',(3110,3729,(3200,5500),5381),'month',12,2026,'EESE',('envc:nl-sweco','envc:nl-sweco','susc:nl-hur','envc:nl-sweco'),'Scales of one engineering consultancy; at five years the advertised pay of a firm that advises towns.',('lowest pay of scale 8 assumed','normal pay of scale 8 assumed','','top of scale 10 assumed'),desc=('scale 8 of an engineering consultancy, lowest pay (envc:nl-sweco), assumed','scale 8, normal pay (envc:nl-sweco), assumed','','scale 10, highest pay (envc:nl-sweco), assumed'),src='NL-SWECO',unit='EUR a month')
four(c,'es',(19396.14,22224.26,28664.12,28664.12),'year','',2026,'AAEE',('susc:es-imm','ecolo:es-ing','ecolo:es-ing','ecolo:es-ing'),'Minimum pay of two agreements: property agencies, then engineering consultancies (tables of 2024).',('','','level 1 of the engineering agreement assumed','the same level assumed, no raise found'),desc=('','','level 1 of the agreement of engineering companies (ecolo:es-ing) assumed','level 1 of the same agreement assumed; it names no raise with the years'),src='ES-ING-24',unit='EUR a year')
pt_ts(c,'','No published pay of a consultancy found: graduate scale of the state; 14 payments.','EEEE','no published pay of a consultancy found, graduate scale of the state assumed')
four(c,'br',(8372.39,11293.70,11293.70,11293.70),'month',13,2025,'AAEE','envc:br-sin occth:br-13','Minimum of registered engineers in the consultancies of São Paulo; people with other degrees are not covered.',('','','the same minimum assumed','the same minimum assumed'),desc=('','','the minimum after two years (envc:br-sin) assumed, no further step named','the minimum after two years (envc:br-sin) assumed, no further step named'),src='BR-SINAENCO',unit='BRL a month')
four(c,'in',(44900,(47600,49000),90000,90000),'month',12,2026,'EESE',('scipay:in-l7','scipay:in-l7','envc:in-natcom','envc:in-natcom'),'State scale first, then a consultant for the national climate reports, all allowances included.',('state pay level 7 assumed','the same level assumed','','the same pay assumed'),desc=('no pay of a consultancy found; state pay level 7 (scipay:in-l7) assumed','state pay level 7 (scipay:in-l7) assumed','','pay of the same grade, for up to ten years of experience (envc:in-natcom), assumed'),src='IN-7CPC-RULES',unit='INR a month')
idn(c,'','No pay of a consultancy found: basic pay of a graduate in the civil service, grade III.','EEEE','no pay of a consultancy found; civil-service scale assumed')
sa(c,'7','no published pay found')
four(c,'us',(47880,(66330,76279),(80385,90000),112538),'year','',2026,'ESSE',('scipay:us-131199x05','susc:us-nyc','susc:us-dur','susc:us-dur'),'City posts in New York and Colorado; entry from the national survey.',('tenth percentile of the occupation','','','top of the range assumed'),desc=('a tenth of all sustainability specialists earn less than this (scipay:us-131199x05); taken as entry pay','','','top of the range of the post in Durango (susc:us-dur), assumed after five more years'),src='US-DURANGO',unit='USD a year')
four(c,'uk',((25000,33000),(33000,48000),(48000,65000),(48000,65000)),'year','',2026,'GGGG','susc:uk-pay','Pay guide of the graduate careers service.')
d=dict(slug=S,title='Sustainability consultant',no=59,prefix=p,codes='O*NET-SOC 13-1199.05; ISCO-08 2133, 2421; SOC 2020 2152; ROME A1303; CBO 2140-10',art='a sustainability consultant',plural='sustainability consultants',
img='sustainability-consultant-visit',cap='Where does the heat go? Much of the work is asking people who know their building.',
glance=[('The job','Measures what an organisation does to climate and environment, and advises how to reduce it.','susc:uk-tasks'),
('Route in','A degree in one of many subjects, from geography to mechanical engineering.','susc:uk-route'),
('Licence','None; certificates for methods and buildings help.','susc:uk-up, susc:us-nyc'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Office hours, longer before a deadline; trips to clients.','susc:uk-cond'),
('Status','Employee of a consultancy or an engineering firm, or inside a company, town or university; later also freelance.','susc:uk-emp, susc:uk-cond')],
job=[("How much carbon dioxide belongs to a tablet for headaches? The factory, the lorries, the sales staff in their cars, the heating in the office: somebody has to find the figures, add them up and say where a change is worth the money.".replace("How much carbon dioxide belongs to a tablet for headaches? The factory, the lorries, the sales staff in their cars, the heating in the office:","How much carbon dioxide does a drug company cause? A factory, a storage centre, offices, sales staff on the road:"),'susc:fr-case, susc:uk-tasks'),
('Finding a starting point.',"Data on energy, water, waste and emissions come first. Only then can anybody say later whether things have improved.",'susc:uk-tasks'),
('In five stages.',"The French method for a carbon inventory begins by explaining to everybody what it is for. The limits are set next, then come the data, the plan of action and the report.",'susc:fr-steps'),
('Setting the limits.',"Does the way to work of the staff count? The French method includes it, together with freight, purchases and what becomes of a product when it is thrown away.",'susc:fr-scope'),
('Collecting.',"This takes the most time. Averages are easy to find, but so uncertain that the method advises against them.",'susc:fr-steps'),
('Advising.',"Then the options are compared: what does it cost, what does it save? The client must know what to do first.",'susc:uk-tasks'),
('Reporting.',"In the European Union only companies with more than 1,000 employees and more than 450 million euros of turnover have to report on environmental and social matters, under rules agreed in December 2025. Smaller suppliers may refuse questions that go too far.",'susc:eu-rule, susc:eu-small'),
('Suppliers.',"The inventory counts purchases too. Consultants assess suppliers and help clients to buy goods that do less harm.",'susc:uk-areas, susc:fr-scope'),
('Buildings.',"One branch deals with houses and offices, the energy they use and the emissions caused by building them. In New York a coordinator does this for streets and sewers.",'susc:uk-areas, susc:us-nyc'),
('For towns.',"A firm in Amsterdam advises towns and provinces. Its people turn a goal on paper into a plan with dates, for electric boats for instance.",'susc:nl-hur')],
people='40/84/62, 56/92/76, 44/84/66, 46/82/64, 30/66/46',reason=(114,13,112,12),why='sums, reading and writing, and a feeling for what a client can really do',
day=[('8.50.',"The train to the client. A frozen-food factory, 14 cold rooms. The spreadsheet has 212 rows, 60 of them empty.",'susc:uk-cond, susc:fr-steps'),
('10.00.',"The technical manager has the electricity bills in a folder and the refrigerant in his head. How much was topped up last year? A look at the ceiling. A lot.",'susc:uk-tasks, susc:fr-scope'),
('11.15.',"Round the site. A door to the cold store stands open while three pallets wait. Nobody had thought of the door.",'susc:uk-tasks'),
('13.00.',"Sandwich with the purchasing department. Where does the packaging come from? Two suppliers have answered; the third writes that it does not have to.",'susc:eu-small, susc:uk-areas'),
('15.10.',"On the train back. Units again: one bill is in kilowatt hours, the other in cubic metres of gas.",'susc:fr-scope'),
('16.40.',"At the desk. The solar roof that the board wants comes fourth on the list. First comes the refrigerant.",'susc:uk-tasks'),
('17.20.',"How does one say that politely? The first slide is rewritten for the third time.",'susc:uk-tasks')],
routes=[("No subject leads straight to this job, and that is its charm: the British careers service lists eleven, among them architecture, economics, biology and town planning.".replace("No subject leads straight to this job, and that is its charm: the British careers service lists eleven, among them architecture, economics, biology and town planning.","Many subjects lead to this job. The British careers service lists eleven, among them architecture, economics, biology and town planning."),'susc:uk-route'),
('Environmental science or engineering.',"The classic way, with courses on air, water, soil and law.".replace(", with courses on air, water, soil and law","; in Brazil and Portugal environmental engineering is a degree of its own"),'envc:br-unesp, scist:pt-ul-ambiente'),
('Engineering.',"Whoever wants to work on buildings or streets is well served by civil or mechanical engineering. New York asked for civil engineering.",'susc:uk-route, susc:us-nyc'),
('Business and economics.',"Useful where it is about strategy, supply chains and reports.",'susc:uk-route, susc:uk-areas'),
('An apprenticeship.',"In England a contract with an employer can lead to a degree as environmental practitioner.",'susc:uk-route'),
('Practice before the first post.',"The British careers service suggests volunteering for nature conservation or a local energy project. An application should say what was measured, how the data were checked and what was recommended.",'susc:uk-comp2'),
('Without a full degree.',"A junior post is possible in Britain with a shorter course, and the degree can follow.",'susc:uk-route'),
('Further training.',"A master's is seldom needed at the beginning, but helps people who come from another field. Later there are courses for rating schemes of buildings and professional membership.".replace("is seldom needed at the beginning","is not usually needed at the beginning in Britain"),'susc:uk-route, susc:uk-up')],
fig1=routes(['Upper\\\\ secondary school','Bachelor in science,\\\\ engineering, business','Apprenticeship\\\\ or short course',"Master's in\\\\ sustainability",'Junior consultant,\\\\ analyst','Post in a company,\\\\ town or university','Consultant']),
fig1led='susc:uk-route, susc:uk-emp',fig1cap="Usual routes. The master's helps mainly those who change subject.",
rt=dict(fr=(r"\loc{master} in environment, engineering school or business school",'5 years',r"\loc{Parcoursup}, then a selective master's or competition",'scideg:fr-lic, scist:fr-gb-laroche'),
nl=("applied or university bachelor",'3 or 4 years',r"\loc{havo} or \loc{vwo}",'scideg:nl-ba, susc:nl-hur'),
es=(r"\loc{grado} in environmental sciences, engineering or business",'4 years',r"\loc{Bachillerato} and entrance exam",'scideg:es-ba, scist:es-mad'),
pt=(r"\loc{licenciatura}, for example \loc{Engenharia do Ambiente}",'3 years','national access contest','scist:pt-ul-ambiente'),
br=(r"\loc{Engenharia Ambiental} or another degree",'4 to 8 years',r"\loc{Enem} or \loc{vestibular}",'envc:br-unesp, scideg:br-enem'),
**{'in':("bachelor, then a master's",'3 + 2 or 4 + 2 years','class 12; own entrance tests','scideg:in-12, envc:in-natcom')},
id=(r"\loc{sarjana} in environmental engineering or another subject",'4 years','school record, national test or own test','scist:id-ui, dev:id-s1'),
sa=("bachelor in science, engineering or business",'4 years','school marks and two national tests','dev:sa-bach'),
us=("bachelor in environmental management, policy or engineering",'4 years','own selection by each university','susc:us-dur, susc:us-nyc'),
uk=("degree in one of many subjects, or an apprenticeship",'3 years or more','A levels, or a contract with an employer','susc:uk-route')),
sel=[('Britain.',"Competition for graduate posts can be strong. A placement helps, or a project of one's own: the waste of the student union, the footprint of a product.",'susc:uk-comp'),
('Jakarta.',"36 of 880 applicants got into environmental engineering at Universitas Indonesia by the national test of 2026.",'scist:id-ui'),
('Lisbon.',"19 places in environmental engineering at the agronomy school; last mark 118.5 out of 200.",'scist:pt-ul-ambiente'),
('Madrid.',"Environmental technology at the Politécnica needed 6.524 out of 14 in 2026.",'envc:es-upm'),
('Unesp.',"Four campuses in the state of São Paulo teach environmental engineering, with 24 to 32 places each.",'envc:br-unesp'),
('Delhi.',"A consultant for the national climate reports needs a master's and more than five years of experience.",'envc:in-natcom'),
('Durango, Colorado.',"Five years of experience for the city's programme; a master's counts for up to two of them.",'susc:us-dur')],
st=dict(fr=(r"IUT La Roche-sur-Yon, \loc{BUT} with environmental track",'52 places; 837 applicants (2026)','scist:fr-gb-laroche'),
nl=('Consultancy for towns and provinces','five years of experience','susc:nl-hur'),
es=(r'Universidad Politécnica de Madrid, \loc{Tecnologías Ambientales}','last mark 6.524 out of 14 (2026)','envc:es-upm'),
pt=(r'Universidade de Lisboa, \loc{Engenharia do Ambiente}','19 places; last mark 118.5 out of 200','scist:pt-ul-ambiente'),
br=(r'Unesp, \loc{Engenharia Ambiental}','24 to 32 places a campus (2026)','envc:br-unesp'),
**{'in':('Environment ministry, consultant',"master's and more than five years",'envc:in-natcom')},
id=(r'Universitas Indonesia, \loc{Teknik Lingkungan}','36 of 880 in the national test (2026)','scist:id-ui'),
sa=('Public universities, bachelor','school marks and two national tests','dev:sa-bach, scideg:sa-ksu'),
us=('New York, coordinator','civil engineering and a year of experience','susc:us-nyc'),
uk=('Consultancies, graduate schemes','competition can be strong','susc:uk-comp')),
meas="Pay before tax. The French, Spanish and Brazilian figures are minimum pay of agreements; many firms pay more. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.".replace("; many firms pay more",""),
measled=meas(c),
pay=[('Britain.',"\\gbp{25000} to \\gbp{33000} for graduates, \\gbp{33000} to \\gbp{48000} after two to five years, up to \\gbp{65000} after that. Directors earn considerably more.",'susc:uk-pay'),
('In a town hall.',"Dundee offered \\gbp{48926} to \\gbp{54598} for a senior officer.",'susc:uk-dundee'),
('At a university.',"Nottingham offered \\gbp{35608} to \\gbp{47389}, for a limited time.",'susc:uk-nott'),
('United States.',"The middle sustainability specialist earns \\usd{83050} a year, the best-paid tenth more than \\usd{150010}.",'scipay:us-131199x05'),
('Durango, Colorado.',"\\usd{80385} to \\usd{90000} at the start for the head of the city's programme, \\usd{112538} at the top.",'susc:us-dur'),
('Netherlands.',"\\eur{3200} to \\eur{5500} a month at the firm that advises towns.",'susc:nl-hur'),
('Spain.',"The agreement of the property agencies knows a technician for sustainability and energy: at least \\eur{19396} a year in 2026.",'susc:es-imm'),
('India.',"\\inr{90000} a month, everything included, for the consultant at the ministry.",'envc:in-natcom')],
cond=[('Where.',"At a desk, in the client's meeting room, on a building site or in a boiler house. Many British firms allow some days at home.".replace("At a desk, in the client's meeting room, on a building site or in a boiler house. Many British firms allow some days at home.","At a desk, at meetings with clients and on visits to their sites. Some employers in Britain let people write and calculate at home."),'susc:uk-cond, susc:uk-tasks'),
('Hours.',"In Britain usually nine to half past five, longer when a report is due, and sometimes a night in a hotel.".replace("a night in a hotel","a night away"),'susc:uk-cond'),
('Deadlines and money.',"Every project has a budget and a date. Preparing bids for the next one is part of the work.",'susc:uk-tasks'),
('With whom.',"Architects, engineers and contractors put the advice into practice. At a university colleagues and students take part, in a town other public bodies and partners.",'susc:uk-tasks, susc:uk-nott, susc:uk-dundee'),
('Evenings.',"In a town the public is part of it: talks to the council, events, some weekends.",'susc:us-dur'),
('Between two sides.',"The project team wants one thing, the client another. British employers look for people who can settle that.".replace("British employers look for people who can settle that.","Settling that belongs to the skills the careers service lists."),'susc:uk-skill'),
('Beginners and freelances.',"Graduates start in firms large and small. Freelance work usually comes later, once there is experience to sell; some posts last only as long as a project.",'susc:uk-emp, susc:uk-cond'),
('Rules that move.',"The European duty to report was cut back before many companies had begun with it. Whoever sells advice on a rule has to learn the next one quickly.".replace("The European duty to report was cut back before many companies had begun with it. Whoever sells advice on a rule has to learn the next one quickly.","The European rules on reporting were narrowed in December 2025. Keeping up with laws and methods never ends."),'susc:eu-rule, susc:uk-up')],
fig2=moves(['Junior\\\\ consultant','Consultant','Senior consultant,\\\\ project leader','Principal,\\\\ director'],['Company\\\\ sustainability team','Town or\\\\ university','Public\\\\ policy','Own\\\\ firm']),
fig2led='susc:uk-up, susc:uk-emp',fig2cap='Common moves. Dashed: other employers and independence.',
lead=[('The first years.',"Gathering data, doing assessments, drafting reports, beside somebody with more experience.",'susc:uk-up'),
('Projects of one\'s own.',"After several years small ones, then larger ones, with junior colleagues to look after.",'susc:uk-up'),
('Principal or director.',"Several projects at once, a team, and the task of finding new clients.",'susc:uk-up'),
('In a town hall.',"The senior officer in Dundee works on the way to net zero with data and scenarios, and writes business cases for the management.",'susc:uk-dundee'),
('Changing sides.',"Many clients have a sustainability team of their own. Companies, charities, universities and government all hire.".replace("Many clients have a sustainability team of their own. Companies","Companies"),'susc:uk-emp'),
('A specialist.',"Buildings, carbon, company reports, supply chains, water and materials: people can work across several of these fields or choose one of them.",'susc:uk-areas'),
('Independent.',"With experience and enough contacts some set up on their own.".replace(" and enough contacts",""),'susc:uk-up, susc:uk-cond')],
rel=[r"\textbf{Environmental consultant} (\cref{ch:environmental-consultant}): takes samples where this job takes figures.",r"\textbf{Waste management officer} (\cref{ch:waste-management-officer}): organises what the report recommends.",
r"\textbf{Climate scientist} (\cref{ch:climate-scientist}): works out what the emissions do.",r"\textbf{Environmental engineer} (Book 6): builds the plant.",
r"\textbf{Data analyst} (Book 7): also spends most of the time on getting the figures right."],
prompt="""Inside the plant room of a large building: a sustainability consultant, a woman in her forties of West African appearance in a blazer, safety vest and sturdy shoes, points at insulated heating pipes and asks a question;
a caretaker, a man in his sixties of Mediterranean appearance in work clothes, explains with one hand on a valve, while a young colleague of East Asian appearance takes notes on a paper pad. Warm light from a small window.
Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo or brand, no screen.""")
r('uk-comp2','United Kingdom, same page: volunteering on a conservation or community energy project; in applications explain what was measured, how the data were checked, what was recommended','rule','text','UK-PROSP-SUS')
r('uk-skill','United Kingdom, same page, skills: communication and negotiation, to agree priorities and handle differences between project teams and clients','list','text','UK-PROSP-SUS')
u=finish(c); fin(d,c,u)
