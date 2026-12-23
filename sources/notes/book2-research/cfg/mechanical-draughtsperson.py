import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="mechanical-draughtsperson"; prefix="mdraw"; title="Mechanical draughtsperson"
intro="""Pay: the Spanish engineering agreement (which names the draughtsperson); metal agreements of France, the Netherlands and Portugal (which names the post); INB (designer-draughtsperson);
the Indian space agency (Draughtsman B, pay level 3); the national wages of occupation 17-3013 (United States); ASHE 3120.
Shared rows used: `indpay`, `elec`, `minw`, `indrt`, `chipfab` (Batam minimum wage)."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('474A','draughtspersons in mechanical construction and metalwork','Dessinateur en construction mécanique; Dessinateur projeteur')  # 2026-12-23: survey band (notes, Stint 11)
_n="indpay:nl-mt-e indpay:nl-mt-f mdraw:nl-place"
nl=[(3002,3146,"month",12,2026,"A",_n,"Metal and engineering agreement, March 2026, a step a year to the seventh, groups assumed; 8\\,\\% holiday allowance on top.","groups E to F"),
(3111,3348,"month",12,2026,"A",_n,"","groups E to F"),(3263,3480,"month",12,2026,"A",_n,"","groups E to F"),(3411,3651,"month",12,2026,"A",_n,"","groups E to F, top steps")]
es=es_ing([(6,6),(5,5),(5,4),(4,4)],"mdraw:es-place")
pt=pt_aim([(8,8),(7,7),(6,6),(6,6)],"mdraw:pt-post")
br=br_inb("mdraw",R,"a designer-draughtsperson")
br=[t[:6]+(t[6]+" mdraw:br-inb",)+t[7:] for t in br]
globals()["in"]=in_matrix(3,"mdraw:in-isro","Draughtsman B of the Indian space agency: pay matrix, level 3, with the 63\\,\\% dearness allowance; other allowances are not counted.")
id=id_btm()
sa=sa_w("d","the highest class of the scale, assumed")
us=("17-3013","mechanical drafters",48360,58080,71550,86120,106580)  # 2026-12-23: national percentiles (notes, Stint 12)
us_date="2026-12-23"
uk=[(24784.5,24784.5,"year","",2026,"E","mdraw:uk-est-0 mdraw:uk-ashe indpay:uk-floor","No British agreement naming the draughtsperson was found; percentiles of the national survey are read as years.","the legal minimum for a full-time year, just above the tenth percentile of the group"),
(29382.5,29382.5,"year","",2025,"E","mdraw:uk-est-2-3 mdraw:uk-ashe","","the first quartile of the group"),
(35080.5,35080.5,"year","",2025,"E","mdraw:uk-est-5 mdraw:uk-ashe","","the median of the group"),
(42680.8,42680.8,"year","",2025,"E","mdraw:uk-est-10 mdraw:uk-ashe","","the third quartile of the group")]
S=SS("IP-FR-MET","IP-NL-MT","IP-BR-INB","UK-ASHE-T14","IP-ES-ING24")+[
("FR-CIDJ-DESS","CIDJ, Dessinateur industriel / Dessinatrice industrielle","https://www.cidj.com/s-orienter/metiers/dessinateur-industriel-dessinatrice-industrielle"),
("FR-CIDJ-PROJ","CIDJ, Dessinateur projeteur / Dessinatrice projeteuse","https://www.cidj.com/s-orienter/metiers/dessinateur-projeteur-dessinatrice-projeteuse"),
("NL-KMBO-TC","KiesMBO, Tekenaar constructeur","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/tekenaar-constructeur"),
("NL-KMBO-TW","KiesMBO, Tekenaar werktuigbouw","https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/metaal-en-metalektro/tekenaar-werktuigbouw"),
("ES-RD1630","Real Decreto 1630/2009, Técnico Superior en Diseño en Fabricación Mecánica","https://www.boe.es/buscar/doc.php?id=BOE-A-2009-19147"),
("PT-AIM10-D","Portugal, metalworking agreement, BTE 10/2010, posts (as read for `indpay`)","sources/ledger/study-industrial-pay.md"),
("IN-DGT-DM","Directorate General of Training, curriculum Draughtsman Mechanical, Craftsmen Training Scheme","https://dgt.gov.in/sites/default/files/2023-12/D_man%20Mechanical_CTS2.0_NSQF-4.pdf"),
("IN-LPSC26","Liquid Propulsion Systems Centre (ISRO), advertisement LPSC/02/2026, August 2026","https://www.isro.gov.in/media_isro/pdf/recruitmentNotice/2026/August/LPSC_02_2026_Detailed_Advt17082026.pdf"),
("IN-CSL-W7","Cochin Shipyard, vacancy notification for permanent workmen, 24 December 2025","https://cochinshipyard.in/uploads/career/2a20e6ee216c34a71e146b11d9879367.pdf"),
("ID-POLMAN26","Politeknik Manufaktur Bandung, admission of new students, independent path, 2026","https://pmb.polman-bandung.ac.id/wp-content/uploads/2026/04/PUM_MANDIRI_2026.pdf"),
("US-OPM-0800T","Office of Personnel Management, job family standard for technical work in engineering and architecture, 0800, May 2007","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/standards/0800/gs0800t.pdf"),
("US-JOBS-IHS","USAJOBS 878179300, Engineering Technician (Drafting), Indian Health Service, July 2026","https://www.usajobs.gov/job/878179300"),
("US-ONET-MD","O*NET OnLine, Mechanical Drafters 17-3013.00","https://www.onetonline.org/link/details/17-3013.00"),
("UK-NCS-CAD","National Careers Service, CAD technician","https://nationalcareers.service.gov.uk/job-profiles/cad-technician"),
("UK-SE-0164P","ST0164 Engineering design technician, level 3, occupation summary","https://skillsengland.education.gov.uk/media/lqilg13n/st0164-engineering-design-technician-l3-standard.pdf"),
]
R+=[
"fr-place | France, national metalworking agreement: a draughtsperson placed in class 5 at entry, 6 after two years, 7 after ten, assumed by this book | 5--7 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a draughtsperson placed in groups E to F, by the level of the diploma, assumed by this book | E / F | groups | IP-NL-MT",
"es-place | Spain, engineering agreement: the beginner in level 6 (technician second class), the draughtsperson (delineante) in level 5 from two years, 5 to 4 after five, the designer-draughtsperson (delineante proyectista) in level 4 after ten; the years are assumed by this book | 6 / 5 / 4 | levels | IP-ES-ING24",
"pt-post | Portugal, metalworking agreement: the draughtsperson (desenhador), grades 6, 7 and 8, draws parts and assemblies on their own from sketches and specifications and follows the making; the designer-draughtsperson (desenhador-projectista), grade 3, analyses projects, designs, calculates what is not reserved to engineers and follows manufacture, tests and assembly; the years by grade are assumed by this book | 8--6 / 3 | grades | PT-AIM10-D",
"br-inb | Brazil, INB, designer-draughtsperson (desenhista projetista): 40 hours; upper-secondary school, a course of at least 400 hours and a course of AutoCAD; develops projects, specifies equipment and materials, makes sketches and final drawings, changes and updates existing ones, sets the steps of manufacture | 3452 / 400 | BRL a month / hours | IP-BR-INB",
"fr-job | France, industrial draughtsperson: at the start of the industrial chain; makes a digital model and the documents for design, manufacture and assembly of a mechanical system; tests the product by modelling before it is made, with its size and materials; follows codes and standards; method, precision, observation | 1 | description | FR-CIDJ-DESS",
"fr-cad | France, same page: seldom at a drawing board now; the computer shows the part in two or three dimensions; can send orders straight to machine tools; much time gained and better quality | 1 | description | FR-CIDJ-DESS",
"fr-kinds | France, same page: the dessinateur-projeteur, the most qualified, often leads a group; the study draughtsperson does diagrams and calculations; the catalogue draughtsperson draws for manuals and notices; in the design offices of car, railway, aircraft, space and ship industries | 3 | kinds | FR-CIDJ-DESS",
"fr-start | France, same page: many courses, from the vocational baccalaureate (3D modelling and prototyping) through the BTS in design of industrial products to the vocational bachelor and the BUT; beginner 2,200 euros gross a month | 2200 | EUR a month | FR-CIDJ-DESS",
"fr-proj | France, dessinateur projeteur: overall and detail plans in two or three dimensions, adapted and corrected as the project goes on; may cost a project, study feasibility, follow the site, lead a team; needs mathematics, geometry in space, rigour, knowledge of the sector | 1 | description | FR-CIDJ-PROJ",
"nl-tc | Netherlands, mbo level 4 tekenaar constructeur: 3 to 4 years; CAD drawings of mechanical products with the right dimensions and a check of the whole; school with placements, or four days of work and one of school a week with a contract and pay; entry with a vmbo diploma of the higher streams, mbo level 2 or 3, or the move to the fourth year of havo or vwo | 3--4 | years | NL-KMBO-TC",
"nl-tw | Netherlands, mbo level 3 tekenaar werktuigbouw: 2 to 3 years, with the way on to level 4 | 2--3 | years | NL-KMBO-TW",
"es-dfm | Spain, Técnico Superior en Diseño en Fabricación Mecánica: 2,000 hours; designs mechanical products, sheet-metal tools, moulds and patterns; jobs: designer-draughtsperson, CAD technician, developer of products, dies, tooling, moulds | 2000 | hours | ES-RD1630",
"in-dgt | India, trade certificate Draughtsman Mechanical: two years, 1,200 hours a year and 150 hours a year in industry; class 10 with science and mathematics, age 14; first year drawing instruments, freehand drawing, projections, sections, welds, 2D software and a view of allied trades from fitter to foundry; second year pulleys, gears, cams, 3D modelling, workshop layout, assembly drawings with a bill of materials | 2 / 1200 / 150 | years / hours / hours | IN-DGT-DM",
"in-isro | India, space agency, propulsion centre LPSC, August 2026: Draughtsman B, level 3, 21,700 to 69,100 a month before allowances; class 10 and an ITI certificate as draughtsman (mechanical); one mechanical post; written test of 90 minutes with 80 questions, then a skill test that is only passed or failed | 21700--69100 | INR a month | IN-LPSC26",
"in-csl | India, Cochin Shipyard, December 2025: Senior Ship Draftsman (Mechanical), 20 posts; three-year diploma in mechanical engineering with 60 % of the marks and two years of experience as a draughtsperson; grade W7, basic pay 23,500, in all 42,773 a month; online test, then a practical test, half of the marks to pass; at most 35 years old | 42773 / 20 | INR a month / posts | IN-CSL-W7",
"id-polman | Indonesia, state polytechnic for manufacturing in Bandung, 2026: three-year diploma (D3) in design of precision tools, applied bachelor in mechanical design; any upper-secondary diploma, at most 21 years old on 1 July, no colour blindness; by test score or own test | 21 | years of age | ID-POLMAN26",
"us-job | United States, federal standard, engineering technician (drafting): chooses the views, sections, stage of assembly and detail drawings; prepares complete sets from incomplete sketches, layouts or models and spoken information | 1 | description | US-OPM-0800T",
"us-shop | United States, same standard: shop drawings carry sections and subassemblies, dimensions, tolerances, fits, ways of making, standard parts; information from the designer, handbooks and makers' publications | 1 | description | US-OPM-0800T",
"us-ihs | United States, Indian Health Service, July 2026: engineering technician (drafting), grade 8 with promotion up to grade 9; 55,822 to 75,989 dollars a year; asks for a year of experience with CAD drawing sets | 55822--75989 | USD a year | US-JOBS-IHS",
"us-tasks | United States, mechanical drafters: 3D models, detailed drawings and specifications of equipment, dies, tools and controls; check dimensions of materials; schematic and angle views of parts, assemblies and machines | 5 | tasks | US-ONET-MD",
"us-ctx | United States, mechanical drafters: indoors every day 100 %; sitting almost all the time 47 %, more than half 41 %; the same movements almost all the time 42 %; 40 hours 56 %, more 44 %; safety equipment every day 45 %; distracting noise once a week or more, not every day 31 %; regular schedule 67 %, irregular 33 %; time pressure once a week 45 %; constant contact with others 37 %; error serious 40 %, very serious 19 % | 100 / 47 / 41 / 42 / 56 / 44 / 45 / 31 / 67 / 33 / 45 / 37 / 40 / 19 | % of answers | US-ONET-MD",
"us-edu | United States, same group, education asked of a new hire: high-school diploma 44 %, two-year degree 23 % | 44 / 23 | % of answers | US-ONET-MD",
"us-emp | United States, same group: 42,100 employees in 2025; a decline to 2035; 2,900 openings a year | 42100 / 2900 | employees / openings | US-ONET-MD",
"uk-ncs | United Kingdom, CAD technician: starter 24,000, experienced 42,000 pounds; 37 to 42 hours a week, between 8 am and 6 pm; advanced apprenticeship with 5 GCSEs at grades 9 to 4 with English and mathematics; T level in design and development; some makers of software offer student packages or free trials | 24000--42000 | GBP a year | UK-NCS-CAD",
"uk-se | England, apprenticeship engineering design technician, level 3: 42 months; five options, one of them mechanical; design offices of power, water, oil, nuclear, food, defence, chemicals; mostly at the office in project teams, at times on site; reports to a design manager who approves and signs off | 42 / 5 | months / options | UK-SE-0164P",
"uk-duty | England, same standard, duties: reads the technical information to find what the customer needs; checks and comments on the design; helps to compare options; keeps documents and drawing registers up to date by the change procedure; updates designs to what was really built; helps to choose materials and components; makes parts lists and bills of materials; designs must be feasible and possible to build | 25 | duties | UK-SE-0164P",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 3120 CAD, drawing and architectural technicians, full-time employee jobs, gross annual pay: P10 24,045.1; P25 29,382.5; median 35,080.5; P75 42,680.8 | 35080.5 | GBP a year | UK-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, entry: the tenth percentile of CAD, drawing and architectural technicians (mdraw:uk-ashe, 24,045.1) lies below the legal minimum of 2026 for a full-time year, which is used (indpay:uk-floor) | 24784.5 | GBP a year | UK-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: the first quartile of the same group (mdraw:uk-ashe) | 29382.5 | GBP a year | UK-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median of the same group (mdraw:uk-ashe) | 35080.5 | GBP a year | UK-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the third quartile of the same group (mdraw:uk-ashe) | 42680.8 | GBP a year | UK-ASHE-T14",
]
