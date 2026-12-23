# NOTE: UK rows were corrected afterwards by hand (healthcareers.nhs.uk is closed); the ledger and CSV are the masters, do not rerun.
import sys,csv,os; sys.path.insert(0,'/tmp/claude-1000/s/466890632937/scratchpad/book8/sh')
from led import *
S='epidemiologist'; f=ROOT+f'sources/ledger/{S}.md'
if not os.path.exists(f):
    open(f,'w').write("""# Ledger --- epidemiologist (prefix `epid`), Book 8, no. 18, written 2026-12-22

Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`),
biostatistician.md (`biostat`), medical-physicist (`medphys`), occupational-therapist (`occth`).
Codes (not printed): O*NET-SOC 19-1041.00; ISCO-08 2131 (or 2212 for physicians); SOC 2020 2119.

## Sources

| key | source | URL |
|---|---|---|
| UK-PROSPECTS-EPI | Prospects (Jisc), Epidemiologist | https://www.prospects.ac.uk/job-profiles/epidemiologist |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
""")
l=L(S,'epid'); P='UK-PROSPECTS-EPI'
l.row('uk-desc','United Kingdom, epidemiologist: patterns of illness in whole communities, not single patients; data from fieldwork, surveys or samples of healthy and affected people; in research often no collection of data, but statistical tools and models; analysis plans, reports, presentations, publications; work with government agencies and global partners; some posts in clinical settings','list','text',P)
l.row('uk-pay','United Kingdom, same page: entry posts such as information analyst in the health service or the health security agency at band 5; with experience band 6; advanced and senior posts bands 7 to 8a; specialists at consultant level about 99,532 to 139,000','5; 6; 7; 99532; 139000','band; GBP a year',P)
l.row('uk-cond','United Kingdom, same page: research posts typically 9 to 5, Monday to Friday; evenings or weekends possible in a clinical setting; office-based; independent work on projects; fieldwork at the place of an epidemic means periods overseas, sometimes in unpleasant and infectious settings; self-employment rare','9--5','hours of the day',P)
l.row('uk-route','United Kingdom, same page: usually a postgraduate degree (master\'s or doctorate) in epidemiology, public health or medical statistics, after a degree in biology, mathematics, medicine, statistics, nursing, biomedical science; doctorate usually the minimum for academic research; without the master\'s, a start as information analyst, then further study; the health service\'s scientist training programme for clinical posts','list','text',P)
l.row('uk-skill','United Kingdom, same page: large data sets such as health records; Stata, SAS, SPSS and R; explaining to specialists and to others; accuracy; independent work and teamwork with clinicians, data scientists and policymakers; changing deadlines, above all in emergencies; conflicting information','list','text',P)
l.row('uk-emp','United Kingdom, same page: employers are the health security agency (a large number), the public health bodies of Wales, Scotland and Northern Ireland, local authorities, universities, pharmaceutical companies, hospitals; fieldwork with international charities, the UN and the WHO','list','text',P)
P='ONET-1041'; l.src(P,'O*NET OnLine, 19-1041.00 Epidemiologists','https://www.onetonline.org/link/details/19-1041.00')
l.row('us-tasks','United States, epidemiologists, most important tasks: communicate findings to practitioners, policy makers and the public (88); oversee public health programmes (82); investigate diseases to find cause, risk factors, way of transmission (82); educate health workers and the public (81); monitor and report infectious disease to health agencies (81); plan and direct studies (80); expertise on study protocols, questionnaires and samples (78); write articles (74) and grant applications (71)','88; 82; 82; 81; 81; 80; 78; 74; 71','importance out of 100',P)
l.row('us-ctx','United States, share of workers: e-mail every day 95; indoors in a controlled climate every day 84; being exact extremely important 68; telephone every day 67; team work extremely important 56; constant contact with others 47; sitting continually or almost 37, more than half the time 47; more than 40 hours a week 53, 40 hours 47; strict deadlines every day 16, weekly 26, monthly 58; an error very serious 17, serious 28; speaking in public weekly 26, monthly 26','see quantity','% of workers',P)
l.row('us-edu','United States, education asked of new workers: master\'s 67; doctorate 11; training after the doctorate 22','67; 11; 22','% of respondents',P)
P='US-CDC-EIS'; l.src(P,'CDC, Epidemic Intelligence Service, Fellow Eligibility and Requirements; About','https://www.cdc.gov/eis/application/eligibility.html')
l.row('us-eis','United States, Epidemic Intelligence Service: two-year training on the job in applied epidemiology for health professionals; a master of public health is not enough, in most cases a doctoral degree is required (physicians, veterinarians, PhDs, others); assignments across the country; its officers investigate outbreaks in the field; 75 years of history, from smallpox to the measles outbreak of 2025','2; 75; 2025','years; year',P)
P='US-NYC-49184'; l.src(P,'City of New York Jobs, Substance Use Epidemiologist, Bureau of Alcohol and Drug Use','https://cityjobs.nyc.gov/job/substance-use-epidemiologist-bureau-of-alcohol-and-drug-use-in-queens-jid-49184')
l.row('us-nyc','United States, New York City health department, substance use epidemiologist: master\'s or doctorate; at least three years of analysing public health data in R, SAS or the like; supports investigations of outbreaks linked to drugs or alcohol','87743; 100904','USD a year',P)
P='US-NYC-49032'; l.src(P,'City of New York Jobs, Network Epidemiologist (tuberculosis)','https://cityjobs.nyc.gov/job/network-epidemiologist-in-nyc-all-boros-jid-49032')
l.row('us-nyc-tb','United States, New York City, network epidemiologist, tuberculosis: reviews cases in depth, assesses exposure in shared housing, takes part in deciding on contact investigations, analyses genomic and epidemiological data to detect outbreaks; open only to permanent staff of the title or people on the civil service list','73273; 84264','USD a year',P)
P='FR-SPF-DMI02'; l.src(P,"Santé publique France, Technicien d'études épidémiologiques, DMI-CDI-2026-02",'https://www.santepubliquefrance.fr/sites/default/files/2026-08/DMI-CDI-2026-02.pdf')
l.row('fr-tec','France, national public health agency, epidemiological studies technician, permanent, October 2026: receives the notification forms of diseases that must be reported (legionnaires\' disease, measles, meningococcal infection, diphtheria), checks and completes them, manages the databases, spots grouped cases and alerts the epidemiologist; two years of higher education, or the baccalauréat with experience of data','2','years after the baccalauréat',P)
l.row('fr-spf','France, same document: the agency watches the health of the population, prepares for and answers health threats and raises the alert; seat at Saint-Maurice near Paris, 16 regional offices, part of them overseas; pay by the scales of the health agencies (decree 2003-224), according to diploma and experience','16','regional offices',P)
P='NL-AT-363059'; l.src(P,'AcademicTransfer 363059, Junior onderzoeker infectieziektebestrijding, GGD Rotterdam-Rijnmond','https://www.academictransfer.com/en/jobs/363059/junior-onderzoeker-infectieziektebestrijding/')
l.row('nl-ggd','Netherlands, municipal health service of Rotterdam, junior researcher in infectious disease control: 3,824 to 5,624 a month for 36 hours (scale 10); a master\'s in medical, health or social sciences, finished or nearly; a study with midwives on whooping-cough vaccination in pregnancy; a team of epidemiologists, behavioural scientists and doctors','3824; 5624; 36','EUR a month; hours a week',P)
for pt,v,k in (('2-3','4151; 4315','two and three'),('5','4642','five'),('10','5460','ten')):
    l.row('nl-est-'+pt,f'Estimate, Netherlands {pt.replace("-","--")} years: {k} of the eleven steps from the bottom to the top of scale 10 (schn:nl-sgo10), equal steps assumed',v,'EUR a month','NL-AT-363059; NL-CAO-SGO-26')
P='EU-ECDC-FEL'; l.src(P,'ECDC, Fellowship Programme (EPIET/EUPHEM)','https://www.ecdc.europa.eu/en/epiet-euphem')
l.row('eu-epiet','European Union, fellowship of the disease prevention centre (EPIET for epidemiology, EUPHEM for the laboratory): two years at training sites in different places, then considered expert in applying the methods to communicable diseases','2','years',P)
P='BR-AGSUS-SAN'; l.src(P,'AgSUS, processo seletivo, Sanitarista, annexes, June 2026','https://agenciasus.org.br/shared-files/33582/')
l.row('br-san','Brazil, agency for the public health service, sanitarista for indigenous health, June 2026: degree in collective or public health, or any degree with a residency, a master\'s or doctorate in public health or epidemiology, or a specialisation; detection and check of unusual events and rumours, outbreak investigation, risk assessment, epidemiological reports; 40 hours a week','7060; 40','BRL a month; hours a week',P)
for pt,v,s in (('2-3','7402.73','A-IV'),('5','7762.10','B-I'),('10','9090.86','B-VI')):
    l.row('br-est-'+pt,f'Estimate, Brazil {pt.replace("-","--")} years: entry pay of the same post, 13 payments, grown as the graduate pay of public biomedical research (scipay:br-tecbio), step {s} over step A-I',v,'BRL a month','BR-AGSUS-SAN; MGI-T91')
P='ID-PERPRES54'; l.src(P,'Peraturan Presiden 54/2007, allowances of functional health posts','https://peraturan.bpk.go.id/Download/70768/PERPRES%20NO%2054%20TH%202007.pdf')
l.row('id-jf','Indonesia: epidemiolog kesehatan is one of the functional posts of the civil service in health; a civil servant working full time in it receives a monthly post allowance on top of basic pay (amounts in an annex not read)','rule','text',P)
for pt,v,t in (('0','2289.09','step 1'),('2-3','2417.09; 2550.00','steps 2 and 3'),('5','2682.92','step 4'),('10','3372.11','step 7')):
    l.row('fr-est-'+pt,f'Estimate, France {pt.replace("-","--")} years: the health agencies\' own scale was not obtained; research engineer of the public research bodies (scipay:fr-ir), {t}, assumed for a holder of a master\'s',v,'EUR a month','FR-JUR-103')
for pt,v,t in (('0','36675.74','no seniority'),('2-3','36675.74; 37382.34','without and with one seniority supplement'),('5','37382.34','one supplement'),('10','38795.54','three supplements')):
    l.row('es-est-'+pt,f'Estimate, Spain {pt.replace("-","--")} years: technical post of group A1 at a public research body (scipay:es-csic), {t}, assumed',v,'EUR a year','ES-CSIC-23201')
for pt,v in (('0','1499.15'),('2-3','1499.15'),('5','1499.15'),('10','1762.31')):
    l.row('pt-est-'+pt,f'Estimate, Portugal {pt.replace("-","--")} years: public service, técnico superior (scipay:pt-ts), the career of the national health institute\'s posts (scipay:pt-insa), assumed',v,'EUR a month','DGAEP-SRAP')
for pt,v in (('0','56100'),('2-3','59500; 61300'),('5','65000'),('10','75400')):
    l.row('in-est-'+pt,f'Estimate, India {pt.replace("-","--")} years: scientist B of the medical research council, pay level 10 (scipay:in-icmrb, scipay:in-l10), assumed for an epidemiologist who is not a doctor; basic pay',v,'INR a month','IN-7CPC-RULES')
for pt,v in (('0','7130'),('2-3','7950; 8360'),('5','9210'),('10','11480')):
    l.row('sa-est-'+pt,f'Estimate, Saudi Arabia {pt.replace("-","--")} years: no pay of the job published; scale of the health practitioners, specialist with a bachelor\'s (medphys:sa-health), assumed',v,'SAR a month','QU-HEALTH')
for pt,v,t in (('0','61270','10th percentile'),('2-3','67758','a quarter of the way from the 10th percentile to the median'),('5','74245','half way'),('10','87220','median')):
    l.row('us-est-'+pt,f'Estimate, United States {pt.replace("-","--")} years: epidemiologists (scipay:us-191041), {t}',v,'USD a year','US-MNM')
for pt,v,t in (('2-3','39959','band 6, under two years'),('5','42170; 51932','band 6 after two years (low), band 7 after two years (high)'),('10','56515','band 7, five years and more')):
    l.row('uk-est-'+pt,f'Estimate, UK {pt.replace("-","--")} years: {t} (binf:uk-pay); bands of epid:uk-pay, dates of the moves assumed',v,'GBP a year','NHS-HC-AFC')
l.save()
H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','); R=[]
def c(cc,rows,note):
    for i,(pt,lo,hi,pe,n,y,k,led,me) in enumerate(rows): R.append([cc,pt,lo,hi,pe,n,y,k,'base',led,note if i==0 else '',me])
Ps=('0','2-3','5','10')
def e(cc,vals,pe,n,y,led,me): return [(p,a,z,pe,n,y,'E',f'epid:{cc}-est-{p} {led}',me) for p,(a,z) in zip(Ps,vals)]
c('fr',e('fr',((2289.09,)*2,(2417.09,2550),(2682.92,)*2,(3372.11,)*2),'month',12,2026,'scipay:fr-ir','research engineer assumed'),'Public research bodies, research engineer, index pay without bonuses.')
c('nl',[('0',3824,3824,'month',12,2026,'A','epid:nl-ggd schn:nl-sgo10','')]+[(p,a,z,'month',12,2026,'E',f'epid:nl-est-{p} epid:nl-ggd schn:nl-sgo10','equal steps to the top of the scale assumed') for p,a,z in (('2-3',4151,4315),('5',4642,4642),('10',5460,5460))],'Municipal health service, junior researcher, scale 10; individual budget excluded.')
c('es',e('es',((36675.74,)*2,(36675.74,37382.34),(37382.34,)*2,(38795.54,)*2),'year','',2026,'scipay:es-csic','group A1 post of a public research body assumed'),'Public research body, group A1 post, with seniority.')
c('pt',e('pt',((1499.15,)*2,(1499.15,)*2,(1499.15,)*2,(1762.31,)*2),'month',14,2026,'scipay:pt-ts occth:pt-14','public graduate career assumed'),'Public service, técnico superior; 14 payments.')
c('br',[('0',7060,7060,'month',13,2026,'S','epid:br-san occth:br-13','')]+[(p,v,v,'month',13,2026,'E',f'epid:br-est-{p} epid:br-san occth:br-13','entry pay grown as the public biomedical research scale') for p,v in (('2-3',7402.73),('5',7762.10),('10',9090.86))],'Agency of the public health service, public health specialist (sanitarista), 40 hours; 13 payments.')
c('in',e('in',((56100,)*2,(59500,61300),(65000,)*2,(75400,)*2),'month',12,2026,'scipay:in-icmrb scipay:in-l10','scientist B assumed'),'Medical research council, scientist B, basic pay.')
c('id',[(p,a,z,'month',12,2024,'S','epid:id-jf scipay:id-pns3','') for p,a,z in (('0',2785700,2785700),('2-3',2873500,2964000),('5',3089300,3089300),('10',3390500,3533900))],'Civil service, health epidemiologist, basic pay of a graduate; post allowance not included.')
c('sa',e('sa',((7130,)*2,(7950,8360),(9210,)*2,(11480,)*2),'month',12,2024,'medphys:sa-health','health specialist assumed'),'Government scale of the health practitioners, specialist with a bachelor\'s.')
c('us',e('us',((61270,)*2,(67758,)*2,(74245,)*2,(87220,)*2),'year','',2025,'scipay:us-191041','percentiles by experience'),'Percentiles of all epidemiologists, matched to experience.')
c('uk',[('0',32073,32073,'year','',2026,'S','epid:uk-pay occth:uk-b5','')]+[(p,a,z,'year','',2026,'E',f'epid:uk-est-{p} epid:uk-pay binf:uk-pay','dates of the band moves assumed') for p,a,z in (('2-3',39959,39959),('5',42170,51932),('10',56515,56515))],'Health service in England: information analyst at band 5, then bands 6 and 7.')
with open(ROOT+f'data/pay/{S}.csv','w',newline='') as g:
    w=csv.writer(g,lineterminator='\n'); w.writerow(H); w.writerows(R)
