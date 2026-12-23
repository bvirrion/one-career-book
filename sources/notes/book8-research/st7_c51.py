from h import *
from fin import fin
S='gis-analyst'; p='gisa'
c=C(S,p,'GIS analyst',51,intro="Pay counts from the first post after the degree. Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`), soil scientist (`soils:nl-twente`, scale 10 of the councils), ecologist (`ecolo:es-ing`).\nCodes (not printed): O*NET-SOC 15-1299.02; ISCO-08 2165; SOC 2020 2483; ROME M1808; CBO 2148.\nNot read or not used: choisirleservicepublic.gouv.fr (every offer opened gave an empty form), magnet.me, five Dutch GIS vacancies (withdrawn, 404 and 410), gemeentelansingerland.recruitee.com (404), jobdescriptions.bernco.gov, azjobconnection.gov, sandiegocounty.gov, dic.gov.in, madrid.es (403), ncrpb.nic.in (no answer), careers.henrico.gov (404), wake.gov and cloudpointgeo (closed to Claude by robots.txt), esri.com (403), eastcambs.gov.uk (403).")
s=c.src; r=c.row
s('UK-PROSP-GIS','Prospects, job profile, geographical information systems officer','https://www.prospects.ac.uk/job-profiles/geographical-information-systems-officer')
s('UK-NCS-GEO','National Careers Service, geospatial technician','https://nationalcareers.service.gov.uk/job-profiles/geospatial-technician')
s('UK-HERTS-GIS','Hertfordshire County Council, vacancy, corporate GIS technician, March 2026','https://jobsearch.hertfordshire.gov.uk/jobs/job/Corporate-GIS-Technician/287')
s('UK-STAFFS-MAP','Staffordshire County Council, vacancy, senior definitive map and spatial information officer, June 2026','https://careers.staffordshire.gov.uk/jobs/job/Senior-Definitive-Map-and-Spatial-Information-Officer/4347')
s('UK-RENF-GIS','Renfrewshire Council, vacancy, digital development and GIS officer','https://myjobscotland.gov.uk/councils/renfrewshire-council/jobs/digital-development-gis-officer-full-time-permanent-467006')
s('UK-LIV-GIS','Liverpool City Council, vacancy, planning GIS officer, January 2026','https://jobs.liverpool.gov.uk/jobs/job/Planning-Geographical-Information-Systems-GIS-Officer/1380')
s('FR-GRESI','Le Grésivaudan, community of municipalities, offer, geomatics specialist, July 2026','https://www.le-gresivaudan.fr/uploads/OffreEmploi/21/782_038_20260707_Offre_Geomaticien_administrateur_outils_mutualises_PERMANENT.pdf')
s('FR-GEODATA','Géodata Paris, engineering school of geomatics, home page with portraits of graduates','https://www.geodata-paris.fr/')
s('US-MASC','Municipal Association of South Carolina, how towns use GIS','https://www.masc.sc/node/1474')
s('US-CLARK-PAY','Clark County, Washington, salaried pay schedule, 2026','https://clark.wa.gov/human-resources/exempt-pay-plan')
s('US-DENV-GIS','City and County of Denver, job specification, GIS analyst','https://denvergov.org/files/assets/public/v/2/job-center/documents/jobspecifications/gis_analyst_cd1739.pdf')
s('IN-NRSC-26','National Remote Sensing Centre, advertisement NRSC/RMT/1/2026, August 2026','https://www.isro.gov.in/media_isro/pdf/recruitmentNotice/2026/July/NRSC_RMT_1_2026_dated_31072026.pdf')
s('IN-ORSAC','Odisha Space Applications Centre, advertisement 16/2025, high-skilled GIS posts','https://orsac.odisha.gov.in/pdf/High%20Skilled%20Advertisement%20Number%2016-2025.pdf')
s('BR-DOISIR','Dois Irmãos, Rio Grande do Sul, public competition 01/2026, notice','https://arquivos.qconcursos.com/regulamento/arquivo/99173/prefeitura-de-dois-irmaos-rs-2026-edital-n-1-edital.pdf')
s('PT-BARCELOS','Barcelos, municipality, notice OE202602/0370, graduate for geographic information, February 2026','https://recrutamento.barcelos.pt/cmbarcelos-wirerecruit/uploads/writer_file/document/577/aviso_bep_oe202602_0370.pdf')
s('UK-EDIN-25','The University of Edinburgh, undergraduate admissions statistics, Rest of UK and Republic of Ireland, published November 2025','https://study.ed.ac.uk/sites/default/files/2025-11/Rest%20of%20UK%20and%20Republic%20of%20Ireland%20admissions%20statistics.pdf')
s('ID-UGM-DT2526','Universitas Gadjah Mada, admissions, ``Daya Tampung Program Studi\'\' (sarjana)','https://admissions.ugm.ac.id/v26/pendaftaran-mahasiswa-baru-wni/sarjana-sarjana-terapan/daya-tampung/')
s('PT-EXAMES','Exames Nacionais, Engenharia Geoespacial, Universidade de Lisboa, places and marks','https://www.examesnacionais.com.pt/cursos-superiores/engenharia_geoespacial-universidade_de_lisboa_-_faculdade_de_ciencias/')
s('ES-UPM-CORTE26','Universidad Politécnica de Madrid, cut-off marks 2026--2027','https://admision.upm.es/gsfs/SFS34945')
s('BR-UNESP-MAN2026','Universidade Estadual Paulista (Unesp), ``Vestibular Unesp 2026: Manual do Candidato\'\'','https://vestibular.unesp.br/Home/manualdocandidato/vestibular-unesp-2026----manual-do-candidato.pdf')
r('uk-tasks','United Kingdom, tasks: finds out what the client needs; captures, stores, analyses and presents geographical data; records bridges, street lights and flood defences outdoors with positioning tools; turns paper maps into data; writes tools to move data between systems; web maps; examples: how many people a flood would reach, how many school places will be needed, where customers live','list','text','UK-PROSP-GIS')
r('uk-idea','United Kingdom, same page: all data that contain a place are laid over one another in one map with the same scale and coordinates; roads, rivers, power lines, buildings, soils, plants, population, income','list','text','UK-PROSP-GIS')
r('uk-pay','United Kingdom, same page, pay guide: 25,000 to 30,000 a year for graduates, 32,000 to 45,000 for analysts, 40,000 to more than 60,000 for senior posts','25000-30000; 32000-45000; 40000-60000','GBP a year','UK-PROSP-GIS')
r('uk-cond','United Kingdom, same page: usually nine to five, longer before deadlines; field work can have long and irregular hours; many posts partly or wholly from home; junior posts mostly detailed work at the desk','9-17','hours','UK-PROSP-GIS')
r('uk-need','United Kingdom, same page: degree in geography, computer science, environmental science, mathematics, surveying or planning; a postgraduate course helps for senior posts; competition can be intense; scripting in Python, SQL or JavaScript increasingly valuable','rule','text','UK-PROSP-GIS')
r('uk-emp','United Kingdom, same page: government, councils, utilities, building and engineering firms, research; titles from GIS technician to spatial data scientist; contracts abroad possible with experience','list','text','UK-PROSP-GIS')
r('uk-app','United Kingdom, careers service: apprenticeship as geospatial survey technician (level 3) or as mapping and science specialist with a degree (level 6); laser scanners and drones','3; 6','levels','UK-NCS-GEO')
r('uk-herts','United Kingdom, Hertfordshire, corporate GIS technician, March 2026: 34,434 rising to 37,280 a year; plans of sites, leases and floors, land and property data; contracts of 6 and 12 months; from home after the first weeks','34434-37280; 6; 12','GBP a year; months','UK-HERTS-GIS')
r('uk-staffs','United Kingdom, Staffordshire, senior officer for the definitive map of footpaths and for spatial data, June 2026: 39,152 to 44,075 a year; site visits, village green applications','39152-44075','GBP a year','UK-STAFFS-MAP')
r('uk-renf','United Kingdom, Renfrewshire, digital development and GIS officer: 46,957 to 49,366 a year for 35 hours, permanent; substantial experience in capturing and changing data','46957-49366; 35','GBP a year; hours','UK-RENF-GIS')
r('uk-liv','United Kingdom, Liverpool, GIS officer in the planning service, January 2026: keeps the data for planning, building control and land charges correct, updates base maps and address registers, trains colleagues','list','text','UK-LIV-GIS')
r('fr-gres','France, community of municipalities near Grenoble, July 2026: geomatics specialist, civil servant grade B or contract, 1,867.02 a month at the first step plus a monthly bonus of 500 (together 2,367.02) and an end-of-year bonus of a twelfth; 36 hours; degree after three to five years in geography, planning, computing or surveying, one to three years of experience; opens the system to the member towns, trains them, keeps building-permit maps running','1867.02; 500; 2367.02; 36','EUR a month; hours','FR-GRESI')
r('fr-geod','France, Géodata Paris, the state\'s engineering school of geomatics: graduates tell that students who pass the competition as civil servants are paid during the three years of study and then owe the state eight years','3; 8','years','FR-GEODATA')
r('us-clinton','United States, a town in South Carolina: the only sewer map was an old drawing, so the analyst walked the streets, took the position of every manhole and drew the lines between them; now crews enter each inspection on a tablet','case','text','US-MASC')
r('us-bluff','United States, another town in South Carolina: everything the town collects except the accounts has a place; databases, web maps, drones, maps; watershed protection; address data shared with the county; the regional GIS people meet every three months','3','months','US-MASC')
r('us-rock','United States, Rock Hill, South Carolina: three layers on the first maps of 1989, more than 200 today, from power lines to refuse rounds; early work took hours or days for what now takes minutes','3; 200; 1989','layers; year','US-MASC')
r('us-clark','United States, Clark County, Washington, GIS analyst, pay grade 203, fifteen steps, 2026: 7,722 a month at step 1; 8,163 step 3; 8,383 step 4; 8,825 step 6; 9,927 step 11; 10,811 step 15','7722; 8163; 8383; 8825; 9927; 10811','USD a month','US-CLARK-PAY')
r('us-denver','United States, Denver, three classes: technician, analyst, senior analyst; the analyst works with up to three sets of data on routine questions, helps users with their software and does small programming jobs; the senior one designs databases, sets standards and trains others','3','classes','US-DENV-GIS')
r('in-nrsc','India, national remote sensing centre, August 2026: project scientist B, 56,000 a month plus house rent, 5 % more every two years after a review; among the posts one for a master\'s in remote sensing and GIS or geoinformatics, five for computer graduates; project associate II 35,000 with two years of experience','56000; 5; 35000','INR a month; %','IN-NRSC-26')
r('in-calc','India, same scale: 56,000 x 1.05 = 58,800; x 1.05 squared = 61,740; x 1.05 to the power of five = 71,471','58800; 61740; 71471','INR a month','IN-NRSC-26')
r('in-orsac','India, space applications centre of Odisha: project manager and developers for GIS on the web, at least five years of experience, at most 100,000 a month, one year at a time, three at most','5; 100000; 3','years; INR a month; years','IN-ORSAC')
r('br-dois','Brazil, small town of Dois Irmãos, competition 2026: GIS analyst with a technical or short degree in geoprocessing, 4,554.18 a month for 34 hours; GIS developer with a full degree, 7,143.71; both only for the reserve list','4554.18; 7143.71; 34','BRL a month; hours','BR-DOISIR')
r('pt-barc','Portugal, Barcelos, February 2026: graduate for the geographic information system, 1,499.15 a month; updates the town\'s maps on the web, databases, open-source systems; degree in geography, geographic or geospatial engineering, environment or civil engineering','1499.15','EUR a month','PT-BARCELOS')
r('uk-edin','United Kingdom, Edinburgh, 2025 cycle, applicants from the rest of the UK and Ireland: BSc Geography 231 applications, 100 offers, 43 %; MA Geography 335, 204, 61 %','231; 100; 43; 335; 204; 61','applications; offers; %','UK-EDIN-25')
r('id-ugm','Indonesia, Universitas Gadjah Mada: 70 places in the applied bachelor in geographic information systems, 100 in cartography and remote sensing, 115 in geodetic engineering','70; 100; 115','places','ID-UGM-DT2526')
r('pt-geo','Portugal, Universidade de Lisboa, Engenharia Geoespacial: 20 places for 2026--2027; mark of the last student placed 114.8 out of 200','20; 114.8','places; marks','PT-EXAMES')
r('es-upm','Spain, Universidad Politécnica de Madrid, cut-off marks 2026--2027 (out of 14): Ingeniería Geomática 7.280; with information technology 7.624','7.280; 7.624','marks','ES-UPM-CORTE26')
r('br-unesp','Brazil, Unesp 2026: Geografia between 23 and 31 places a course, on three campuses; Engenharia Cartográfica e de Agrimensura 26','23-31; 26','places','BR-UNESP-MAN2026')
four(c,'fr',(2367.02,2367.02,2367.02,2648.46),'month',12,2026,'SSEE',('gisa:fr-gres','gisa:fr-gres','gisa:fr-gres','scipay:fr-ie'),'Community of municipalities near Grenoble, first step of a technician with the monthly bonus.',('','','first step with bonus assumed unchanged','step of a public study engineer after ten years assumed'),desc=('','','lowest pay of the offer (gisa:fr-gres), no rise assumed','study engineer of a public body after ten years (scipay:fr-ie)'),src='FR-GRESI; FR-JUR-106',unit='EUR a month')
four(c,'nl',(3824,(4184,4364),4724,5624),'month',12,2026,'EEEE','soils:nl-twente','No open vacancy with pay was read: scale 10 of the councils and their services.','scale 10 of the councils assumed',desc='scale 10 of the councils, as printed for the environment service of Twente (soils:nl-twente), equal yearly steps, assumed',src='NL-MAG-TWENTE',unit='EUR a month')
four(c,'es',(22224.26,22224.26,22224.26,28664.12),'year','',2024,'AAAE','ecolo:es-ing','Agreement of engineering and technical-study companies, minimum of a graduate; no seniority supplement.',('','','','level 1 of the agreement assumed'),desc=('','','','agreement of engineering and technical-study companies (ecolo:es-ing), level 1, assumed after ten years'),src='ES-ING-24',unit='EUR a year')
pt_ts(c,'gisa:pt-barc','Municipality of Barcelos, graduate for geographic information, 14 payments.')
four(c,'br',(4554.18,4554.18,7143.71,7143.71),'month',13,2026,'SSSE','gisa:br-dois occth:br-13','Town of Dois Irmãos, 34 hours a week: GIS analyst, then GIS developer with a degree; 13 payments.',('','','','starting pay of the developer kept, assumed'),desc=('','','','starting pay of the developer (gisa:br-dois), no rise assumed'),src='BR-DOISIR',unit='BRL a month')
four(c,'in',(56000,(56000,58800),61740,71471),'month',12,2026,'SSSE','gisa:in-nrsc gisa:in-calc','National remote sensing centre, project scientist B, 5 % more every two years, without house rent.',('','','','five rises of 5 % assumed, on a project contract'),desc=('','','','pay of project scientist B after five rises of 5 % (gisa:in-calc), a contract of that length assumed'),src='IN-NRSC-26',unit='INR a month')
idn(c,'','Civil service, basic pay of a graduate in grade III; allowances come on top.','EEEE','assumed for a graduate in geographic information, no pay for the post found')
sa(c,'7','for a specialist in geographic information with a degree')
four(c,'us',(7722,(8163,8383),8825,9927),'month',12,2026,'SSSS','gisa:us-clark','Clark County, Washington, GIS analyst: steps 1, 3 and 4, 6 and 11 of fifteen.')
four(c,'uk',(34434,37280,(39152,44075),(46957,49366)),'year','',2026,'SSSS',('gisa:uk-herts','gisa:uk-herts','gisa:uk-staffs','gisa:uk-renf'),'Councils: Hertfordshire at first, then a senior officer in Staffordshire and one in Renfrewshire.')
d=dict(slug=S,title='GIS analyst',no=51,prefix=p,codes='O*NET-SOC 15-1299.02; ISCO-08 2165; SOC 2020 2483; ROME M1808; CBO 2148',art='a GIS analyst',plural='GIS analysts',
img='gis-analyst-manhole-street',cap='Before a map can be trusted, somebody has to go and look. The position of a manhole is taken in the street.',
glance=[('The job','Gathers everything that has a place, from pipes to school children, in one digital map and answers questions with it.','gisa:uk-idea, gisa:uk-tasks'),
('Route in',"Degree in geography, geomatics, computing or surveying; in some countries an apprenticeship or a short technical degree.",'gisa:uk-need, gisa:uk-app, gisa:br-dois'),
('Licence','None in the posts read.','gisa:uk-need, gisa:pt-barc'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Office hours, 34 to 36 a week in the public posts read, often partly at home.','gisa:br-dois, gisa:fr-gres, gisa:uk-renf, gisa:uk-cond'),
('Status','Employee of a council, a utility, an engineering firm or a public institute; also project contracts.','gisa:uk-emp, gisa:in-nrsc, gisa:uk-herts')],
job=[("A water main bursts at night. Which streets are dry, which valve must be closed, and is there a hospital among the buildings? Each answer lies in another list. GIS stands for geographic information system: it puts the lists on top of one another, because they all share one thing, the place.",'gisa:uk-idea, gisa:us-rock'),
('Layers.',"Roads, pipes, plots of land, trees, incomes, flood levels: each is a layer that can be switched on and off. A town in South Carolina began in 1989 with three of them. Now it has more than 200, refuse rounds included.",'gisa:us-rock, gisa:uk-idea'),
('Questions.',"How many people would a flood reach? Where will school places be short in ten years? From which streets do the customers of a shop come? The analyst combines the layers and calculates.",'gisa:uk-tasks'),
('Clean data.',"An address is missing, a lamp post stands in the river, two boundaries overlap. Finding and mending such errors fills a good part of the week. In Liverpool one officer looks after nothing but the data of the planning department.",'gisa:uk-liv, gisa:us-bluff, gisa:uk-herts'),
('In the street.',"Data have to come from somewhere. In one small town the only plan of the sewers was an old drawing, so the analyst went out and took the position of the manholes, then drew the lines from one to the next.",'gisa:us-clinton'),
('Maps for others.',"Site plans for a lease, a web page on which residents see new building projects, a chart for the council meeting.",'gisa:uk-herts, gisa:us-bluff'),
('Programs.',"What has to be done every week is done by a script. Python, SQL and JavaScript are the languages named most often.",'gisa:uk-need, gisa:uk-tasks'),
('Teaching.',"Near Grenoble one post exists to bring the system to the villages: agree on common models, train the staff, help when it hangs.",'gisa:fr-gres'),
('Names.',"The same work appears as geomatics specialist, spatial data officer, GIS technician or spatial data scientist.",'gisa:uk-emp, gisa:uk-staffs')],
people='48/86/68, 48/84/66, 22/64/42, 38/78/59, 26/66/46',reason=(113,12,105,12),why='databases, statistics and scripting; spatial thinking; patience with other people\'s data',
day=[('8.30.',"Town hall, third floor. Two requests have arrived overnight: a map for tonight's council meeting, and a resident whose house does not exist according to the ambulance service.",'gisa:us-bluff, gisa:us-rock'),
('8.45.',"The house first. The plot was divided last year, the new number never entered. Corrected, and sent to the county, which uses the same addresses.",'gisa:us-bluff'),
('10.00.',"Outside with the sewer crew. Cover off, a look inside, a photograph, a few words on the tablet. By the time the van is at the next corner the record is in the database.",'gisa:us-clinton'),
('12.30.',"Sandwich, then the map for the council. Too many colours. Half of them go.",'gisa:us-rock, gisa:uk-tasks'),
('14.00.',"The larger project: which streets lie in the area that drains into the river, and what may be built there? Four layers, two of them with different coordinates. Nothing fits until that is found.",'gisa:us-bluff, gisa:uk-idea'),
('16.00.',"A script that has run every Monday for a year stops with an error. Somebody has renamed a column.",'gisa:uk-tasks'),
('17.00.',"The map lies on the councillors' table. Everything calculated today is finished; the 200 layers never are.",'gisa:us-rock')],
routes=[("Two kinds of people meet here: geographers who learned to program, and programmers who took to maps.",'gisa:uk-need, gisa:in-nrsc'),
('Geography and planning.',"The common way in. The British careers guide names geography, environmental science, planning and surveying.",'gisa:uk-need'),
('Geomatics.',"Madrid, Lisbon, Presidente Prudente and Yogyakarta teach the subject as engineering, from measuring to software. The French state has its own school near Paris. Those who enter it as civil servants are paid during the three years of study and afterwards owe the state eight.",'gisa:es-upm, gisa:pt-geo, gisa:br-unesp, gisa:id-ugm, gisa:fr-geod'),
('Computing.',"The Indian remote sensing centre was looking for five computer graduates and one from geoinformatics for posts at the same level.",'gisa:in-nrsc'),
('Without a university degree.',"Britain has apprenticeships at two levels, one of which leads to a degree. In Brazil a town asked its analyst for a technical course in geoprocessing.",'gisa:uk-app, gisa:br-dois'),
('A year on top.',"A master's in GIS opens the subject to graduates of other fields. For senior posts it helps, for the first one it is not necessary.",'gisa:uk-need'),
('Something to show.',"Competition can be intense. Projects with real data, a placement in a council or voluntary mapping for a charity help in Britain.",'gisa:uk-need')],
fig1=routes(['Upper\\\\ secondary school','Bachelor in geomatics\\\\ or geography','Bachelor in computing\\\\ or environment',"Master's in GIS\\\\ (often one year)",'GIS analyst','Senior analyst,\\\\ developer','Head of geographic\\\\ information']),
fig1led='gisa:uk-need, gisa:us-denver, gisa:in-nrsc',fig1cap="Usual routes. The master's degree is optional.",
rt=dict(fr=(r"\loc{licence} in geography and \loc{master} in geomatics, or \loc{diplôme d'ingénieur}",'3 to 5 years',r"\loc{Parcoursup}; competition for the engineering school",'gisa:fr-gres, gisa:fr-geod, scideg:fr-lic'),
nl=("bachelor in human or physical geography, or an applied degree",'3 or 4 years',r"\loc{vwo}, or \loc{havo} for the applied degree",'scideg:nl-ba'),
es=(r"\loc{grado en Ingeniería Geomática} or \loc{Geografía}",'4 years',r"\loc{Bachillerato} and entrance exam",'gisa:es-upm, scideg:es-ba'),
pt=(r"\loc{licenciatura} in geospatial engineering or geography",'3 years','national access contest','gisa:pt-barc, gisa:pt-geo'),
br=(r"\loc{Geografia}, \loc{Engenharia Cartográfica}, or a technical course in geoprocessing",'2 to 5 years',r"\loc{Enem} or \loc{vestibular}",'gisa:br-dois, gisa:br-unesp, scideg:br-enem'),
**{'in':("BSc with physics or mathematics, then MSc in geoinformatics; or BTech",'3--4 + 2 years, or 4','class 12; own entrance tests','gisa:in-nrsc, scideg:in-12')},
id=(r"\loc{sarjana terapan} in geographic information systems",'4 years','school record, national test or own test','gisa:id-ugm, dev:id-s1'),
sa=("bachelor in geography or geomatics",'4 years','school marks and two national tests','dev:sa-bach'),
us=("bachelor in geography, GIS or computing",'4 years','own selection by each university','gisa:us-denver, scipay:us-151299x02'),
uk=("BSc in geography or a related subject, or a degree apprenticeship",'3 years','A levels, or a contract with an employer','gisa:uk-need, gisa:uk-app')),
sel=[('Edinburgh.',"100 offers for 231 applicants from the rest of the United Kingdom and Ireland to the BSc in geography in 2025, 43~\\%. For the arts version of the same subject it was 61~\\%.",'gisa:uk-edin'),
('Madrid.',"7.280 out of 14 was the last mark in geomatic engineering in 2026. Geography at the Complutense could be entered with a pass.",'gisa:es-upm, scist:es-mad'),
('Lisbon.',"20 places in geospatial engineering for 2026, and a last mark of 114.8 out of 200.",'gisa:pt-geo'),
('Yogyakarta.',"The university has a four-year applied degree in nothing but geographic information systems, with 70 places, next to 100 in cartography and 115 in geodesy.",'gisa:id-ugm'),
('São Paulo state.',"Unesp offered 23 to 31 places a course in geography, on three campuses, and 26 in cartographic engineering.",'gisa:br-unesp'),
('The posts.',"The analyst's post in the Brazilian town was advertised for a reserve list only: whoever passes waits until a place becomes free. In Hertfordshire the contracts ran for six and twelve months.",'gisa:br-dois, gisa:uk-herts')],
st=dict(fr=('Géodata Paris, engineer in geomatics','competition; paid places for civil servants','gisa:fr-geod'),
nl=('Universities and applied universities, geography','diploma of the right school type','scideg:nl-ba'),
es=(r'Universidad Politécnica de Madrid, \loc{Ingeniería Geomática}','last mark 7.280 out of 14 (2026)','gisa:es-upm'),
pt=(r'Universidade de Lisboa, \loc{Engenharia Geoespacial}','20 places; last mark 114.8 out of 200','gisa:pt-geo'),
br=(r'Unesp, \loc{Geografia}','23 to 31 places a course (2026)','gisa:br-unesp'),
**{'in':('National Remote Sensing Centre, posts of project scientist','one for geoinformatics, five for computing (2026)','gisa:in-nrsc')},
id=(r'Universitas Gadjah Mada, \loc{Sistem Informasi Geografis}','70 places','gisa:id-ugm'),
sa=('Public universities, bachelor','school marks and two national tests','dev:sa-bach, scideg:sa-ksu'),
us=('City and County of Denver, analyst','middle of three classes','gisa:us-denver'),
uk=('University of Edinburgh, BSc Geography','offers to 43~\\% of applicants (2025)','gisa:uk-edin')),
meas="Pay before tax, counted from the first post after the degree. Most figures are those of councils and public institutes, which publish them; utilities, software firms and oil companies may pay otherwise. The Brazilian pay is for 34 hours a week. The Indian figure leaves out house rent, the Dutch one a personal budget. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('United States.',"Clark County in the state of Washington pays a GIS analyst \\usd{7722} a month at the first of fifteen steps and \\usd{10811} at the last. Over the whole country the median of the occupation is \\usd{116580} a year, developers included.",'gisa:us-clark, scipay:us-151299x02'),
('Britain.',"\\gbp{34434} to \\gbp{37280} for a technician in Hertfordshire, \\gbp{46957} to \\gbp{49366} for an experienced officer in Renfrewshire. The careers guide expects \\gbp{25000} to \\gbp{30000} for graduates.",'gisa:uk-herts, gisa:uk-renf, gisa:uk-pay'),
('France.',"\\eur{1867.02} a month at the first step of the technical grade, plus \\eur{500} for the function, plus a twelfth of the year's pay in winter.".replace(' in winter',''),'gisa:fr-gres'),
('India.',"\\inr{56000} a month plus house rent at the remote sensing centre, 5~\\% more every two years. A state centre pays a project manager for web maps up to \\inr{100000}.",'gisa:in-nrsc, gisa:in-orsac'),
('Brazil.',"The same small town offered \\brl{4554.18} to the analyst and \\brl{7143.71} to the developer. The difference is a full degree and the ability to program.",'gisa:br-dois')],
cond=[('Where.',"Mostly at a desk with two screens. Some posts mean many days outdoors, to record or to check.".replace(' with two screens',''),'gisa:uk-cond, gisa:us-clinton'),
('Hours.',"Usually nine to five in Britain, longer before a deadline. 34 hours a week in the Brazilian post, 35 in the Scottish one, 36 in the French one.",'gisa:uk-cond, gisa:br-dois, gisa:uk-renf, gisa:fr-gres'),
('From home.',"Common, for analysis and programming above all. Hertfordshire wanted its technicians on site only for the first weeks.",'gisa:uk-cond, gisa:uk-herts'),
('Alone or in a team.',"In a small town one person is the whole department: database, web page, drone and map. In a city there are three grades and a help desk.",'gisa:us-bluff, gisa:us-denver'),
('What is hard.',"The junior years are detailed work: digitising, checking, correcting. And contracts for a project end with the project.",'gisa:uk-cond, gisa:in-orsac, gisa:uk-herts'),
('What people like.',"Every department needs a map one day, so the analyst knows them all. No two days are alike, says the man from Bluffton.".replace(', says the man from Bluffton',' in one of the American towns, by its own account'),'gisa:us-bluff')],
fig2=moves(['GIS technician','GIS analyst','Senior analyst,\\\\ project manager','Head of geographic\\\\ information'],['Software\\\\ development','Town planning,\\\\ transport','Remote sensing,\\\\ surveying','Data science']),
fig2led='gisa:us-denver, gisa:in-orsac, gisa:uk-emp',fig2cap='Common moves. Dashed: neighbouring fields.',
lead=[('Three grades.',"Denver separates technician, analyst and senior analyst. The senior one designs the databases, sets the standards and trains the others.",'gisa:us-denver'),
('Managing.',"Projects, budgets and a team of mixed trades. In small towns the manager goes on making maps.",'gisa:uk-cond, gisa:uk-pay, gisa:us-bluff'),
('Programming.',"Web maps and phone apps for field crews are software. Those who can write it are paid more, in Brazil as in India.",'gisa:br-dois, gisa:in-orsac'),
('Other subjects.',"Water supply, health, transport, building, nature conservation: the method stays the same and the subject changes.",'gisa:uk-idea, gisa:uk-emp'),
('Abroad.',"British consultancies have contracts overseas for people with enough experience.",'gisa:uk-emp'),
],
rel=[r"\textbf{Cartographer} (this book): designs the map that everybody can read.",r"\textbf{Remote sensing scientist} (this book): makes data out of satellite images.",
r"\textbf{Land surveyor} (Book 1): measures the points with an instrument.",r"\textbf{Data analyst} (Book 7): the same questions without the place.",
r"\textbf{Hydrogeologist} (\cref{ch:hydrogeologist}): one of many scientists who live by such maps.",r"\textbf{Ecologist} (\cref{ch:ecologist}): records species point by point."],
prompt="""A quiet street of a small town on a bright morning: a GIS analyst, a woman in her late twenties of African appearance with short natural hair, in a plain orange safety vest over
a denim shirt, holds a thin pole with a white satellite positioning antenna over an iron manhole cover and looks at a tablet in her other hand, its screen turned away. Behind
her an older worker of Latin American appearance in a hard hat lifts the next cover beside a white van. Trees, low brick houses. Landscape format, realistic photograph style,
ordinary natural faces, not any real person. No readable text, no numbers, no logo or brand.""")
u=finish(c); fin(d,c,u)
