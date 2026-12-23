import sys,csv,os; sys.path.insert(0,'/tmp/claude-1000/s/466890632937/scratchpad/book8/sh')
from led import *
S='biotechnologist'; f=ROOT+f'sources/ledger/{S}.md'
if not os.path.exists(f):
    open(f,'w').write("""# Ledger --- biotechnologist (prefix `biot`), Book 8, no. 17, written 2026-12-22

Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), study-science-degrees.md (`scideg`),
industrial-pharmacist.md (`indph`), laboratory-technician.md (`ltec`).
Codes (not printed): O*NET-SOC 19-1029 (group), 19-4021 for the bench posts; ISCO-08 2131; SOC 2020 2112.

## Sources

| key | source | URL |
|---|---|---|
| UK-NCS-BIOTEC | National Careers Service (England), Biotechnologist | https://nationalcareers.service.gov.uk/job-profiles/biotechnologist |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
""")
l=L(S,'biot'); P='UK-NCS-BIOTEC'
l.row('uk-ncs-day','United Kingdom, biotechnologist, tasks by speciality. Environment: clean polluted land and water with micro-organisms and plants, biodiesel, biodegradable plastics. Industry: clone and create enzymes for food and drink, improve animal feed, modify crops against pests. Medicine: study genetics, antibodies, viruses; therapies and vaccines; medicines made by cell culture and genetic modification','list','text',P)
l.row('uk-ncs','United Kingdom, same page: starter 27,000, experienced 57,000 a year; 37 to 40 hours a week, evenings, weekends and bank holidays on shifts','27000; 57000; 37--40','GBP a year; hours',P)
l.row('uk-ncs-route','United Kingdom, same page: degree in biotechnology, bioscience, microbiology, biochemistry, food science, chemistry or chemical engineering; 2 or 3 A levels with biology or chemistry; or an apprenticeship at level 3, 5 or 6, 3 to 5 years; or a start as laboratory technician with training on the job; a postgraduate qualification for research','3--5','years',P)
l.row('uk-ncs-lead','United Kingdom, same page: with experience project or departmental management, science communication, quality assurance, bioinformatics, consultancy, biotechnology policy and ethics','list','text',P)
P='UK-PROSPECTS-BIOTEC'
l.row('uk-pros','United Kingdom, biotechnologist: works in medicine, chemicals and materials, environment, food and agriculture, biofuels; experiments with live organisms or biomolecular processes, analysis, reports, equipment, safety and quality rules; examples: diagnostic tools, disease-resistant oysters and vaccines for farmed fish, enzymes for flavour in food and drink or for stains at low temperature, chemicals from biomass; job titles vary: research assistant, genomic technologist, flow technologist, bioprocessing engineer','list','text',P)
l.row('uk-pros-pay',"United Kingdom, same page: graduates typically start on 27,000 to 30,000; senior scientists with a few years' experience 45,000 to 62,500; higher in large companies, above all at senior level",'27000--30000; 45000--62500','GBP a year',P)
l.row('uk-pros-cond','United Kingdom, same page: 35 to 40 hours a week; shifts, nights and weekends for experiments that need continuous monitoring; sterile conditions, coat and safety glasses; experiments usually done alone, results shared with the supervisor and colleagues; at times a short deadline; posts above all in London, Oxford and Cambridge, and in Scotland','35--40','hours a week',P)
l.row('uk-pros-route','United Kingdom, same page: degree at upper second class or above as a rule; a master\'s or doctorate for some employers, the doctorate particularly important for research; graduate schemes of one to three years; laboratory experience and an industrial placement year help','1--3','years',P)
l.row('uk-pros-skill','United Kingdom, same page: patience, methodical and meticulous work, hand-eye coordination, planning to a deadline, statistical and technical data, creativity; commercial awareness looked on favourably','list','text',P)
l.row('uk-pros-lead','United Kingdom, same page: senior scientist, then supervision or management; a change of company may be needed; freelance or advisory work; business development, production, regulation, patent attorney, scientific writing, quality management, sales','list','text',P)
P='FR-CIDJ-BIOT'; l.src(P,'CIDJ (French youth information centre), Ingénieur en biotechnologie, 10 February 2026','https://www.cidj.com/s-orienter/metiers/ingenieur-ingenieur-en-biotechnologie')
l.row('fr-ing','France, biotechnology engineer: design and production of products with living systems (microbes, yeasts, viruses, biomolecules) or by fermentation; health, food, environment (waste water, farm waste), cosmetics from micro-algae, green chemistry; posts from research to tests, industrial deployment and support to production and sales; titles: study, patent, production, validation or certification engineer, regulatory affairs, product marketing, consultant','list','text',P)
l.row('fr-ing-pay','France, same page: young graduate, gross a year','35000; 50000','EUR a year',P)
l.row('fr-ing-route','France, same page: five years of higher education in biology, microbiology, chemistry, pharmacology or process engineering with biotechnology as a speciality; master\'s, or engineering schools named (CentraleSupélec, Sup\'Biotech, Grenoble INP, Bordeaux INP--ENSTBB); modelling, data analysis, project management; later project head, production or quality manager, research director, product manager','5','years of higher education',P)
P='FR-CIDJ-BIOPROD'; l.src(P,'CIDJ, Technicien / Technicienne de bioproduction','https://www.cidj.com/s-orienter/metiers/technicien-technicienne-de-bioproduction')
l.row('fr-tech','France, bioproduction technician: cleaning, maintenance and settings of the equipment; check of raw materials; preparation of the culture media, exact settings of the bioreactor, continuous watch on the reaction for any anomaly; every step recorded; protocols adapted when something fails; sterile, controlled environment; team work, sometimes in rotating hours, the process being watched 24 hours a day','24','hours a day',P)
l.row('fr-tech-route','France, same page: vocational baccalauréat, two-year BTS (biotechnology in research and production, process operation, chemistry), three-year BUT in biological engineering or chemistry, or professional licence in bio-industries; later quality control or research and development','0; 2; 3','years after the baccalauréat',P)
G='MP-FR-LS'
l.row('fr-g','France, a recruiter\'s pay guide 2026, life sciences: production technicians in medicines 25,000--30,000 at 0--2 years, 38,000--42,000 at 10--15 years and more; research and development technicians 28,000--32,000 and 45,000--50,000; the guide names the bioproduction technician among the posts hard to fill','25000--30000; 38000--42000; 28000--32000; 45000--50000','EUR a year',G)
l.row('fr-g-ing','France, same guide, production engineer, all industries: 2--5 years 40,000--48,000; 5--10 years 48,000--55,000; 10--15 years and more 55,000--62,000','40000--48000; 48000--55000; 55000--62000','EUR a year',G)
for pt,v in (('2-3','40000; 48000'),('5','48000; 55000'),('10','55000; 62000')):
    l.row('fr-est-'+pt,f'Estimate, France {pt.replace("-","--")} years: the recruiter\'s band for a production engineer of any industry (biot:fr-g-ing), assumed for a biotechnology engineer',v,'EUR a year',G)
P='NL-WUR-RT'
l.row('nl-wur',"Netherlands, Wageningen, bioprocess engineering group, research technician of the molecular biology laboratories, vacancy closing 31 December 2026: micro-organisms, micro-algae and animal cells for sustainable processes; cell sorters, PCR, liquid-handling robots; written procedures; training of doctoral students; hbo diploma, or mbo with experience, in biotechnology or molecular biology, and two years of practice; English at level C1",'2','years of practice',P)
P='NL-LST'; l.src(P,'TU Delft and Leiden University, brochure Bachelor Life Science and Technology, September 2026','https://filelist.tudelft.nl/TUDelft/Onderwijs/Opleidingen/Bachelor/01._Brochures/2026_LST_DEF_web.pdf')
l.row('nl-lst','Netherlands, bachelor Life Science and Technology (Delft and Leiden together): no limit on places; physics, chemistry and mathematics B required; courses in thermodynamics of bioprocesses, gene technology, microbial physiology, modelling of bioprocesses, biocatalysis, design of sustainable biotechnological processes','3','years',P)
P='ES-CLM-BIOT'; l.src(P,'Junta de Castilla-La Mancha, Técnico Superior en Fabricación de Productos Farmacéuticos, Biotecnológicos y Afines','https://educacion.castillalamancha.es/fp/que-estudiar/tecnico-superior-en-fabricacion-de-productos-farmaceuticos-biotecnologicos-y-afines')
l.row('es-fp','Spain, higher vocational title in the manufacture of pharmaceutical and biotechnological products: 2,000 hours in two school years; entry with the Bachillerato among others; leads to team head in extraction and purification, team head in a clean room, supervisor of a biotechnology area','2000; 2','hours; years',P)
Q='ES-QUIM-2026'
for pt,v,t in (('0','29856.97; 34935.76','group 5 to group 6, the group of a middle-level degree (indph:es-groups)'),('2-3','34935.76','group 6'),('5','34935.76','group 6 kept'),('10','42450.95','group 7, a move up after long experience assumed')):
    l.row('es-est-'+pt,f'Estimate, Spain {pt.replace("-","--")} years: guaranteed pay of the chemical agreement, which covers medicines (scipay:es-quim), {t}',v,'EUR a year',Q)
for pt,v,t in (('0','1120','level V, trainee specialist technician'),('2-3','1120; 1402','from level V to level IV'),('5','1402','level IV, specialist technician'),('10','1402; 1889','from level IV to head of department')):
    l.row('pt-est-'+pt,f'Estimate, Portugal {pt.replace("-","--")} years: minimum pay of the pharmaceutical agreement (indph:pt-apifarma), {t}, assumed for a biotechnologist in industry',v,'EUR a month','PT-BTE43-2024')
l.row('br-embrapa',"Brazil, Embrapa, competition of December 2024, researcher in advanced biology: master's in biotechnology among the degrees accepted; bioprocesses, synthetic biology and gene editing in the speciality",'12814.61','BRL a month','BR-EMBRAPA-ED24')
for pt,v,s in (('2-3','13436.71','A-IV'),('5','14089.01','B-I'),('10','16500.83','B-VI')):
    l.row('br-est-'+pt,f'Estimate, Brazil {pt.replace("-","--")} years: the same entry pay, 13 payments, grown as the graduate pay of public biomedical research (scipay:br-tecbio), step {s} over step A-I',v,'BRL a month','BR-EMBRAPA-ED24; MGI-T91')
P='IN-NIAB-3-26'; l.src(P,'BRIC--National Institute of Animal Biotechnology (Hyderabad), advertisement 3/2026','https://www.niab.org.in/Notifications/Advt_3_2026/Notifications_3_2026.pdf')
l.row('in-niab',"India, national institute of animal biotechnology, vaccine testing facility, 2026: junior technical officer, four-year bachelor's or master's in life sciences, up to 48,100 a month, 35 years old at most; senior technical officer, the same with two years of experience in testing biological products, up to 54,600, 40 at most; cultures of viruses and bacteria, DNA and RNA work",'48100; 54600','INR a month',P)
l.row('in-est-5','Estimate, India 5 years: the senior technical officer\'s pay kept (biot:in-niab)','54600','INR a month',P)
l.row('in-est-10','Estimate, India 10 years: scientist B of the medical research council, biotechnology among the subjects, sixth cell of pay level 10 (scipay:in-icmrb, scipay:in-l10), a move to a scientist\'s post after five years assumed','65000','INR a month','IN-7CPC-RULES')
for pt,v in (('0','2785700'),('2-3','2873500; 2964000'),('5','3089300'),('10','3390500; 3533900')):
    l.row('id-est-'+pt,f'Estimate, Indonesia {pt.replace("-","--")} years: no pay of the job published; civil-service basic pay of a degree entrant (scipay:id-pns3), assumed',v,'IDR a month','ID-BKN-PP5')
for pt,v in (('0','7010'),('2-3','7740; 8105'),('5','8835'),('10','10660')):
    l.row('sa-est-'+pt,f'Estimate, Saudi Arabia {pt.replace("-","--")} years: no published pay found; general civil-service scale, grade 7 (scipay:sa-g7), assumed',v,'SAR a month','SA-PSAU-GEN')
for pt,v,t in (('0','57510','median of the biological technicians (scipay:us-194021), where many graduates start'),('2-3','60430; 70052','biological scientists, all other (scipay:us-191029): 10th percentile, to a quarter of the way to the median'),('5','79675','same group: half way from the 10th percentile to the median'),('10','98920','same group: median')):
    l.row('us-est-'+pt,f'Estimate, United States {pt.replace("-","--")} years: {t}',v,'USD a year','US-MNM')
l.row('uk-est-2-3','Estimate, UK 2--3 years: half way between the graduate band and the senior band (biot:uk-pros-pay)','36000; 46250','GBP a year','UK-PROSPECTS-BIOTEC')
l.row('uk-est-10','Estimate, UK 10 years: low, experienced pay of the careers service (biot:uk-ncs); high, top of the senior band (biot:uk-pros-pay)','57000; 62500','GBP a year','UK-NCS-BIOTEC; UK-PROSPECTS-BIOTEC')
l.save()
H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','); R=[]
def c(cc,rows,note):
    for i,(pt,lo,hi,pe,n,y,k,led,me) in enumerate(rows): R.append([cc,pt,lo,hi,pe,n,y,k,'base',led,note if i==0 else '',me])
c('fr',[('0',35000,50000,'year','',2026,'G','biot:fr-ing-pay','')]+[(p,a,z,'year','',2026,'E',f'biot:fr-est-{p} biot:fr-g-ing','production engineer of any industry assumed') for p,a,z in (('2-3',40000,48000),('5',48000,55000),('10',55000,62000))],"Youth information service, young engineer; then a recruiter's bands for production engineers.")
b='biot:nl-wur scipay:nl-wur-rt scipay:nl-univ'
c('nl',[(p,a,z,'month',12,2026,'A',b,'') for p,a,z in (('0',3873,3873),('2-3',4251,4422),('5',4763,4763),('10',5264,5264))],'University, technician of a bioprocess group, scale 9, one step a year to the top; holiday allowance and year-end payment excluded.')
c('es',[(p,a,z,'year','',2026,'E',f'biot:es-est-{p} scipay:es-quim',m) for p,a,z,m in (('0',29856.97,34935.76,'groups 5 to 6 assumed'),('2-3',34935.76,34935.76,'group 6 assumed'),('5',34935.76,34935.76,'group 6 assumed'),('10',42450.95,42450.95,'group 7 assumed'))],'Chemical agreement, which covers the manufacture of medicines, guaranteed minimum pay.')
c('pt',[(p,a,z,'month',14,2024,'E',f'biot:pt-est-{p} indph:pt-apifarma occth:pt-14',m) for p,a,z,m in (('0',1120,1120,'level V assumed'),('2-3',1120,1402,'level V to level IV assumed'),('5',1402,1402,'level IV assumed'),('10',1402,1889,'level IV to head of department assumed'))],'Pharmaceutical agreement, minimum pay; 14 payments.')
c('br',[('0',12814.61,12814.61,'month',13,2024,'S','biot:br-embrapa occth:br-13','')]+[(p,v,v,'month',13,2024,'E',f'biot:br-est-{p} biot:br-embrapa occth:br-13','entry pay grown as the public biomedical research scale') for p,v in (('2-3',13436.71),('5',14089.01),('10',16500.83))],"Federal agricultural research, researcher in advanced biology with a master's; 13 payments.")
c('in',[('0',48100,48100,'month',12,2026,'S','biot:in-niab',''),('2-3',54600,54600,'month',12,2026,'S','biot:in-niab',''),('5',54600,54600,'month',12,2026,'E','biot:in-est-5','senior technical officer kept'),('10',65000,65000,'month',12,2026,'E','biot:in-est-10 scipay:in-l10','move to a scientist post assumed')],'National institute of animal biotechnology, junior then senior technical officer, all-in pay.')
c('id',[(p,a,z,'month',12,2024,'E',f'biot:id-est-{p} scipay:id-pns3','graduate civil servant assumed') for p,a,z in (('0',2785700,2785700),('2-3',2873500,2964000),('5',3089300,3089300),('10',3390500,3533900))],'No published pay found: civil-service basic pay of a graduate, without allowances.')
c('sa',[(p,a,z,'month',12,2024,'E',f'biot:sa-est-{p}','grade 7 of the general scale assumed for a science graduate') for p,a,z in (('0',7010,7010),('2-3',7740,8105),('5',8835,8835),('10',10660,10660))],'No published pay found: general civil-service scale, grade 7, basic pay.')
c('us',[(p,a,z,'year','',2025,'E',f'biot:us-est-{p} '+('scipay:us-194021' if p=='0' else 'scipay:us-191029'),m) for p,a,z,m in (('0',57510,57510,'median of the technicians'),('2-3',60430,70052,'lower percentiles of the scientists'),('5',79675,79675,'between the 10th percentile and the median'),('10',98920,98920,'median'))],'Median of the biological technicians at entry, then percentiles of the biological scientists.')
c('uk',[('0',27000,30000,'year','',2025,'G','biot:uk-pros-pay',''),('2-3',36000,46250,'year','',2025,'E','biot:uk-est-2-3','half way between two bands'),('5',45000,62500,'year','',2025,'G','biot:uk-pros-pay',''),('10',57000,62500,'year','',2026,'E','biot:uk-est-10','experienced pay (low), top of the senior band (high)')],'Graduate careers service: graduates, then senior scientists with a few years of experience.')
with open(ROOT+f'data/pay/{S}.csv','w',newline='') as g:
    w=csv.writer(g,lineterminator='\n'); w.writerow(H); w.writerows(R)
