from mk import C
c=C('quality-control-analyst','qca','quality control analyst',5,intro='Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), chemistry-technician.md (`chemt`), laboratory-technician.md (`ltec`), industrial-pharmacist.md (`indph`, Book 5).\nCodes (not printed): O*NET-SOC 19-4099.01 Quality Control Analysts; ISCO-08 3111, 2113; SOC 2020 3115; PCS 475B, 387D.')
c.src('ONET-4099-01','O*NET OnLine, details report 19-4099.01 Quality Control Analysts (tasks, work context, education, projections of the wider group)','https://www.onetonline.org/link/details/19-4099.01')
c.row('us-tasks','United States, quality control analysts, tasks: routine and non-routine analyses of raw materials, in-process materials, finished goods, environmental and stability samples; interpret results, compare them with specifications and control limits and advise on release; calibrate, validate or maintain laboratory equipment; complete test documentation, logbooks and inventories; write deviation reports, testing protocols and trend analyses; take part in out-of-specification and failure investigations and recommend corrective actions; train other analysts; supply data for regulatory submissions; write or revise standard operating procedures; take part in internal audits; validate or transfer analytical methods; review data from contract laboratories','list','text','ONET-4099-01')
c.row('us-ctx','United States, quality control analysts, share of workers: being exact extremely important 85 and very important 15; contaminants every day 64; hazardous conditions every day 59; hands on objects or controls almost continually 64; standing about half the time 46; distracting noise every day 59; time pressure every day 32 and once a week or more 30; consequence of an error extremely serious 42; repeating the same tasks extremely important 46; work week more than 40 hours 64 and 40 hours 36; regular schedule 84','see quantity','% of workers','ONET-4099-01')
c.row('us-edu','United States, quality control analysts, education asked of a new hire: high-school diploma 38; bachelor\'s degree 28; post-secondary certificate 10','38; 28; 10','% of respondents','ONET-4099-01')
c.row('us-jobs','United States, wider group (life, physical and social science technicians, all other): employees 2025; openings a year on average 2025--2035; growth 3 to 4 % (average)','89500; 11200','jobs','ONET-4099-01')
c.src('EU-GMP-6','European Commission, EudraLex volume 4, EU guidelines for good manufacturing practice, part 1, chapter 6 Quality Control (in operation since 1 October 2014)','https://health.ec.europa.eu/system/files/2016-11/2014-11_vol4_chapter_6_0.pdf')
c.row('eu-gmp','European Union, medicines: materials are not released for use, nor products for sale, until their quality has been judged satisfactory; quality control must be independent of production (each authorised manufacturer has a quality control department under a qualified and experienced person); its staff have access to production areas for sampling; test methods should be validated; tests are recorded, calculations critically examined, data out of specification or out of trend investigated; the stability of a medicine is monitored after it is marketed, over its shelf life','rule','text','EU-GMP-6')
c.src('UK-NCS-QC','National Careers Service (England), Quality control officer','https://nationalcareers.service.gov.uk/job-profiles/quality-control-assistant')
c.row('uk-ncs','United Kingdom, quality control officer: typical pay starter 25,000, experienced 40,000; 37 to 42 hours a week, evenings, weekends or shifts possible; foundation degree, higher national diploma or degree (some industries want a science, engineering or pharmaceutical one); Quality Practitioner level 4 apprenticeship, 1 to 2 years; start as an assistant and train on the job; may become quality manager, freelance consultant or move to research, health and safety or project management','25000; 40000; 37--42; 1--2','GBP a year; hours; years','UK-NCS-QC')
c.row('fr-g','France, a recruiter\'s pay guide 2026, quality control technician, life sciences, fixed gross: 0--2 years 25,000--30,000; 2--5 years 30,000--35,000; 5--10 years 35,000--38,000; 10--15 years and more 38,000--42,000','25000--30000; 30000--35000; 35000--38000; 38000--42000','EUR a year','MP-FR-LS')
c.row('fr-g-ctx','France, same guide: head of quality control 45,000--55,000 at 0--2 years, 55,000--65,000 at 2--5, 65,000--75,000 at 5--10 and 75,000--90,000 at 10--15 years and more','45000--90000','EUR a year','MP-FR-LS')
c.src('IN-NIB-JS','National Institute of Biologicals (India), Recruitment Rules for the post of Junior Scientist, 2 March 2026','https://nib.gov.in/media/Recruitment%20Rules%20for%20the%20post%20of%20JS_LT_LA_Final_02.03.2026.pdf')
c.row('in-nib','India, national institute testing biological medicines, junior scientist: 39 posts (2025); pay level 7 (44,900 to 1,42,400); master\'s degree in microbiology, biotechnology, biochemistry, pharmacology or a neighbouring subject and one year of experience, quality control testing of biologicals among the fields accepted; at most 30 years old','39; 7; 1; 30','posts; pay level; years','IN-NIB-JS')
c.src('BR-FIOTEC-QA','Fiotec (Fiocruz support foundation), Analista de Garantia da Qualidade PL I, Bio-Manguinhos, selection of February 2026','https://www.fiotec.fiocruz.br/pt/vagas-projetos/processos-seletivos-simplificados/em-aberto/especialista-em-analista-qualidade-pl-i')
c.row('br-qa','Brazil, public vaccine laboratory (Bio-Manguinhos), quality assurance analyst, mid level, 2026: 8,082.55 a month; twelve-month employment contract, renewable; degree in pharmacy, engineering, chemistry, biology or similar; experience of good laboratory and manufacturing practice; deviations, change control, risk assessment, audits, suppliers, documentation, data integrity','8082.55; 12','BRL a month; months','BR-FIOTEC-QA')
c.src('BR-FIOTEC-QC','Fiotec (Fiocruz support foundation), Analista de Controle de Qualidade, Bio-Manguinhos, selection of October 2024','https://www.fiotec.fiocruz.br/pt/vagas-projetos/processos-seletivos-simplificados/resultados/analista-de-controle-de-qualidade')
c.row('br-qc','Brazil, same laboratory, quality control analyst, 2024: degree in pharmacy or a related field; experience of chromatography and real-time PCR; checking the analysis reports for the release of raw materials, intermediates and finished products; investigating deviations; procedures, change control and technology transfer; reconciling documents with quality assurance for the release','rule','text','BR-FIOTEC-QC')
c.est('nl-est-5','Netherlands 5 years: middle of the analyst scale to middle of the senior analyst scale (chemt:nl-lanx)','4441; 4918','EUR a month','NL-LANX-CAO')
c.est('nl-est-10','Netherlands 10 years: top of the analyst scale to top of the senior analyst scale (chemt:nl-lanx), assumed reached','5101; 5680','EUR a month','NL-LANX-CAO')
c.est('es-est-5','Spain 5 years: group 5 of the chemical agreement (staff responsible for carrying out analyses), a move up assumed','29856.97','EUR a year','ES-QUIM-2026')
c.est('es-est-10','Spain 10 years: group 6 (quality control named among its functions, indph:es-groups), a second move up assumed','34935.76','EUR a year','ES-QUIM-2026')
c.est('pt-est-5','Portugal 5 years: low, level V (chemical analyst); high, level IV (specialist technician) of the pharmaceutical agreement (indph:pt-apifarma)','1120; 1402','EUR a month','PT-BTE43-2024')
c.est('pt-est-10','Portugal 10 years: level IV, a move up assumed','1402','EUR a month','PT-BTE43-2024')
for i,v,t in (('0','25000','the careers service\'s starter pay'),('2-3','31118','midway between the lower quartile and the median'),('5','33974','the median'),('10','38179','midway between the median and the upper quartile')):
    if i!='0': c.est('uk-est-'+i,f'UK {i} years, quality assurance technicians (scipay:uk-3115): {t}',v,'GBP a year','ONS-ASHE-T14')
for i,v,t in (('0','39000','the 10th percentile'),('2-3','44820','linear between the 10th percentile and the median, the median placed at 10 years, at 2.5 years'),('5','50640','the same line at 5 years'),('10','62280','the median')):
    c.est('us-est-'+i,f'US {i} years, wider group of science technicians (scipay:us-194099): {t}',v,'USD a year','US-MNM')
n="Recruiter's guide, quality control technician in life sciences, fixed gross pay."
for pt,lo,hi in ((0,25000,30000),('2-3',30000,35000),(5,35000,38000),(10,38000,42000)):
    c.pay('fr',pt,lo,hi,'year','',2026,'G','qca:fr-g',n if pt==0 else '')
c.pay('nl',0,3781,3914.37,'month',12,2026,'A','chemt:nl-lanx chemt:nl-inv',"Laboratory analyst in two chemical companies' agreements; from 5 years, analyst (low) and senior analyst (high) in one of them.")
c.pay('nl','2-3',4111,4290.78,'month',12,2026,'E','chemt:nl-est-2-3','','a quarter of the way up the scale')
c.pay('nl',5,4441,4918,'month',12,2026,'E','qca:nl-est-5','','middle of the analyst and senior analyst scales')
c.pay('nl',10,5101,5680,'month',12,2026,'E','qca:nl-est-10','','top of the two scales, assumed reached')
c.pay('es',0,26201.81,26201.81,'year','',2026,'A','ltec:es-g4 scipay:es-quim-lab',"Chemical-industry agreement, guaranteed pay: group 4 (analyses under supervision), then groups 5 and 6.")
c.pay('es','2-3',26201.81,26280.24,'year','',2026,'A','ltec:es-g4 ltec:es-g4-sen')
c.pay('es',5,29856.97,29856.97,'year','',2026,'E','qca:es-est-5','','group 5, a move up assumed')
c.pay('es',10,34935.76,34935.76,'year','',2026,'E','qca:es-est-10','','group 6, a second move up assumed')
c.pay('pt',0,1120,1120,'month',14,2024,'A','indph:pt-apifarma elec:pt-14',"Pharmaceutical-industry agreement 2024, monthly minimum: chemical analyst, then specialist technician; 14 payments.")
c.pay('pt','2-3',1120,1120,'month',14,2024,'A','indph:pt-apifarma elec:pt-14')
c.pay('pt',5,1120,1402,'month',14,2024,'E','qca:pt-est-5 elec:pt-14','','chemical analyst (low), specialist technician (high)')
c.pay('pt',10,1402,1402,'month',14,2024,'E','qca:pt-est-10 elec:pt-14','','specialist technician, a move up assumed')
n="No scale of the job found: graduate staff of the federal biomedical research institutes, with the performance bonus (80 to 100 points); 13 payments."
for pt,lo,hi in ((0,7710.83,8082.63),('2-3',7958.35,8475.01),(5,8477.64,8886.44),(10,9928.86,10407.66)):
    c.pay('br',pt,lo,hi,'month',13,2026,'E','scipay:br-tecbio qca:br-qa occth:br-13',n if pt==0 else '','graduate scale of a public biomedical institute assumed')
n="Junior scientist of the national institute testing biological medicines, pay level 7, one step a year, basic pay without allowances."
for pt,lo,hi in ((0,44900,44900),('2-3',47600,49000),(5,52000,52000),(10,60400,60400)):
    c.pay('in',pt,lo,hi,'month',12,2026,'S','scipay:in-l7 qca:in-nib occth:in-incr',n if pt==0 else '')
n="No published pay found: civil-service basic pay of a Diploma III holder in a public laboratory, with the laboratory allowance."
for pt,v in ((0,2845900),('2-3',2924200),(5,3005000),(10,3262800)):
    c.pay('id',pt,v,v,'month',12,2026,'S','ltec:id-d3-pay',n if pt==0 else '')
n="No published pay found: general civil-service scale, grade 7, one step a year, basic pay."
for pt,lo,hi in ((0,7010,7010),('2-3',7740,8105),(5,8835,8835),(10,10660,10660)):
    c.pay('sa',pt,lo,hi,'month',12,2024,'E','scipay:sa-g7',n if pt==0 else '','grade 7 of the general scale assumed for a science graduate')
for pt,v,m in ((0,39000,'10th percentile'),('2-3',44820,'between the 10th percentile and the median'),(5,50640,'between the 10th percentile and the median'),(10,62280,'median')):
    c.pay('us',pt,v,v,'year','',2025,'E',f'qca:us-est-{pt} scipay:us-194099',"Percentiles of a wider group of science technicians, mapped to experience." if pt==0 else '',m)
c.pay('uk',0,25000,25000,'year','',2026,'G','qca:uk-ncs',"Careers service, starter pay; then quality assurance technicians, national quartiles mapped to experience.")
c.pay('uk','2-3',31118,31118,'year','',2025,'E','qca:uk-est-2-3','','between the lower quartile and the median')
c.pay('uk',5,33974,33974,'year','',2025,'E','qca:uk-est-5','','median')
c.pay('uk',10,38179,38179,'year','',2025,'E','qca:uk-est-10','','between the median and the upper quartile')
c.write()
