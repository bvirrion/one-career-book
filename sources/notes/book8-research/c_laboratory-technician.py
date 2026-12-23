from mk import C
c=C('laboratory-technician','ltec','laboratory technician',1,intro='Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-minimum-wage.md (`minw`).\nCodes (not printed): O*NET-SOC 19-4021.00 Biological Technicians; ISCO-08 3111, 3141; PCS-ESE 479A, 475A, 625B; SOC 2020 3111.')
P=[0,'2-3',5,10]
c.src('ONET-4021','O*NET OnLine, details report 19-4021.00 Biological Technicians (work context, tasks, employers, projections)','https://www.onetonline.org/link/details/19-4021.00')
c.row('us-tasks','United States, most important tasks: conduct research or assist in it, collecting information and samples such as blood, water, soil, plants and animals; monitor experiments and record data for the research staff; examine animals and specimens for disease or other problems; enter data into databases; isolate, identify and prepare specimens; check that laboratory work keeps to the standards; keep detailed logs; measure or weigh compounds and solutions; clean, maintain and prepare supplies and work areas; set up, calibrate, clean and repair laboratory and field equipment','list','text','ONET-4021')
c.row('us-ctx','United States, share of workers: constant contact with others 94; e-mail every day 88; team work extremely important 86; protective equipment every day 85; being exact extremely important 61; repeating the same tasks extremely important 49; hands on objects or controls almost continually 61; repetitive motions more than half the time 56; standing more than half the time 48 and almost continually 20; indoors with controlled climate every day 56; time pressure every day 23, once a week or more 36; consequence of an error extremely serious 33; contaminants every day 33; hazardous conditions every day 13, once a week or more 31, once a month or more 39; minor burns, cuts or bites every day 20, weekly 33; outdoors in all weathers every day 20; disease or infection once a week or more 12; some freedom to make decisions 81','see quantity','% of workers','ONET-4021')
c.row('us-week','United States: 40-hour week 63; more than 40 hours 35; regular schedule 67; irregular 12','63; 35; 67; 12','% of workers','ONET-4021')
c.row('us-jobs','United States: employees in 2025; openings a year on average 2025--2035; growth much faster than average','74400; 9400','jobs','ONET-4021')
c.row('us-where','United States, employees by sector 2025: professional, scientific and technical services 39; educational services 23; government 14; health care 12; manufacturing 10','39; 23; 14; 12; 10','%','ONET-4021')
c.row('us-edu','United States, education usually needed: a bachelor\'s degree, or a high-school diploma, in the summary page of the occupation','rule','text','US-MNM-4021')
c.src('US-MNM-4021','My Next Move, Biological Technicians','https://www.mynextmove.org/profile/summary/19-4021.00')
c.src('NCS-LABTECH','National Careers Service (England), Laboratory technician','https://nationalcareers.service.gov.uk/job-profiles/laboratory-technician')
c.row('uk-job','England: carries out tests on samples for scientific research, product development and medical diagnosis; 37 to 40 hours a week, weekends and shifts possible; careers-service pay starter 24,000, experienced 31,000','37--40; 24000; 31000','hours; GBP a year','NCS-LABTECH')
c.row('uk-route','England, ways in: a foundation degree, higher national diploma or degree in a science (usually 5 GCSEs at 9 to 4 with English, maths and science, and 3 A levels); college courses such as the T Level in Science (4 or 5 GCSEs); the Laboratory Technician Level 3 or Technician Scientist Level 5 apprenticeship, 2 to 3 years; or directly with laboratory experience, in a school or college science department among others','2--3','years','NCS-LABTECH')
c.row('fr-bts','France, BTS Bioanalyses en laboratoire de contrôle (Amiens): two years after the baccalauréat, mostly in the laboratory, with 14 weeks of placement; biochemistry, cell and molecular biology, microbiology','2; 14','years; weeks','FR-PS26-BIOAC-AMIENS')
c.src('NL-KIESMBO-BMA','KiesMBO (Netherlands), Biologisch medisch analist, mbo level 4','https://www.kiesmbo.nl/opleidingen/produceren-installeren-en-energie-techniek/procesindustrie-en-laboratoria/biologisch-medisch-analist')
c.row('nl-mbo','Netherlands, mbo level 4 Biologisch medisch analist: 3 to 4 years, school route or work route; entry with a vmbo diploma or passage from year 3 to 4 of havo or vwo; students passing 68 %; moving on to hbo 42 %; graduates in work after a year and a half 95 %; average gross starting pay 19 euros an hour; chance of a job 7 out of 10','3--4; 68; 42; 95; 19','years; %; EUR an hour','NL-KIESMBO-BMA')
c.src('ES-TODOFP-LACC','TodoFP (Spanish education ministry), Técnico Superior en Laboratorio de Análisis y de Control de Calidad','https://www.todofp.es/que-estudiar/familias-profesionales/quimica/lab-analisis-control-calidad.html')
c.src('ES-BOE-LACC','Real Decreto 1395/2007, title of Técnico Superior en Laboratorio de Análisis y de Control de Calidad, BOE 281, 23 November 2007','https://www.boe.es/boe/dias/2007/11/23/pdfs/A47920-47949.pdf')
c.row('es-lacc','Spain, higher vocational title in laboratory analysis and quality control: entry with the Bachillerato, a middle-grade vocational title or an entrance test; posts such as analyst in chemical, microbiological, materials or food laboratories, and in training, research and development centres','list','text','ES-TODOFP-LACC')
c.row('es-lacc-h','Spain, the same title: length','2000','hours','ES-BOE-LACC')
c.src('PT-IPC-AQB','Instituto Politécnico de Coimbra (ISEC), CTeSP de Análises Químicas e Biológicas','https://www.ipc.pt/oferta-formativa/ctesp-de-analises-quimicas-e-biologicas/')
c.row('pt-ctesp','Portugal, higher technical course in chemical and biological analysis (Coimbra): two years, 120 credits, four semesters; entry with a secondary diploma, or the test for people over 23; holders can apply to a bachelor\'s degree','2; 120','years; ECTS','PT-IPC-AQB')
c.src('PT-IPCB-CTESP','Instituto Politécnico de Castelo Branco, CTeSP applications 2026/2027','https://www.ipcb.pt/estudar/academicos/candidaturas/ctesp/')
c.row('pt-ipcb','Portugal, Castelo Branco, the same course: places in the second phase of 2026--2027; entry subject biology or chemistry','12','places','PT-IPCB-CTESP')
c.src('BR-IFSC-BIOTEC','Instituto Federal de Santa Catarina, Câmpus Lages, curso técnico em Biotecnologia','https://www.ifsc.edu.br/en/curso-tecnicos/-/visualizar/biotecnologia/Campus-Lages/28/38/iInnIYLz2yYU')
c.row('br-tec','Brazil, technical course in biotechnology (IFSC, Lages): 1,200 hours over four semesters, evenings, 40 places; care of glassware and instruments, handling of reagents and biological material, chemical, physico-chemical and microbiological techniques','1200; 4; 40','hours; semesters; places','BR-IFSC-BIOTEC')
c.src('DGT-LACP','Directorate General of Training (India), CTS curriculum, Laboratory Assistant (Chemical Plant)','https://dgt.gov.in/sites/default/files/2023-12/LA%20(CP)_CTS2.0_NSQF-4.pdf')
c.row('in-iti','India, industrial training institutes, trade of laboratory assistant (chemical plant): two years, ending with the national trade certificate','2','years','DGT-LACP')
c.src('ID-AKA','Politeknik AKA Bogor (ministry of industry), D-III Analisis Kimia','https://aka.ac.id/program-studi/analisis-kimia/')
c.row('id-d3','Indonesia, polytechnic diploma (D-III) in chemical analysis at Bogor, run by the ministry of industry; graduates carry the title Ahli Madya Sains; independent chemical analysis for industry','D-III','diploma','ID-AKA')
c.src('SA-TVTC-LAB','Technical and Vocational Training Corporation (Saudi Arabia), training plan, diploma in chemical laboratory technology (1446 H, 2024)','https://tvtc.gov.sa/ar/Departments/tvtcdepartments/cdd/DocLib/%D8%A7%D9%84%D8%AF%D8%A8%D9%84%D9%88%D9%85/%D8%A7%D9%84%D8%AE%D8%B7%D8%B7%20%D8%A7%D9%84%D9%86%D8%B5%D9%81%D9%8A%D8%A9%201446/%D8%A7%D9%84%D8%AA%D9%82%D9%86%D9%8A%D8%A9%20%D8%A7%D9%84%D9%83%D9%8A%D9%85%D9%8A%D8%A7%D8%A6%D9%8A%D8%A9/%D8%A7%D9%84%D8%AE%D8%B7%D8%A9%20%D8%A7%D9%84%D8%AA%D9%81%D8%B5%D9%8A%D9%84%D9%8A%D8%A9%20%D9%84%D8%AA%D8%AE%D8%B5%D8%B5%20%D8%AA%D9%82%D9%86%D9%8A%D8%A9%20%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D8%A8%D8%B1%D8%A7%D8%AA%20%D8%A7%D9%84%D9%83%D9%8A%D9%85%D9%8A%D8%A7%D8%A6%D9%8A%D8%A9%20-%20%D8%AF%D8%A8%D9%84%D9%88%D9%85%20%D9%83%D9%84%D9%8A%D8%A7%D8%AA%20-%20%D9%86%D8%B5%D9%81%D9%8A.pdf')
c.row('sa-tvtc','Saudi Arabia, technical colleges, diploma in chemical laboratory technology: five semesters, 1,408 training hours and 280 hours of practice in a workplace; laboratories of companies, public bodies and research centres','5; 1408; 280','semesters; hours','SA-TVTC-LAB')
c.src('SA-TAIF-2019','Taif University, list of administrative and technical posts open to competition (document of February 2019)','https://www.tu.edu.sa/Attachments/d93b4240-47fa-4654-a3c0-15f790ce21ca_.pdf')
c.row('sa-post','Saudi Arabia, a public university\'s laboratory technician posts: grade 5 of the general scale; a preparatory programme of at least two years after secondary school, in chemistry among other subjects','5; 2','grade; years','SA-TAIF-2019')
# pay rows
c.est('fr-est-0','France entry: middle of the median band shared by the technicians of industrial research (PCS 475A) and the skilled laboratory workers (625B) aged 19--22 (scipay:fr-475a, scipay:fr-625b); the public technicians\' band at that age (18,000--19,999) lies below the legal minimum of a full year and is not used','27000','EUR a year','INSEE-BTS2023')
c.est('fr-est-2-3','France 2--3 years, ages 23--26: middles of the median bands of public research and teaching technicians (scipay:fr-479a) and of technicians of industrial research (scipay:fr-475a)','29000; 32500','EUR a year','INSEE-BTS2023')
c.est('fr-est-5','France 5 years, ages 27--30: the same two bands','32500; 37500','EUR a year','INSEE-BTS2023')
c.est('fr-est-10','France 10 years, ages 31--34: the same two bands','32500; 45000','EUR a year','INSEE-BTS2023')
for i,v,t in (('0','3202','scale 7, step 0, assumed for a starter'),('2-3','3369; 3873','scale 7, step 2, to scale 9, step 0, the scale of an advertised post asking two years of practice (scipay:nl-wur-rt)'),('5','3706; 4422','scale 7, step 5, to scale 9 after three years in it'),('10','4159; 5264','scale 7, step 10, to the top of scale 9')):
    c.est('nl-est-'+i,f'Netherlands {i} years, universities\' scales (scipay:nl-univ): {t}',v,'EUR a month','RU-CAONU; NL-WUR-RT')
c.row('es-g4','Spain, chemical industry: laboratory analyses done under supervision are group 4 work (scipay:es-quim-lab), for which the training named is the Bachillerato or a middle-grade vocational title with experience; guaranteed pay of group 4 and group 5, 2026','26201.81; 29856.97','EUR a year','ES-QUIM-XXI; ES-QUIM-2026')
c.row('es-g4-sen','Spain, group 4 with one three-year seniority period and with two (scipay:es-quim-senior): 26,201.81 + 78.43; + 156.86','26280.24; 26358.67','EUR a year','ES-QUIM-XXI; ES-QUIM-2026')
c.est('pt-est-5','Portugal 5 years: still the first position of assistente técnico, a move needing eight evaluation points (stat:pt-ine)','1035.63','EUR a month','DGAEP-SRAP')
c.est('pt-est-10','Portugal 10 years: second position, assumed reached by then','1074.56','EUR a month','DGAEP-SRAP')
c.row('in-l2-11','India, pay matrix level 2, cells 1; 3; 4; 6; 11','19900; 21100; 21700; 23100; 26800','INR a month','IN-7CPC-RULES')
c.row('id-d3-pay','Indonesia, Diploma III laboratory staff of a public institution: basic pay in grade II/c (scipay:id-pns2c) plus the functional allowance of the first skilled level, 360,000 (scipay:id-plp), with 0 / 3 / 5 / 10 years, no promotion','2845900; 2924200; 3005000; 3262800','IDR a month','ID-BKN-PP5; ID-PERPRES21')
c.est('us-est-2-3','US 2--3 years: linear between the 10th percentile (40,330) and the median (57,510) of biological technicians, the median placed at 10 years, at 2.5 years','44600','USD a year','US-MNM')
c.est('us-est-0','US entry: 10th percentile of biological technicians (scipay:us-194021)','40330','USD a year','US-MNM')
c.est('us-est-5','US 5 years: the same line at 5 years','48900','USD a year','US-MNM')
c.est('us-est-10','US 10 years: the median of biological technicians','57510','USD a year','US-MNM')
c.est('uk-est-0','UK entry: 25th percentile of full-time laboratory technicians (scipay:uk-3111)','25020','GBP a year','ONS-ASHE-T14')
c.est('uk-est-2-3','UK 2--3 years: (25th percentile + median) / 2','26607','GBP a year','ONS-ASHE-T14')
c.est('uk-est-5','UK 5 years: the median','28193','GBP a year','ONS-ASHE-T14')
c.est('uk-est-10','UK 10 years: (median + 75th percentile) / 2','31071','GBP a year','ONS-ASHE-T14')
n="Gross pay by age in the national table, printed in bands: public research technicians (low) and technicians of industrial research (high)."
for pt,lo,hi,m in ((0,27000,27000,'PCS 475A and 625B, ages 19-22'),('2-3',29000,32500,'PCS 479A and 475A, ages 23-26'),(5,32500,37500,'PCS 479A and 475A, ages 27-30'),(10,32500,45000,'PCS 479A and 475A, ages 31-34')):
    c.pay('fr',pt,lo,hi,'year','',2023,'E',f'ltec:fr-est-{pt} scipay:fr-479a scipay:fr-475a',n if pt==0 else '','middle of the median pay band, '+m)
n="Universities' scales: scale 7 assumed for a starter, scale 9 from an advertised post; base pay without the holiday and year-end payments."
for pt,lo,hi in ((0,3202,3202),('2-3',3369,3873),(5,3706,4422),(10,4159,5264)):
    c.pay('nl',pt,lo,hi,'month',12,2026,'E',f'ltec:nl-est-{pt} scipay:nl-univ scipay:nl-wur-rt',n if pt==0 else '','cao NU scale 7 to scale 9, one step a year')
n="Chemical-industry agreement, guaranteed yearly pay: group 4 (analyses under supervision) with seniority; at 10 years up to group 5."
for pt,lo,hi,l in ((0,26201.81,26201.81,'ltec:es-g4'),('2-3',26201.81,26201.81,'ltec:es-g4'),(5,26280.24,26280.24,'ltec:es-g4-sen'),(10,26358.67,29856.97,'ltec:es-g4-sen ltec:es-g4')):
    c.pay('es',pt,lo,hi,'year','',2026,'A',l,n if pt==0 else '')
for pt,v,k,l in ((0,1035.63,'S','scipay:pt-at'),('2-3',1035.63,'S','scipay:pt-at'),(5,1035.63,'E','ltec:pt-est-5'),(10,1074.56,'E','ltec:pt-est-10')):
    c.pay('pt',pt,v,v,'month',14,2026,k,l+' occth:pt-14',"Public service, technical assistant (\\loc{assistente técnico}), 14 payments." if pt==0 else '','' if k=='S' else 'position held or moved up after eight evaluation points')
n="Federal health-research foundation (Fiocruz), public-health technician: total at 80 (low) and 100 (high) performance points, without qualification bonus, one step a year, 13 payments."
for pt,lo,hi in ((0,4195.20,4370.00),('2-3',4322.08,4569.61),(5,4587.15,4778.35),(10,5127.05,5340.65)):
    c.pay('br',pt,lo,hi,'month',13,2026,'S','scipay:br-fioctec phys:br-ct occth:br-13',n if pt==0 else '')
n="National research council (CSIR), technician recruited with a trade certificate: pay level 2, one cell a year, basic pay without allowances."
for pt,lo,hi in ((0,19900,19900),('2-3',21100,21700),(5,23100,23100),(10,26800,26800)):
    c.pay('in',pt,lo,hi,'month',12,2026,'S','ltec:in-l2-11 scipay:in-csirtech occth:in-incr',n if pt==0 else '')
n="Public educational laboratories, Diploma III: civil-service basic pay plus the functional allowance of the first level, no promotion."
for pt,v in ((0,2845900),('2-3',2924200),(5,3005000),(10,3262800)):
    c.pay('id',pt,v,v,'month',12,2026,'S','ltec:id-d3-pay',n if pt==0 else '')
n="General civil-service scale, grade 5 (a university's laboratory technician posts), one step a year, basic pay."
for pt,lo,hi in ((0,5240,5240),('2-3',5770,6035),(5,6565,6565),(10,7890,7890)):
    c.pay('sa',pt,lo,hi,'month',12,2024,'S','scipay:sa-g5 ltec:sa-post',n if pt==0 else '')
for pt,v,m in ((0,40330,'10th percentile'),('2-3',44600,'between the 10th percentile and the median'),(5,48900,'between the 10th percentile and the median'),(10,57510,'median')):
    c.pay('us',pt,v,v,'year','',2025,'E',f'ltec:us-est-{pt} scipay:us-194021',"Biological technicians, percentiles mapped to experience." if pt==0 else '',m)
for pt,v,m in ((0,25020,'25th percentile'),('2-3',26607,'between the 25th percentile and the median'),(5,28193,'median'),(10,31071,'between the median and the 75th percentile')):
    c.pay('uk',pt,v,v,'year','',2025,'E',f'ltec:uk-est-{pt} scipay:uk-3111',"Full-time laboratory technicians, percentiles mapped to experience." if pt==0 else '',m)
c.write()
