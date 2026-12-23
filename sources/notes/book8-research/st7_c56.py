from h import *
from fin import fin
S='nature-conservation-officer'; p='natco'
c=C(S,p,'nature conservation officer',56,intro="Pay counts from the first post after the degree. Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`), ecologist (`ecolo:nl-utr`), wildlife biologist (`wildb:es-fb`), conservation biologist (`cnsb:es-fb1`, `cnsb:uk-ne`), park ranger (`prang:in-ladder`, `prang:fr-job`).\nCodes (not printed): O*NET-SOC 19-1031.00, 11-9121.02; ISCO-08 2133; SOC 2020 2151; ROME A1204; CBO 2140-10.\nNot read or not used: naturalresourceswales.gov.uk vacancy pages 203818 and 203912 (404), greenjobs.co.uk (vacancies withdrawn), magnet.me 1052786 and 1056355 (410), parcs-naturels-regionaux.fr offers (404), dbm.maryland.gov (403), findajob.dwp.gov.uk (503), lantra.co.uk (closed to Claude by robots.txt), salaristabel.nl and nl.indeed.com (not used), wdeftksa.com (job portal, not used).")
s=c.src; r=c.row
s('UK-PROSP-NCO','Prospects, job profile, nature conservation officer','https://www.prospects.ac.uk/job-profiles/nature-conservation-officer')
s('UK-NCS-CO','National Careers Service, countryside officer','https://nationalcareers.service.gov.uk/job-profiles/countryside-officer')
s('UK-PERTH-B','Perth and Kinross Council, vacancy, biodiversity initiatives officer, 2026','https://myjobscotland.gov.uk/councils/perth-and-kinross-council/jobs/biodiversity-initiatives-officer-grow-wild-pullar-house-perth-465634')
s('UK-HIGH-E','Highland Council, vacancy, ecology officer, Inverness, 2026','https://myjobscotland.gov.uk/councils/highland-council/jobs/ecology-officer-inverness-481349')
s('UK-ELOT-B','East Lothian Council, vacancy, biodiversity officer, 2026','https://myjobscotland.gov.uk/councils/east-lothian-council/jobs/biodiversity-officer-485086')
s('UK-NLAN-C','North Lanarkshire Council, vacancy, conservation and biodiversity manager, 2026','https://myjobscotland.gov.uk/councils/north-lanarkshire-council/jobs/conservation-biodiversity-manager-temporary-req05172-451284')
s('UK-SHEF-G','University of Sheffield, graduate case study, adviser at Natural England','https://sheffield.ac.uk/careers/support/graduate-careers/positive-impact-careers/sustainability-careers-case-studies/case-study-george')
s('FR-OFB-LOI','Office français de la biodiversité, vacancy, Natura 2000 in the outer Loire estuary, 2026','https://choisirleservicepublic.gouv.fr/offre-emploi/2026-2500993')
s('FR-OFB-CONC','Office français de la biodiversité, competitions for environment technicians','https://ofb.gouv.fr/concours')
s('NL-CAO-PROV','Cao Provinciale Sector 2026--2028 (published by CNV)','https://www.cnv.nl/documents/6544/Cao_Provinciale_Sector_2026-2028.pdf')
s('ES-CYL-26','Fundación Patrimonio Natural de Castilla y León, call of April 2026, technician for conservation plans','https://patrimonionatural.org/ficheros/oferta_Tecn_Planif_2026-20260408-172120.pdf')
s('BR-ICM-GUR','ICMBio, call for temporary environment agents, inspection, Gurupi reserve, May 2026','https://www.gov.br/icmbio/pt-br/assuntos/protecao/seja-um-agente-temporario-ambiental/2026/gr-1-norte/SEI_ICMBio023474932EditalATAFisc.Ambiental.pdf')
s('ID-KLHK-21','Kementerian Lingkungan Hidup dan Kehutanan, recruitment of 2021, annex of posts (copy of Universitas Gadjah Mada)','https://fkt.ugm.ac.id/wp-content/uploads/sites/20/2022/03/CASN_KLHK_2021_Lampiran.pdf')
s('ID-KSDAE-NU','Kementerian Kehutanan, directorate for nature conservation, policy paper','https://jdih.kehutanan.go.id/new2/uploads/files/monografi/Lampiran_2.KSDAE_Naskah%20Urgensi.pdf')
s('US-REC-LAK','Bureau of Reclamation, vacancy, biologist, Lakewood (Colorado), November 2026','https://www.usajobs.gov/job/893796200')
s('US-REC-DUR','Bureau of Reclamation, vacancy, natural resource specialist, Durango and Grand Junction (Colorado), 2026','https://www.usajobs.gov/job/884909400')
s('IN-LADAKH-FOR','Administration of the Union Territory of Ladakh, forest service recruitment rules, April 2026','https://cdnbbsr.s3waas.gov.in/s395192c98732387165bf8e396c0f2dad2/uploads/2026/04/20260422770348839.pdf')
s('SA-HRDF-RES','Human Resources Development Fund, careers guide, keeper of a natural reserve','https://irshad.hrdf.org.sa/en/careers/search-job/4108')
r('uk-tasks','United Kingdom, tasks: advises community groups, developers, landowners and planners; field surveys and records; management plans and reports; applications for money, budgets; schools and volunteers; sites, contractors','list','text','UK-PROSP-NCO')
r('uk-min','Calculation from minw:uk-nlw: legal minimum of 12.71 an hour x 35 hours x 52 weeks = 23,132.20, more than the lowest pay named by the careers service','23132.20','GBP a year','MW-UK-NMW')
r('uk-pay','United Kingdom, same page: around 22,000 a year at the start; around 34,000 with experience; more than 35,000 in senior and management posts','22000; 34000; 35000','GBP a year','UK-PROSP-NCO')
r('uk-cond','United Kingdom, same page: 37 to 42 hours a week; evenings, weekends and public holidays for surveys and events; outdoors in all weather, sometimes remote; some posts fixed-term because they depend on project money; hybrid work possible','37-42','hours','UK-PROSP-NCO')
r('uk-route','United Kingdom, same page: foundation degree, higher national diploma or degree in environment, life science, land management or planning; apprenticeships at levels 2 and 4; also from assistant ranger or conservation technician; extremely competitive, practical experience expected; placements and volunteering','2; 4','levels','UK-PROSP-NCO')
r('uk-up','United Kingdom, same page: senior officer, project manager, countryside manager, estate manager, adviser, consultant; head of conservation; first five to ten years for field experience and network; may need to change employer or to move','5-10','years','UK-PROSP-NCO')
r('uk-ncs','United Kingdom, countryside officer, also called conservation officer: legal knowledge including court procedures; surveys, long-term plans for land use, staff and volunteers; office, park, woodland; can be physically demanding; apprenticeship of 2 to 3 years','2-3','years','UK-NCS-CO')
r('uk-perth','Scotland, Perth and Kinross, 2026: biodiversity initiatives officer 34,424 to 37,784 a year, 36 hours, until 31 March 2027; communities, food growing, parks; higher national diploma or experience','34424-37784; 36','GBP a year; hours','UK-PERTH-B')
r('uk-high','Scotland, Highland, 2026: ecology officer 41,423 to 44,899 a year, 35 hours, start normally at the first point; advises the planning authority on housing, industry and renewable energy so that habitats and species suffer little and gain something; degree in ecology','41423-44899; 35','GBP a year; hours','UK-HIGH-E')
r('uk-elot','Scotland, East Lothian, 2026: biodiversity officer 41,535 to 46,279 a year, 35 hours; the council\'s legal duty for biodiversity, action plan, work with communities; degree and experience','41535-46279; 35','GBP a year; hours','UK-ELOT-B')
r('uk-nlan','Scotland, North Lanarkshire, 2026: conservation and biodiversity manager 48,958 to 54,418 a year, 35 hours, 23 months; local biodiversity action plan, duties under the nature conservation law, staff','48958-54418; 35; 23','GBP a year; hours; months','UK-NLAN-C')
r('uk-shef','England, adviser at Natural England after an integrated master\'s in biology: protected areas in Yorkshire and northern Lincolnshire; planting trees in the right place; access for people; many kinds of work and much training, the amount of work and weighing opposing views as the hard part','list','text','UK-SHEF-G')
r('fr-loire','France, biodiversity office, 2026: officer for the Natura 2000 sites in the outer Loire estuary, five years of study, contract of 36 months; carries out the plan of aims, working groups with everybody concerned, a yearly steering committee under the maritime prefecture, reports to the region','5; 36','years; months','FR-OFB-LOI')
r('fr-ofbpay','France, same post: 2,399 to 3,134 gross a month, according to experience','2399-3134','EUR a month','FR-OFB-LOI')
r('fr-ofb','France, biodiversity office: more than 3,000 staff, more than two thirds of them in the field','3000','persons','FR-OFB-LOI')
r('fr-te','France: environment inspectors carry out technical work and environmental policing; most belong to the corps of environment technicians; competition in principle every two years; three grades','2; 3','years; grades','FR-OFB-CONC')
r('nl-cao','Netherlands, agreement of the provinces from 1 July 2026, a month, 36 hours, lowest and highest: scale 9 3,560.55 and 5,008.58; scale 10 3,886.37 and 5,474.08; scale 11 4,513.02 and 6,369.30; each January 3 % of the highest amount more','3560.55-5008.58; 3886.37-5474.08; 4513.02-6369.30; 3','EUR a month; %','NL-CAO-PROV')
r('nl-calc','Calculation from natco:nl-cao, scale 9: 3 % of 5,008.58 is 150.26 a year; after 2 and 3 years 3,861.07 and 4,011.33; after 5 years 4,311.85; highest amount after 10','3861.07; 4011.33; 4311.85; 5008.58','EUR a month','NL-CAO-PROV')
r('es-cyl','Spain, nature foundation of Castile and León, April 2026: one technician for the conservation plans of Natura 2000 areas; degree in forestry, geography, biology or environment; experience with such plans; four months of probation; points for merits and an interview','4','months','ES-CYL-26')
r('es-pay','Spain, state biodiversity foundation, 2026: technician 28,642.24 a year and first-class technician 33,373.05, see wildb:es-fb and cnsb:es-fb1','28642.24; 33373.05','EUR a year','ES-FB-JEF26')
s('ES-FB-JEF26','Fundación Biodiversidad, posts of spring 2026, technician','https://fundacion-biodiversidad.es/wp-content/uploads/2026/05/Descripcion-PRO.TEC-6.pdf')
r('br-gur','Brazil, Gurupi reserve in Maranhão, May 2026: temporary agents for environmental inspection; preparing the trips, setting up camps, logistics; test of strength, endurance and breath; no contract for anybody who turns up drunk','list','text','BR-ICM-GUR')
r('in-range','India, Ladakh, rules of April 2026: eight posts of range officer at pay level 6B, 35,600 to 112,800 a month','8; 35600-112800','posts; INR a month','IN-LADAKH-FOR')
r('id-klhk','Indonesia, recruitment of 2021: 112 posts of forest ecosystem controller at degree level, 133 at diploma and 134 at school level; degree in forestry, agriculture, biology, fisheries, marine or environmental science, geography, surveying or veterinary medicine; posts in the nature agencies of the provinces and in the national parks','112; 133; 134','posts','ID-KLHK-21')
r('id-konflik','Indonesia, conflicts between people and wild animals handled by the nature agencies: 749 cases, of them 273 with Sumatran elephants and 127 with saltwater crocodiles','749; 273; 127','cases','ID-KSDAE-NU')
r('us-lak','United States, Bureau of Reclamation, Lakewood (Colorado), November 2026, biologists for fish and wildlife, three posts: GS-7 56,262 to 73,142 a year; GS-9 68,819 to 89,470; GS-11 83,265 to 108,251; full grade GS-11; newcomers normally at the first step; permanent','56262-73142; 68819-89470; 83265-108251','USD a year','US-REC-LAK')
r('us-lak-job','United States, same post: studies, environmental assessments, assessments for endangered species; walks with up to 50 pounds, extreme temperatures, insects and possibly dangerous animals; one year in the grade below or graduate study for each higher grade; travel up to 50 %','50; 50','pounds; %','US-REC-LAK')
r('us-lak-step','Calculation from natco:us-lak: GS-11 has ten steps, 108,251 minus 83,265 divided by nine is 2,776; steps 5 and 6: 94,370 and 97,146','94370; 97146','USD a year','US-REC-LAK')
r('us-dur','United States, Bureau of Reclamation, western Colorado, 2026, two posts GS-11, 74,678 to 97,087 a year: compliance with the laws on endangered species, clean water and migratory birds for dams and canals; field studies, inspections, review of plans; field sites, rugged ground; no telework','2; 74678-97087','posts; USD a year','US-REC-DUR')
r('sa-res','Saudi Arabia, careers guide of the state fund: keeper of a natural reserve guards, protects and looks after the reserve; ecology, species, law, impact studies among the skills','list','text','SA-HRDF-RES')
four(c,'fr',(2399,2399,(2399,3134),3134),'month',12,2026,'SEES','natco:fr-ofbpay','Contract post of the national biodiversity office for protected areas at sea, lowest and highest pay by experience; the pay in between is not published.',('','lowest pay assumed','whole range assumed',''),desc=('','lowest pay of the range (natco:fr-ofbpay), assumed for two or three years','whole range (natco:fr-ofbpay), no amount for five years published',''),src='FR-OFB-LOI',unit='EUR a month')
four(c,'nl',(3560.55,(3861.07,4011.33),4311.85,5008.58),'month',12,2026,'EEEE','natco:nl-calc natco:nl-cao','Agreement of the provinces, scale 9; the individual budget of 22 per cent is left out.','scale 9 of the provinces assumed',desc='agreement of the provinces (natco:nl-calc), scale 9, assumed for an officer of the nature department; an experienced one stands in scale 11 (ecolo:nl-utr)',src='NL-CAO-PROV',unit='EUR a month')
four(c,'es',(28642.24,33373.05,33373.05,33373.05),'year','',2026,'SSEE',('wildb:es-fb natco:es-pay','cnsb:es-fb1 natco:es-pay','cnsb:es-fb1','cnsb:es-fb1'),'State biodiversity foundation: technician, then first-class technician with three years of experience.',('','','first-class technician assumed','first-class technician assumed, no seniority'),desc=('','','first-class technician (cnsb:es-fb1), assumed','first-class technician (cnsb:es-fb1), assumed, no seniority'),src='ES-FB-JEF26',unit='EUR a year')
pt_ts(c,'','Scale of graduates in the public service, on which the nature institute hires; 14 payments.',kinds='EEEE',why='graduate of the nature institute assumed')
four(c,'br',((9011,9736),(9686.60,10851),(10514,11360),(12288.40,13277)),'month',13,2026,'SSSS','scipay:br-ambns occth:br-13','Environment analyst of the federal nature agencies, with the bonus at 80 and at 100 points.')
four(c,'in',(35600,(36700,37800),(40100,41300),(46600,48000)),'month',12,2026,'SEEE','natco:in-range prang:in-ladder','Range officer in Ladakh, pay level 6B; allowances left out.',('','one step of 3 per cent a year','one step of 3 per cent a year','one step of 3 per cent a year'),desc='pay level 6B (natco:in-range), each year 3 per cent more, rounded to the next hundred, step table not read',src='IN-LADAKH-FOR',unit='INR a month')
idn(c,'natco:id-klhk','Basic pay of a civil servant of grade III, the entry grade of the posts for graduates in the nature agencies; allowances left out.','SSSS')
sa(c,'7','for a graduate of a nature agency, no pay published')
four(c,'us',(56262,(68819,83265),83265,(94370,97146)),'year','',2026,'SSEE',('natco:us-lak','natco:us-lak','natco:us-lak','natco:us-lak-step'),'Federal biologists for fish and wildlife near Denver: grades GS-7, GS-9 and GS-11, one a year when the work is good.',('','','first step of the full grade assumed','steps 5 and 6 of the full grade assumed'),desc=('','','grade GS-11 (natco:us-lak), first step, reached by then','grade GS-11, steps 5 and 6 (natco:us-lak-step), no higher grade assumed'),src='US-REC-LAK',unit='USD a year')
four(c,'uk',(22000,(34424,37784),(41423,44899),(48958,54418)),'year','',2026,'GSSS',('natco:uk-pay','natco:uk-perth','natco:uk-high','natco:uk-nlan'),'Careers service at the start, then three council posts in Scotland; the last one leads a team.')
d=dict(slug=S,title='Nature conservation officer',no=56,prefix=p,codes='O*NET-SOC 19-1031.00, 11-9121.02; ISCO-08 2133; SOC 2020 2151; ROME A1204; CBO 2140-10',art='a nature conservation officer',plural='nature conservation officers',
img='nature-conservation-officer-meadow',cap='A visit to a wet meadow. The orchids are counted first; the talk about the mowing date comes afterwards.',
glance=[('The job','Looks after protected areas and species for a public body: counts, plans, advises, permits and says no.','natco:uk-tasks, natco:fr-te'),
('Route in','Degree in biology, ecology, forestry or environment, and as much practical experience as possible.','natco:uk-route, natco:id-klhk'),
('Licence','None as a rule; French inspectors are sworn in. A driving licence is often needed.','prang:fr-job, natco:uk-route, natco:us-lak-job2'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','35 to 42 a week in Britain, some evenings and weekends in the season.','natco:uk-cond, natco:uk-high'),
('Status','Employee of a council, a province or a national agency; many first posts are for a limited time.','natco:uk-cond, natco:fr-loire, natco:uk-perth')],
job=[("Landowners, builders, planners and local groups all want something from the land. All of them may meet the same person: the one who has to know what lives there and what the law says about it.",'natco:uk-tasks, natco:uk-high'),
('Keeping count.',"Without numbers there is no protection. The officer surveys habitats and species, or has them surveyed, and keeps the records in order.",'natco:uk-tasks'),
('Plans for an area.',"Every protected site needs one: what is there, what should be there, who mows and when. In Castile and León a foundation was looking in 2026 for somebody to write such plans for the European network Natura 2000.",'natco:es-cyl, natco:uk-tasks'),
('Advice on building.',"In the Scottish Highlands the ecology officer comments on housing estates, factories and wind farms before they are approved. Harm is to be kept small, and something should be gained for nature.",'natco:uk-high'),
('Bringing people to one table.',"Off the mouth of the Loire lie waters that are protected for their habitats and their birds. The officer there runs working groups with councils, associations and people who earn their living at sea, and once a year a committee under the maritime prefect.",'natco:fr-loire'),
('Control.',"In France environment inspectors also police: water, fishing, hunting, protected species. In Brazil temporary agents prepare the inspection trips and set up the camps in the forest.",'prang:fr-job, natco:fr-te, natco:br-gur'),
('When animals come too close.',"In Indonesia the nature agencies step in when wild animals and people clash. One report counts 749 such cases, 273 of them with Sumatran elephants, which come into plantations when food runs short in the forest, and 127 with crocodiles.",'natco:id-konflik'),
('Money and helpers.',"Applications, budgets, contractors, volunteers, school classes: a good part of the work is organising, and in the end somebody has to report to those who paid.",'natco:uk-tasks')],
people='46/88/68, 34/74/54, 48/86/69, 38/80/60, 26/68/47',reason=(110,12,112,12),why='ecology, law, and explaining both to people who want something else',
day=[('7.00.',"A meadow by the river, the grass still wet. 212 orchids, 40 more than last year. The drain at the lower end is new, and nobody has asked for it.",'natco:uk-tasks'),
('8.30.',"At the farm. Coffee, the weather, then the drain. It was dug for the tractor. They agree on a pipe with a gate that stays shut in spring.",'natco:uk-tasks, natco:uk-shef'),
('10.30.',"The office. Plans for 60 houses at the edge of the wood. The survey of the bats was made in November, when bats sleep. A letter: please do it again in June.",'natco:uk-high'),
('12.30.',"Lunch with the volunteers, who have pulled out balsam since the morning. One has found a newt and wants to know its name.",'natco:uk-tasks'),
('14.00.',"The race through the dunes. The club has brought a map, and so has the officer. With a different route and a date in September it can take place.",'natco:uk-shef'),
('15.30.',"The application for the pond: eleven pages, two signatures missing, closing date on Friday.",'natco:uk-tasks'),
('17.00.',"A telephone call. Somebody is felling trees by the stream. The boots are still in the car.",'natco:uk-ncs, prang:fr-job')],
routes=[("The field is popular, and competition is hard. Two things count: a degree, and practical experience gained before the first interview.",'natco:uk-route'),
('Biology, ecology, forestry.',"The usual degrees, or environment, geography and land management. Indonesia's nature agencies also take vets and surveyors.",'natco:uk-route, natco:id-klhk'),
('Two years of practice.',"In France the \\loc{BTSA} in nature management leads to technical posts and to the competition for environment technicians.",'scist:fr-gpn-nancy, natco:fr-te'),
('Volunteering.',"British employers usually want proof of practice: surveys, identifying species, looking after habitats. Charities, councils and national parks take volunteers, and placements and working holidays count as well.",'natco:uk-route'),
('Apprenticeship.',"England trains countryside workers and, one level higher, countryside rangers. From there people rise to officer.",'natco:uk-route, natco:uk-ncs'),
('From forest guard upwards.',"In Ladakh the ladder begins with the forest guard and leads over the forester to the range officer.",'prang:in-ladder'),
("A master's.","Five years of study are asked for at the Loire. In Britain a second degree is no condition, but it helps those whose first was in another subject.",'natco:fr-loire, natco:uk-route')],
fig1=routes(['Upper\\\\ secondary school','Bachelor in biology,\\\\ ecology, forestry','Apprentice or\\\\ assistant ranger',"Master's in ecology or\\\\ conservation",'Nature conservation\\\\ officer','Senior officer,\\\\ project manager','Head of\\\\ conservation']),
fig1led='natco:uk-route, natco:uk-up',fig1cap='Usual routes. Unpaid practice runs alongside all of them.',
rt=dict(fr=(r"\loc{BTSA} in nature management, or \loc{master} in ecology",'2 or 5 years',r"\loc{Parcoursup}; own selection for the master's",'scist:fr-gpn-nancy, natco:fr-loire'),
nl=(r"applied degree in forest and nature management",'4 years',r"\loc{havo} or \loc{mbo} level 4",'scist:nl-bnb, scideg:nl-ba'),
es=(r"\loc{grado} in biology, forestry or environmental sciences",'4 years',r"\loc{Bachillerato} and entrance exam",'scideg:es-ba, natco:es-cyl'),
pt=(r"\loc{licenciatura} in forestry, biology or environment",'3 years','national access contest','scist:pt-ul-florestal'),
br=("degree in any subject, then the national competition",'4 years or more',r"\loc{Enem} or \loc{vestibular}",'cnsb:br-icm, scideg:br-enem'),
**{'in':("school or degree, then the forest service of a state",'0 or 3 years','recruitment with a long walk as a test','prang:in-guard, prang:in-ladder')},
id=(r"\loc{sarjana} in forestry, biology or another natural science",'4 years','school record, national test or own test','natco:id-klhk, dev:id-s1'),
sa=("bachelor in biology or environmental science",'4 years','school marks and two national tests','dev:sa-bach'),
us=("bachelor in biology or natural resources",'4 years','own selection by each university','natco:us-lak-job2'),
uk=("degree or higher national diploma, or apprenticeship",'2 to 3 years','A levels, or a contract with an employer','natco:uk-route, natco:uk-ncs')),
sel=[('Britain.',"The careers service calls the field extremely competitive.",'natco:uk-route'),
('Indonesia.',"In 2021 the ministry had 112 places for graduates as forest ecosystem controllers, often a single one at a time, from Jambi to Sulawesi.",'natco:id-klhk'),
('Brazil.',"230 posts of environment analyst were open to graduates of any subject in the competition of 2024. Whoever passed could not ask for a transfer for five years.",'cnsb:br-icm'),
('Lorraine.',"431 applicants wanted the 31 places in nature management at the school near Nancy in 2026; 188 could have received an offer.",'scist:fr-gpn-nancy'),
('The Netherlands.',"Nature management at Van Hall Larenstein: 73 per cent of the students go straight on to the second year.",'scist:nl-bnb'),
('Lisbon.',"20 places in forestry and natural resources in 2026, last mark 127.8 out of 200 in the first round.",'scist:pt-ul-florestal'),
('Edinburgh.',"105 applicants from Britain and Ireland for ecology in 2025, 71 offers, 17 students.",'scist:uk-edin-eco'),
('Ladakh.',"Whoever wants to become a forest guard walks 25 kilometres in four hours.",'prang:in-guard')],
st=dict(fr=(r"\loc{Lycée agricole} near Nancy, \loc{BTSA} nature management",'31 places; 431 applicants (2026)','scist:fr-gpn-nancy'),
nl=(r'Van Hall Larenstein, \loc{Bos- en Natuurbeheer}','73 per cent reach the second year','scist:nl-bnb'),
es=(r'Autónoma de Madrid, \loc{Ciencias Ambientales}','last mark 7.686 out of 14 (2025)','scist:es-mad'),
pt=(r'Universidade de Lisboa, \loc{Engenharia Florestal}','20 places; last mark 127.8 out of 200','scist:pt-ul-florestal'),
br=(r'ICMBio, competition for analysts','230 posts, any degree (2024)','cnsb:br-icm'),
**{'in':('Forest service of Ladakh','98 posts of forest guard, walk of 25 km','prang:in-guard')},
id=('Ministry of forestry, posts for graduates','112 places (2021)','natco:id-klhk'),
sa=('Public universities, bachelor','school marks and two national tests','dev:sa-bach, scideg:sa-ksu'),
us=('Cal Poly, agriculture and environment','2,922 of 7,038 selected (2025)','scist:us-calpoly-agr'),
uk=('University of Edinburgh, Ecological Sciences','105 applicants, 71 offers (2025)','scist:uk-edin-eco')),
meas="Pay before tax, counted from the first post after the degree. The figures come from public bodies; nature charities are shown in the chapter on the conservation biologist. The Dutch, Indian and Indonesian figures leave out budgets and allowances. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Britain.',"About \\gbp{22000} at the start, says the careers service. The legal minimum of 2026 is higher, \\gbp{23132} for 35 hours a week. Scottish councils paid between \\gbp{34424} and \\gbp{46279} for officers in 2026.",'natco:uk-pay, natco:uk-min, natco:uk-perth, natco:uk-high, natco:uk-elot'),
('France.',"\\eur{2399} to \\eur{3134} a month for the officer at the Loire, depending on experience, for 36 months.",'natco:fr-ofbpay, natco:fr-loire'),
('The Netherlands.',"The provinces add 3 per cent of the highest amount of the scale every January. In scale 9 the top is reached after ten years.",'natco:nl-cao, natco:nl-calc'),
('United States.',"Federal biologists near Denver begin at \\usd{56262} and reach a grade that starts at \\usd{83265} within a few years.",'natco:us-lak'),
('Brazil.',"\\brl{9011} to \\brl{9736} a month for a new environment analyst, bonus included.",'scipay:br-ambns'),
('India.',"\\inr{35600} a month is the first step for a range officer in Ladakh.",'natco:in-range')],
cond=[('Where.',"Half desk, half field, and the share changes with the season.".replace('Half desk, half field, and the share changes with the season.','Visits to the sites alternate with planning, data and reports at a desk.'),'natco:uk-cond'),
('Weather.',"Fieldwork goes on in all weathers, sometimes far from any bus. In Colorado the notice mentions biting insects, possibly dangerous animals and packs of 50 pounds.",'natco:uk-cond, natco:us-lak-job'),
('Contracts.',"Many posts live on project money and end with it: 36 months at the Loire, until March 2027 in Perth.",'natco:uk-cond, natco:fr-loire, natco:uk-perth'),
('Conflict.',"Opposing views are part of the job. An adviser in the north of England calls weighing them up the real challenge, together with the amount of work.",'natco:uk-shef'),
('In the field, not in Paris.',"The French biodiversity office has more than 3,000 staff. Over two thirds of them work out in the regions, the overseas ones included.",'natco:fr-ofb'),
('Before a court.',"British officers need to know the law and how a court works.",'natco:uk-ncs'),
('What people like.',"The variety, many different people, and learning something new every month.",'natco:uk-shef')],
fig2=moves(['Assistant,\\\\ field worker','Nature conservation\\\\ officer','Senior officer,\\\\ project manager','Head of\\\\ conservation'],['Nature\\\\ charity','Environmental\\\\ consultancy','National\\\\ agency','Research,\\\\ policy']),
fig2led='natco:uk-up',fig2cap='Common moves. Dashed: other employers.',
lead=[('Senior officer, manager.',"Responsibility for staff, volunteers, budgets and several sites. The manager in North Lanarkshire answers for the action plan of the whole council.",'natco:uk-up, natco:uk-nlan'),
('Five to ten years.',"That is how long the first stretch lasts, according to the careers guide: field experience, contacts, first projects of one's own.",'natco:uk-up'),
('Changing sides.',"Council, charity, agency, consultancy: a change of employer is often the way up, sometimes with a change of town.",'natco:uk-up'),
('A speciality.',"Education, restoring habitats, policy, a group of species.",'natco:uk-up'),
('Up the grades.',"The French corps has three grades, with a competition inside the service every year.",'natco:fr-te, natco:fr-tey'),
('To the dams.',"In the United States builders of dams and canals need the same knowledge. Two posts in western Colorado checked water projects against the laws on endangered species, clean water and migratory birds.",'natco:us-dur')],
rel=[r"\textbf{Conservation biologist} (\cref{ch:conservation-biologist}): does the research on which the plans rest.",r"\textbf{Ecologist} (\cref{ch:ecologist}): studies the relations between species, often for a consultancy.",
r"\textbf{Park ranger} (\cref{ch:park-ranger}): is outside every day and meets the visitors.",r"\textbf{Environmental consultant} (\cref{ch:environmental-consultant}): sits on the other side of the table, on behalf of the builder.",
r"\textbf{Forester} (this book): manages the wood, protected or not."],
prompt="""Early summer morning in a wet flowering meadow beside a slow river: a nature conservation officer, a woman in her fifties of northern European appearance in a plain green jacket and rubber boots,
crouches beside wild orchids with a clipboard, while a farmer, a man in his sixties in work clothes and cap, stands next to her and points towards the far end of the meadow. Mist over the river, willows in the background.
Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo or brand.""")
r('us-lak-job2','United States, same post: degree in biology, agriculture, natural resource management, chemistry or a related subject; driving licence','text','text','US-REC-LAK')
r('fr-tey','France, same page: competitions inside the service for senior technician and chief technician every year','1','year','FR-OFB-CONC')
u=finish(c); fin(d,c,u)
