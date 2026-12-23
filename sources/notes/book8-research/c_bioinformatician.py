# NOTE: UK rows were corrected afterwards by hand (healthcareers.nhs.uk is closed); the ledger and CSV are the masters, do not rerun.
import sys,csv,os; sys.path.insert(0,'/tmp/claude-1000/s/466890632937/scratchpad/book8/sh')
from led import *
S='bioinformatician'; f=ROOT+f'sources/ledger/{S}.md'
if not os.path.exists(f):
    open(f,'w').write("""# Ledger --- bioinformatician (prefix `binf`), Book 8, no. 16, written 2026-12-22

Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`).
Codes (not printed): O*NET-SOC 19-1029.01; ISCO-08 2131; SOC 2020 2112.

## Sources

| key | source | URL |
|---|---|---|
| ONET-BINF | O*NET OnLine, details report 19-1029.01 Bioinformatics Scientists | https://www.onetonline.org/link/details/19-1029.01 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
""")
l=L(S,'binf')
O='ONET-BINF'
l.row('us-tasks','United States, bioinformatics scientists, tasks: consult with researchers to analyse problems and determine computational strategies; statistical and computational tools for genetic analysis, gene expression or gene function; analysis of large molecular datasets (genomic sequences, proteomics) for clinical or basic research; new computational approaches; compile data for genome annotation or structural bioinformatics; publications, conferences and project reports; test new tools and software; algorithms including supervised and unsupervised machine learning and dynamic programming; write or customise software; public and commercial genomic databases; data models and databases; read the literature','list','text',O)
l.row('us-ctx','United States, bioinformatics scientists, share of workers: exactness extremely important 89; e-mail every day 81; face-to-face discussions every day 52, once a week or more 48; team work extremely important 54, very important 27; a lot of freedom in decisions 61, very little 19; a lot of freedom in setting tasks and goals 66; strict deadlines every day 19, once a week or more 47; a mistake extremely serious 11, fairly serious 51, not serious at all 30; job slightly automated 50, not at all 23; competition extreme 29','see quantity','% of workers',O)
l.row('us-edu',"United States, bioinformatics scientists, what a new hire needs: master's 42, doctorate 28; most posts of this level require graduate school, many more than five years of experience",'42; 28','% of answers',O)
P='FR-INRAE-31144'; l.src(P,'Choisir le service public, INRAE offer OT-31144, Ingénieur-e bioinformaticien-ne en génomique et pangénomique végétales, Haute-Corse','https://choisirleservicepublic.gouv.fr/offre-emploi/INRAE-OT-31144/')
l.row('fr-inrae','France, national agricultural research institute, San Giuliano (Corsica), post free from 30 November 2026: build graph pangenomes of two panels of citrus (resistance to a disease; fruit quality); list the assemblies and annotations that exist, judge their quality, find the gaps, take part in the choice of the sequencing; quality control, assembly, graphs, indexes; test the graphs; automated, documented and reproducible workflows; work with scientists of genetics and phenotyping','list','text',P)
l.row('fr-inrae-req',"France, same offer: master's or engineering degree (five years of higher education) or doctorate in bioinformatics, computational genomics or computing applied to the life sciences; Linux, shell, Python or R, workflow tools, version control, containers, high-performance computing; scientific English; meeting deadlines; rigour and traceability",'5','years of higher education',P)
P='FR-INRAE-CE26'; l.src(P,'INRAE, Guide des candidats aux concours externes 2026, ingénieurs, cadres et techniciens','https://jobs.inrae.fr/sites/jobs/files/guide_candidats_ce_it_2026.pdf')
l.row('fr-inrae-pay','France, INRAE, gross pay a year with bonuses, start and end of the grade: research engineer 36,469 and 58,326 (bonuses 9,000); study engineer, normal class, 29,359 and 46,077 (bonuses 6,025)','36469; 58326; 29359; 46077','EUR a year',P)
P='NL-RUMC-383199'; l.src(P,'AcademicTransfer, vacancy 383199, Bioinformatician Tumorgenetics, Radboudumc, published 17 September 2026','https://www.academictransfer.com/nl/jobs/364046/bioinformatician-tumorgenetics/')
l.row('nl-rumc',"Netherlands, university hospital of Nijmegen: develops and improves the tests of tumour genetics (gene panels, exome, genome) for patients; about 20 bioinformaticians in the department of human genetics, responsible for the analysis of genetic data for diagnosis; doctorate in bioinformatics or a related field, experience in cancer genetics, programming (preferably Java), Linux, high-performance computing",'20','bioinformaticians',P)
l.row('nl-rumc-pay','Netherlands, same post: 3,724 to 5,867 a month for 36 hours (the bounds of scale 10 of the university hospitals), plus 8 % holiday allowance and 8.3 % end-of-year payment; 176 hours of leave a year; an allowance for days worked at home','3724; 5867; 36','EUR a month; hours',P)
l.row('nl-umc10','Netherlands, university hospitals, scale 10 from 1 July 2026, steps 0; 2; 3; 5; 10; 12, a month','3724; 4077; 4285; 4642; 5507; 5867','EUR a month','NL-CAO-UMC-2026')
P='NL-SK-LEIDEN'; l.src(P,'Studiekeuze123, hbo-bachelor Bio-informatica, Hogeschool Leiden','https://www.studiekeuze123.nl/opleidingen/1624-bio-informatica-hogeschool-leiden-hbo-bachelor')
l.row('nl-leiden','Netherlands, Hogeschool Leiden, hbo bachelor in bioinformatics: students; first-year students; open also from mbo level 4','195; 63','students',P)
P='NL-HSL'; l.src(P,'Hogeschool Leiden, Bio-informatica','https://www.hsleiden.nl/opleiding/bio-informatica')
l.row('nl-hsl','Netherlands, same course: programming in Python from the first term, no experience of it needed; structure of DNA, chemistry, data science; projects in groups of four or five; assignments of companies or universities in years 2 and 3; employers named: universities, medicines companies, forensic laboratories, horticulture, small technology firms','4--5','students a group',P)
P='ES-FIBHGM-09'; l.src(P,'Fundación para la Investigación Biomédica del Hospital Gregorio Marañón, job offer 09_2025, Bioinformático/a, 12 December 2025','https://mail.iisgm.com/media/upload/pdf/Oferta%20BIOINFORM%C3%81TICO%20Ref.%2009_2026_1765543512.pdf')
l.row('es-madrid',"Spain, research foundation of a Madrid hospital, bioinformatician in child psychiatry research: degree with a master's in bioinformatics; genetic data of high density, models for longitudinal data; 37.5 hours a week; contract tied to the project; 2,797.65 a month, extra payments included (33,571.80 a year)",'2797.65; 37.5','EUR a month; hours',P)
P='ES-GALSUR-12'; l.src(P,'Fundación Pública Galega de Investigación Biomédica Galicia Sur, job offer 12/26','https://empleo.fundacionbiomedica.es/ofertastrabajo/inscripciones/302/es_ES/newTemplate')
l.row('es-vigo',"Spain, public research foundation, Vigo hospital, July 2026: degree in health sciences or biology with a master's in bioinformatics; complete analysis of gut-bacteria datasets, statistics, and a technical document with every command, version and parameter; 37.5 hours, Monday to Friday; until the end of the project",'26234.84','EUR a year',P)
P='ES-ISABIAL-BI'; l.src(P,'ISABIAL (Alicante), public call for a bioinformatician, conditions','https://isabial.fundanetsuite.com/convocatoriaspropias/es/Convocatorias/DescargarDocumentoBases/246')
l.row('es-alicante',"Spain, health research institute of Alicante, bioinformatician of the shared platform of epidemiology and bioinformatics: degree in biotechnology or equivalent; 37.5 hours; a master's in bioinformatics counts 15 points",'32822.64','EUR a year',P)
l.row('es-est-2-3','Estimate, Spain 2--3 years: the entry range of the three foundations kept, their posts printing no seniority step','26234.84; 33571.80','EUR a year','ES-GALSUR-12; ES-FIBHGM-09')
l.row('es-est-5','Estimate, Spain 5 years: low, the best paid of the three posts; high, the research council A1 post of level 24 after three years (scipay:es-csic)','33571.80; 37382.34','EUR a year','ES-FIBHGM-09; ES-CSIC-23201; ES-IBSALUT-2026')
l.row('es-est-10','Estimate, Spain 10 years: the research council A1 post of level 24 after nine years (scipay:es-csic), assumed for a bioinformatician','38795.54','EUR a year','ES-CSIC-23201; ES-IBSALUT-2026')
P='ES-UPC-379'; l.src(P,"Universitat Politècnica de Catalunya, Bachelor's degree in Bioinformatics (UPC, UB, UAB, UPF)",'https://www.upc.edu/grau/fitxa_grau.php?id_estudi=379')
l.row('es-upc','Spain, degree in bioinformatics shared by four Barcelona universities, in English, 240 credits: places; cut-off mark 2026--2027; first-year subjects include algebra, calculus, programming, molecular biology, biochemistry','50; 10.704','places; points out of 14',P)
P='PT-GIMM-BI'; l.src(P,'GIMM -- Gulbenkian Institute for Molecular Medicine, call for a research grant in biomedical data science','https://gimm.pt/jobs/bolsa-de-investigacao-6/')
l.row('pt-gimm',"Portugal, research institute in Lisbon, research grant from February 2026, 12 months, renewable: master's in bioinformatics, computational biology, biomedical engineering or data science; the holder has to be able to enrol in a doctorate",'1309.64','EUR a month',P)
for pt,v,t in (('0','1499.15','first position; the health institute names bioinformatics among the duties of such a post (scipay:pt-insa)'),('2-3','1499.15','first position kept'),('5','1499.15','first position kept'),('10','1762.31','second position')):
    l.row('pt-est-'+pt,f'Estimate, Portugal {pt.replace("-","--")} years: técnico superior of the public service (scipay:pt-ts), {t}',v,'EUR a month','DGAEP-SRAP')
l.row('br-embrapa',"Brazil, Embrapa, competition of December 2024, researcher in advanced biology, a speciality that names bioinformatics and artificial intelligence applied to biology; master's in bioinformatics or a neighbouring subject",'12814.61','BRL a month','BR-EMBRAPA-ED24')
for pt,v,s in (('2-3','13436.71','A-IV'),('5','14089.01','B-I'),('10','16500.83','B-VI')):
    l.row('br-est-'+pt,f'Estimate, Brazil {pt.replace("-","--")} years: the same entry pay, 13 payments, grown as the graduate pay of public biomedical research (scipay:br-tecbio), step {s} over step A-I',v,'BRL a month','BR-EMBRAPA-ED24; MGI-T91')
for pt,v in (('0','2785700'),('2-3','2873500; 2964000'),('5','3089300'),('10','3390500; 3533900')):
    l.row('id-est-'+pt,f'Estimate, Indonesia {pt.replace("-","--")} years: no pay of the job published; civil-service basic pay of a degree entrant (scipay:id-pns3), assumed',v,'IDR a month','ID-BKN-PP5')
for pt,v in (('0','7010'),('2-3','7740; 8105'),('5','8835'),('10','10660')):
    l.row('sa-est-'+pt,f'Estimate, Saudi Arabia {pt.replace("-","--")} years: no published pay found; general civil-service scale, grade 7 (scipay:sa-g7), assumed',v,'SAR a month','SA-PSAU-GEN')
P='US-NYC-46805'; l.src(P,'City of New York Jobs, Junior Bioinformatics Scientist, Bureau of the Public Health Laboratory, 25 August 2026','https://cityjobs.nyc.gov/job/junior-bioinformatics-scientist-bureau-of-the-public-health-laboratory-in-manhattan-jid-46805')
l.row('us-nyc-jr',"United States, New York City public health laboratory, junior bioinformatics scientist, 2026: assists with sequencing data, tools to identify germs, track outbreaks and map drug resistance, waste water among the samples; dashboards for epidemiologists and microbiologists; written protocols; preferred: Linux, R, Python, C or Java, SQL, a master's or doctorate in biological sciences or genomics; up to two days a week from home depending on the post",'87743; 99927','USD a year',P)
P2='US-NYC-47006'; l.src(P2,'City of New York Jobs, Bioinformatics Scientist, Bureau of the Public Health Laboratory, 16 November 2026','https://cityjobs.nyc.gov/job/bioinformatics-scientist-bureau-of-the-public-health-laboratory-in-manhattan-jid-47006')
l.row('us-nyc','United States, same laboratory, bioinformatics scientist: the same work done in full responsibility, one or two staff supervised, the agency represented at meetings','98159; 112883','USD a year',P2)
P3='US-WA-DOH8851'; l.src(P3,'State of Washington, Department of Health, Bioinformatics Supervisor, Public Health Laboratories, DOH8851, February 2026','https://www.governmentjobs.com/careers/washington/jobs/newprint/5250485')
l.row('us-wa','United States, Washington State public health laboratories, bioinformatics supervisor: leads a team of senior specialists; hiring, planning, budgets, contracts, equipment; design and validation of the pipelines; quality; full time on site','117079; 157399','USD a year',P3)
l.row('us-est-0','Estimate, United States 0 years: low, 10th percentile of biological scientists, all other (scipay:us-191029); high, bottom of the junior post in New York (binf:us-nyc-jr)','60430; 87743','USD a year','US-MNM; '+P)
l.row('us-est-2-3','Estimate, United States 2--3 years: low, a quarter of the way from the 10th percentile to the median; high, bottom of the full post in New York (binf:us-nyc)','70052; 98159','USD a year','US-MNM; '+P2)
l.row('us-est-5','Estimate, United States 5 years: low, half way from the 10th percentile to the median; high, top of the full post in New York (binf:us-nyc)','79675; 112883','USD a year','US-MNM; '+P2)
l.row('us-est-10','Estimate, United States 10 years: low, median of the group; high, bottom of the supervisor post in Washington State (binf:us-wa)','98920; 117079','USD a year','US-MNM; '+P3)
P='UK-GGC-244800'; l.src(P,'NHS Scotland, NHS Greater Glasgow and Clyde, Bioinformatician -- Laboratory Genetics, 244800, April 2026','https://apply.jobs.scot.nhs.uk/Job/JobDetail?JobId=255198')
l.row('uk-ggc',"United Kingdom, Glasgow hospital genetics laboratory: develop, maintain and validate the pipelines for sequencing data; turn genomic and statistical data into annotated outputs for the clinical report; quality standards, accreditation, data governance; advice to scientists and clinicians; quality and version control; training of others; master's in bioinformatics or human genetics; programming in Python, C++ or Java; 36 hours",'52845; 61466; 36','GBP a year; hours',P)
P='UK-RDUH-12990'; l.src(P,'NHS Jobs, Royal Devon University Healthcare, Clinical Scientist (Bioinformatics), 185-780-12990, 16 April 2026','https://www.jobs.nhs.uk/candidate/jobadvert/C0023-26-0500')
l.row('uk-devon','United Kingdom, Exeter genomic laboratory, clinical scientist in bioinformatics, band 7: rapid whole-genome service, cloud infrastructure, pipelines made in house; 37.5 hours a week, weekends included; permanent','49387; 56515; 37.5','GBP a year; hours',P)
P='UK-GLAS-182994'; l.src(P,'University of Glasgow, Bioinformatician, reference 182994, September 2025','https://www.jobs.gla.ac.uk/job/bioinformatician-1')
l.row('uk-glas','United Kingdom, University of Glasgow, bioinformatician in research on Huntington disease, September 2025: grade 6 33,951 to 37,694, grade 7 41,064 to 46,049; honours degree; at the higher grade takes the lead in collaborations, meetings and the training of students','33951--37694; 41064--46049','GBP a year',P)
P='UK-PROSPECTS-CSG'; l.src(P,'Prospects (Jisc), job profile: Clinical scientist, genomics','https://www.prospects.ac.uk/job-profiles/clinical-scientist-genomics')
l.row('uk-stp','United Kingdom, scientist training programme, clinical bioinformatics (genomics) among its specialities: three years, full time, paid, with a part-time master\'s; then registration as a clinical scientist (HCPC); trainee at band 6, qualified band 7; principal and consultant posts from band 8a to band 9','3; 6; 7','years; bands',P)
l.row('uk-pay','United Kingdom, health service in England, April 2026: band 6 under 2 years; 2--5 years; band 7 2--5 years; 5 years and more; the trainee is assumed to reach band 7 after three years','39959; 42170; 51932; 56515','GBP a year','NHS-HC-AFC')
P='FR-LYON-BI'; l.src(P,'Université Claude Bernard Lyon 1, master Bioinfo@Lyon, Candidatures','https://www.bioinfo-lyon.fr/candidatures/')
l.row('fr-lyon',"France, Lyon 1, master's in bioinformatics: open to bachelor's in life sciences, or in mathematics or computing; national platform Mon Master; choice on the file, then an interview",'rule','text',P)
l.save()
H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')
R=[]
def c(cc,rows,note):
    for i,(pt,lo,hi,pe,n,y,k,led,me) in enumerate(rows): R.append([cc,pt,lo,hi,pe,n,y,k,'base',led,note if i==0 else '',me])
b='scipay:fr-ie scipay:fr-ir binf:fr-inrae-req'
c('fr',[('0',1944.5,2289.09,'month',12,2026,'S',b,''),('2-3',2047.88,2550.0,'month',12,2026,'S',b,''),('5',2200.48,2682.92,'month',12,2026,'S',b,''),('10',2648.46,3372.11,'month',12,2026,'S',b,'')],'Public research bodies, study engineer (low) and research engineer (high), index pay without bonuses.')
b='binf:nl-umc10 binf:nl-rumc-pay'
c('nl',[('0',3724,3724,'month',12,2026,'A',b,''),('2-3',4077,4285,'month',12,2026,'A',b,''),('5',4642,4642,'month',12,2026,'A',b,''),('10',5507,5507,'month',12,2026,'A',b,'')],'University hospitals, scale 10, one step a year; holiday allowance and year-end payment excluded.')
c('es',[('0',26234.84,33571.8,'year','',2026,'S','binf:es-vigo binf:es-madrid',''),('2-3',26234.84,33571.8,'year','',2026,'E','binf:es-est-2-3','entry range kept'),('5',33571.8,37382.34,'year','',2026,'E','binf:es-est-5 scipay:es-csic','best paid foundation post (low), research council after three years (high)'),('10',38795.54,38795.54,'year','',2026,'E','binf:es-est-10 scipay:es-csic','research council post assumed')],'Advertised posts of public hospital research foundations, then the scale of the national research council.')
c('pt',[(p,v,v,'month',14,2026,'E',f'binf:pt-est-{p} scipay:pt-ts occth:pt-14',m) for p,v,m in (('0',1499.15,'public graduate post assumed'),('2-3',1499.15,'first position'),('5',1499.15,'first position'),('10',1762.31,'second position'))],'Public service, técnico superior, first then second position; 14 payments.')
c('br',[('0',12814.61,12814.61,'month',13,2024,'S','binf:br-embrapa occth:br-13','')]+[(p,v,v,'month',13,2024,'E',f'binf:br-est-{p} binf:br-embrapa occth:br-13','entry pay grown as the public biomedical research scale') for p,v in (('2-3',13436.71),('5',14089.01),('10',16500.83))],"Federal agricultural research, researcher in advanced biology, bioinformatics included, with a master's; 13 payments.")
b='scipay:in-icmrb scipay:in-l10 occth:in-incr'
c('in',[('0',56100,56100,'month',12,2026,'S',b,''),('2-3',59500,61300,'month',12,2026,'S',b,''),('5',65000,65000,'month',12,2026,'S',b,''),('10',75400,75400,'month',12,2026,'S',b,'')],'Medical research council, scientist B, bioinformatics among the subjects, pay level 10, basic pay without allowances.')
c('id',[(p,a,z,'month',12,2024,'E',f'binf:id-est-{p} scipay:id-pns3','graduate civil servant assumed') for p,a,z in (('0',2785700,2785700),('2-3',2873500,2964000),('5',3089300,3089300),('10',3390500,3533900))],'No published pay found: civil-service basic pay of a graduate, without allowances.')
c('sa',[(p,a,z,'month',12,2024,'E',f'binf:sa-est-{p}','grade 7 of the general scale assumed for a science graduate') for p,a,z in (('0',7010,7010),('2-3',7740,8105),('5',8835,8835),('10',10660,10660))],'No published pay found: general civil-service scale, grade 7, basic pay.')
c('us',[(p,a,z,'year','',2026,'E',f'binf:us-est-{p} scipay:us-191029',m) for p,a,z,m in (('0',60430,87743,'10th percentile of the group (low), junior public post (high)'),('2-3',70052,98159,'between the 10th percentile and the median (low), public post (high)'),('5',79675,112883,'between the 10th percentile and the median (low), top of the public post (high)'),('10',98920,117079,'median (low), supervisor post (high)'))],'Biological scientists outside the named specialities (low) and bioinformatics posts of two public health laboratories (high).')
c('uk',[(p,v,v,'year','',2026,'S','binf:uk-pay binf:uk-stp','') for p,v in (('0',39959),('2-3',42170),('5',51932),('10',56515))],'Health service in England: trainee at band 6 for three years, then clinical scientist at band 7.')
with open(ROOT+f'data/pay/{S}.csv','w',newline='') as g:
    w=csv.writer(g,lineterminator='\n'); w.writerow(H); w.writerows(R)
