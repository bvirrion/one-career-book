import sys; sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book12b/scripts')
from mk import *
c=C('criminologist','crimin','Criminologist',30,'Shared pay rows: `study-sciences-pay.md` (scipay), `mathematician.md` (math, Book 7), `university-lecturer.md` (univlec, half A), `study-us-bls-9-14.md` (bls), `study-12b-schools.md` (humbsch), `social-researcher.md` (socires), `sociologist.md` (sociol).')
AT='https://www.academictransfer.com/en/jobs/'
c.src(('NL-NSCR-INT','NSCR, researcher on interventions, July 2026 (AcademicTransfer)',AT+'362917/onderzoeker-immersed-in-interventions/'),
('NL-NSCR-FISH','NSCR, researcher in green criminology, October 2026 (AcademicTransfer)',AT+'364468/kwantitatief-onderzoeker-met-passie-voor-groene-criminologie-en-dataverzameling/'),
('NL-WODC-REC','Ministry of Justice and Security, WODC, researcher on reoffending, September 2026 (AcademicTransfer)',AT+'363749/wetenschappelijk-onderzoeker-doorontwikkeling-recidiveonderzoek'),
('UK-GRE-CRIM','University of Greenwich (LASE), Senior Lecturer in Criminology, October 2026 (jobs.ac.uk)','https://www.jobs.ac.uk/job/DTJ321/'),
('UK-NCS-CRIM','National Careers Service, Criminologist','https://nationalcareers.service.gov.uk/job-profiles/criminologist'),
('US-CSULB','California State University, Long Beach, Assistant Professor of Criminology, July 2026','https://asc41.org/wp-content/uploads/position_ad_csulb_0726.pdf'),
('FR-DNPJ-DRC','Direction nationale de la police judiciaire, chef de la division de la recherche criminologique, July 2026','https://choisirleservicepublic.gouv.fr/offre-emploi/dnpj-sdspt-chef-de-la-division-de-la-recherche-criminologique-reference-MINT_BA092ACA-119834/'),
('FR-DNPJ-SIR','Direction nationale de la police judiciaire, analyste au SIRASCO, 2026','https://choisirleservicepublic.gouv.fr/offre-emploi/dnpj-sirasco-analyste-au-sirasco-reference-MINT_BA092ACA-124799/'),
('FR-TJ-MARS','Tribunal judiciaire de Marseille, assistant spécialisé, analyste criminel, 2026','https://choisirleservicepublic.gouv.fr/offre-emploi/2026-2159699/'),
('ES-UNED-CRIM','BOE-A-2026-9339, UNED, posts of university teachers, 29 April 2026','https://www.boe.es/boe/dias/2026/04/29/pdfs/BOE-A-2026-9339.pdf'),
('BR-FBSP','Fórum Brasileiro de Segurança Pública, postdoctoral grant on the prison plan Pena Justa, October 2026','https://forumseguranca.org.br/wp-content/uploads/2026/10/edital-bolsa-pd-pena-justa-fbsp.pdf'),
('BR-FAPESP-CENAS','Agência FAPESP, three postdoctoral grants on open scenes of drug use, 2026','https://agencia.fapesp.br/ccd-cenas-abertas-de-uso-de-drogas-tem-tres-vagas-de-pos-doutorado/57120'),
('BR-UFRGS-MOD','UFRGS, Programa de Pós-Graduação em Segurança Cidadã, postdoctoral grant, May 2026','https://www.ufrgs.br/ppgseg/wp-content/uploads/2026/05/edital_posdoc_procad_abm.pdf'),
('ID-PK','Text of the rules on the post Pembimbing Kemasyarakatan (Paralegal.id)','https://paralegal.id/jabatan-fungsional/pembimbing-kemasyarakatan'))
r=c.row
r('nl-int','Netherlands, study centre for crime and law enforcement NSCR in Amsterdam, postdoc 2026: which sentences and which help with income, family and health people get in the course of their life, in which order, and what works against new offences; prepares and analyses register data of the statistics office and the justice system; articles; answers for the management of the data; supervises younger researchers; doctorate in criminology, sociology, psychology, economics or data science','list','text','NL-NSCR-INT')
r('nl-intpay','The same: four years, 32 hours a week; 4,374 to 4,885 a month for full time; 8 weeks of leave; partly from home','4; 32; 4374; 4885; 8','years; hours; EUR a month; weeks','NL-NSCR-INT')
r('nl-fish','Netherlands, NSCR, researcher in green criminology 2026: extent and effects of illegal fishing; there is no central data base, so the researcher finds and collects data; works with groups that hold opposite views and builds trust; R, Stata or Python; one year, then three more','1; 3','years','NL-NSCR-FISH')
r('nl-rec','Netherlands, research centre of the justice ministry WODC, researcher on reoffending 2027 to 2031: regular measures of new convictions, police reports compared with court data, careers in crime over the course of life, literature on how people stop; writes clear reports for policy; doctorate or five years of practice; large data files; 32 to 36 hours; 4,132 to 6,275 a month','5; 32--36; 4132; 6275','years; hours; EUR a month','NL-WODC-REC')
r('uk-gre','United Kingdom, Greenwich in London, senior lecturer in criminology 2026: teaches criminal justice policy and quantitative methods to bachelor\'s and master\'s students, leads modules, does research, supports the well-being of students; doctorate; a school of law and criminology with over 2,000 students and 50 full-time staff','2000; 50','students; staff','UK-GRE-CRIM')
r('uk-grepay','The same: 46,970 to 57,666 a year and 4,313 London weighting','46970; 57666; 4313','GBP a year','UK-GRE-CRIM')
r('uk-ncs','United Kingdom, criminologists: research the reasons why people commit crime; analyse data from surveys and intelligence to spot trends; speak to offenders and former offenders in prisons and probation services; work on programmes of rehabilitation; recommend ways to make court sentences more effective; advise policy makers; present findings at conferences; an office, a prison or visits to sites','list','text','UK-NCS-CRIM')
r('uk-ncsctx','The same: 37 to 40 hours a week, 9 to 5; work may be emotionally demanding, with nights away from home; a postgraduate course in criminology accepts most degree subjects; ways on: senior policy adviser, specialist in online abuse, organised crime or young offenders, professor','37--40','hours a week','UK-NCS-CRIM')
r('us-csulb','United States, Long Beach in California, assistant professor of criminology, criminal justice and emergency management from 2027: courses for bachelor\'s and master\'s students in the classroom and online, research and articles, service to the university and the community; doctorate; hiring range 7,900 to 8,500 a month, twelve payments, class of pay 6,221 to 13,224','7900; 8500; 6221; 13224; 12','USD a month; payments','US-CSULB')
r('fr-drc','France, judicial police, division for criminological research in Nanterre 2026: a team of three, a criminologist, an economist and a specialist in cognitive sciences; applied studies on drug trafficking, violence in families, violence against minors and killings; collects data, quantitative and qualitative methods, reports, talks; contacts with universities in France and abroad','3','people','FR-DNPJ-DRC')
r('fr-sir','France, judicial police, intelligence service on organised crime: analysts follow criminal groups of a region of the world, assess the threat, write analyses and meet partners from other countries; about 130 staff in the network','130','staff','FR-DNPJ-SIR')
r('fr-mars','France, court of Marseille 2026: specialist assistant for the analysis of crime works for the investigating judges, compares files, draws links between cases, writes notes; four years of study and four years of practice; organised crime and money','4; 4','years','FR-TJ-MARS')
r('es-uned','Spain, distance university UNED, April 2026: post of titular in the department of criminal law and criminology; courses on theory of criminology, patterns of crime and policy on crime; research on criminology of sport and on the analysis of data','1','post','ES-UNED-CRIM')
r('br-fbsp','Brazil, forum for public security in São Paulo, postdoctoral grant 2026: cost and working of the national plan for prisons in the 26 states and the federal district; reads the plans of the states, visits prisons and offices, interviews managers and staff, leads workshops; one place','1; 26','place; states','BR-FBSP')
r('br-cen','Brazil, São Paulo, three postdoctoral grants 2026 on the open scenes of drug use: doctorate in any subject; practice with interviews among vulnerable people, or with statistics, programming and maps; open to foreigners; 12,570 a month and a reserve of 10 per cent for costs','3; 12570; 10','grants; BRL a month; %','BR-FAPESP-CENAS')
r('br-ufrgs','Brazil, Porto Alegre, postdoctoral grant 2026: computer models of environmental crime and of policies on security; doctorate of at most five years ago; Python; up to 12 months','5; 12','years; months','BR-UFRGS-MOD')
r('id-pk','Indonesia, civil-service post in prisons and probation (Pembimbing Kemasyarakatan): studies the situation of offenders for the courts and prisons, accompanies, guides and supervises them','list','text','ID-PK')
r('id-dos','Indonesia, recruitment of the higher education ministry 2026: lecturers with a master\'s in criminology wanted: two posts at Universitas Negeri Makassar, one at Universitas Samudra','2; 1','posts','ID-DIKTI-26')
c.src(('ID-DIKTI-26','Kementerian Pendidikan Tinggi, Sains, dan Teknologi, announcement of the civil-service recruitment of 2026, with annex','https://kemdiktisaintek.go.id/api/file/humas-production/announcements/2026/12/files/e1aeb55e-6948-4392-81cc-ebc0f3723cba/PENGUMUMAN_SELEKSI_PENERIMAAN_CPNS_KEMDIKTISAINTEK_TA_2026.pdf'))
c.fr_insee('342G','study and research engineers of public research',[('23--26',30000,34999),('27--30',35000,39999),('27--30',35000,39999),('31--38',40000,49999)],24,'Median band of the study and research engineers of public research, by age.',ids='scipay:fr-342g')
c.cell('nl','0',3496.31,period='month',per=12,kind='S',ids='scipay:nl-rijk socires:nl-jr',note='Research centre of the justice ministry: scale 10 as junior researcher, scale 11 from five years on.')
c.cell('nl','2-3',3854.80,4132.76,period='month',per=12,kind='S',ids='scipay:nl-rijk socires:nl-jr')
c.cell('nl','5',4132.76,period='month',per=12,kind='S',ids='scipay:nl-rijk crimin:nl-rec')
c.cell('nl','10',5171.91,period='month',per=12,kind='S',ids='scipay:nl-rijk crimin:nl-rec')
c.cell('es','0',30600,period='year',year=2025,kind='S',ids='math:es-jdc',note='State postdoctoral contract, then assistant with a doctorate, then a permanent post as titular.')
c.cell('es','2-3',31863.44,period='year',year=2025,kind='S',ids='math:es-contr')
c.cell('es','5',35316,period='year',year=2025,kind='S',ids='math:es-contr')
c.cell('es','10',38735.36,period='year',year=2025,kind='S',ids='math:es-titular')
c.scale('pt',[1499.15,1499.15,1762.31,1762.31],'14','E','scipay:pt-ts','Degree career of the public service.','first and second positions of the degree career assumed',src='DGAEP-SRAP')
c.cell('br','0',12570,period='month',per=12,kind='S',ids='crimin:br-cen',note='Research grant after the doctorate, then professor at a federal university.')
c.cell('br','2-3',12570,period='month',per=12,kind='S',ids='crimin:br-cen')
c.cell('br','5',13753.96,period='month',per=13,kind='S',ids='math:br-prof')
c.cell('br','10',15308.15,period='month',per=13,kind='S',ids='math:br-prof')
c.cell('in','0',57700,period='month',per=12,kind='S',ids='univlec:in-curaj',note='Assistant professor at a central university, academic level 10, without allowances.')
for p,v,m in (('2-3',61200,'two'),('5',66800,'five'),('10',77500,'ten')): c.cell('in',p,v,period='month',per=12,ids='univlec:in-curaj',src='UL-CURAJ',method=f'{m} yearly increments of 3 per cent on the first cell')
for p in ('0','2-3'): c.cell('id',p,2903600,7982600,period='month',per=12,kind='S',ids='scipay:id-dikti crimin:id-dos',note='Range announced for lecturers in 2026, from five years on for those with a doctorate.' if p=='0' else '')
for p in ('5','10'): c.cell('id',p,2903600,11661200,period='month',per=12,kind='S',ids='scipay:id-dikti')
c.scale('sa',[7620,(8500,8940),11100,13575],'12','E','scipay:sa-lect math:sa-fac','University scale, lecturer, then assistant professor.','university scale assumed for a teacher of criminology',src='KSU-FAC')
for p in ('0','2-3'): c.cell('us',p,94800,102000,period='year',kind='S',ids='crimin:us-csulb',note='Assistant professor in Long Beach after the doctorate; then the official wages of sociologists.' if p=='0' else '')
for p,m in (('5','median of sociologists, the official group nearest to criminologists'),('10','median of sociologists in state governments and in all industries, taken as the range')):
    c.cell('us',p,*( (106030,) if p=='5' else (106030,125770)),period='year',ids='bls:sociologists',src='BLS-SOCIOLOGISTS',method='median of sociologists, the official group nearest to criminologists' if p=='5' else 'from the median of all sociologists to that in research and development')
c.cell('uk','0',37300,period='year',kind='S',ids='socires:uk-paydep socires:uk-ho',note='Home Office research officer, senior officer of the statistics office, then senior lecturer at Greenwich without London weighting.')
c.cell('uk','2-3',43644,period='year',kind='S',ids='socires:uk-ons')
c.cell('uk','5',46970,57666,period='year',kind='S',ids='crimin:uk-grepay')
c.cell('uk','10',57666,period='year',kind='S',ids='crimin:uk-grepay')
c.write()
