import sys; sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book12b/scripts')
from mk import *
c=C('forensic-psychologist','forepsy','forensic psychologist',10,'Shared rows: `humbpay`, `humbsch`, `scideg`, `scipay`, `lawbpay:es-n24` (study-14b-pay.md), `neurop:us-wage` (one American figure for the smaller groups of psychologists), `occth:br-13`, `psycho:*` (career 1).')
B='https://prisonandprobationjobs.gov.uk/prison-service-roles/psychologist/'
c.src(('UK-PRO-FOR','Prospects, job profile, Forensic psychologist','https://www.prospects.ac.uk/job-profiles/forensic-psychologist'),
('UK-HMPPS-PSY','HM Prison and Probation Service, Prison Service roles, Psychologist, overview and pay',B),
('UK-HMPPS-LIFE','HM Prison and Probation Service, Life as a psychologist',B+'life-as-a-forensic-psychologist/'),
('UK-HMPPS-TRAIN','HM Prison and Probation Service, Psychologist training',B+'forensic-psychologist-training/'),
('UK-HMPPS-APPLY','HM Prison and Probation Service, How to apply',B+'how-to-apply/'),
('UK-HMPPS-CAREER','HM Prison and Probation Service, Psychologist career progression',B+'forensic-psychologist-career-progression/'),
('NL-NIFP-PJ','NIFP, Rapportage (algemeen)','https://www.nifp.nl/onderwerpen/pro-justitia-rapportage/rapportage-algemeen'),
('NL-NIFP-PBC','NIFP, Pieter Baan Centrum','https://www.nifp.nl/onderwerpen/pieter-baan-centrum'),
('NL-DJI-TA','Dienst Justitiële Inrichtingen, vacancy basispsycholoog, PI Ter Apel, 2026 (closed; text still shown)','https://magnet.me/nl-NL/vacature/1056664/basispsycholoog'),
('NL-DJI-ZW','Dienst Justitiële Inrichtingen, vacancy inrichtingspsycholoog, PI Zwolle, 2026 (closed; text still shown)','https://magnet.me/nl-NL/vacature/1046351/inrichtingspsycholoog-regiebehandelaar--gz-psycholoog-'),
('US-BOP-FLO','Federal Bureau of Prisons, vacancy 882795500, clinical psychologist, advanced care, Florence, Colorado, 2026','https://www.usajobs.gov/job/882795500'),
('US-BOP-COL','Federal Bureau of Prisons, vacancy 884962400, clinical psychologist, restrictive housing, Coleman, Florida, 2026','https://www.usajobs.gov/job/884962400'),
('US-BOP-STAFF','Federal Bureau of Prisons, vacancy 879866400, clinical psychologist, staff psychologist, 2026','https://www.usajobs.gov/job/879866400'),
('US-JJ-FAQ','John Jay College, New York, M.A. in Forensic Psychology, questions and answers','https://www.jjay.cuny.edu/fp-faqs'),
('US-ONET-NPW','O*NET OnLine, local wages, 19-3039.03 Clinical Neuropsychologists (figures of 19-3039, psychologists, all other)','https://www.onetonline.org/link/localwages/19-3039.03'),
('ES-BOE-IIPP','BOE-A-2025-23081, Cuerpo Superior de Técnicos de Instituciones Penitenciarias, 14 November 2025','https://www.boe.es/boe/dias/2025/11/14/pdfs/BOE-A-2025-23081.pdf'),
('ES-RD144','Real Decreto 144/2023, Reglamento de los Institutos de Medicina Legal y Ciencias Forenses','https://www.boe.es/buscar/pdf/2023/BOE-A-2023-5368-consolidado.pdf'),
('FR-JUR-PSYJ','Juristique, grille des psychologues du ministère de la Justice, 2026','https://www.juristique.org/salaires-fonction-publique-etat/salaires-01282'),
('FR-CSP-DOUAI','Ministère de la Justice, vacancy 2026-2462628, psychologue clinicien, Douai','https://choisirleservicepublic.gouv.fr/offre-emploi/2026-2462628/'),
('BR-UFC-PSI','Universidade Federal do Ceará, Projeto pedagógico do curso de graduação em Psicologia, 2023','https://psicologia.ufc.br/wp-content/uploads/2025/05/ppc-2025.pdf'),
('BR-LEI11416','Lei 11.416/2006, text brought up to date, Annex II with Lei 15.293/2025, amounts from July 2026','https://www2.camara.leg.br/legin/fed/lei/2006/lei-11416-15-dezembro-2006-548306-normaatualizada-pl.pdf'),
('BR-TJSP-EJUS','Tribunal de Justiça de São Paulo, Escola Judicial, supervision course Do caso ao laudo','https://www.tjsp.jus.br/Download/EJUS/Home/BannersEditais/Edital-do-caso-ao-laudo2.pdf'),
('IN-NFSU-FAQ','National Forensic Sciences University, Admission FAQ 2026-27','https://beta.nfsu.ac.in/data/pdfs/CSAS_Portal/NFSU_Admission_FAQ_2026-27.pdf'),
('IN-FSL-LD','Forensic Science Laboratory, Delhi, draft recruitment rules, Senior Scientific Officer (Lie Detection), March 2025','https://fsl.delhi.gov.in/sites/default/files/fsl/circulars-orders/rrs_sso_ld.pdf'),
('ID-UGM-FOR','Universitas Gadjah Mada, Indonesia Lacks Forensic Psychology Experts, 2019','https://ugm.ac.id/en/news/17634-indonesia-lacks-forensic-psychology-experts/'),
('ES-CAIB26','Government of the Balearic Islands, Retribucions del personal funcionari 2026','https://www.caib.es/sites/nominadelprofessorat/ca/d/retribucions_personal_funcionari_2026/'))
r=c.row
r('uk-tasks','Tasks: risk assessments from interviews, observation, case records, tests; understanding of offending behaviour; interventions with individuals and groups; risk of reoffending, violence, self-harm, suicide; release plans; reports and evidence for courts, parole boards, mental health tribunals; advice and training of staff; research; supervision of trainees','list','text','UK-PRO-FOR')
r('uk-pay','HMPPS starting pay, a year: trainee band 5; registered band 7; senior band 8; principal band 9; NHS trainee band 6; NHS qualified band 7','37417; 54148; 57398; 73513; 39959--48117; 49387--56515','GBP a year','UK-PRO-FOR')
r('uk-lond','HMPPS starting pay 2026 of a registered psychologist, band 7: inner London; outer London; national. Group worker, band 4: national','59366; 57580; 54148; 34440','GBP a year','UK-HMPPS-PSY')
r('uk-hours','HMPPS 37 hours from Monday to Friday, NHS 37.5; part time, job share possible','37; 37.5','hours a week','UK-PRO-FOR')
r('uk-route','Accredited psychology degree or conversion course; accredited master in forensic psychology; Stage 2 or a professional doctorate or a postgraduate diploma with supervised practice; Stage 2 usually two to four years in a suitable post; registration with the HCPC, protected title','2--4','years','UK-PRO-FOR')
r('uk-exp','Useful experience: assistant psychologist, secure mental health, drug services, homelessness, group worker in prison, mentoring young people, Victim Support, probation','list','text','UK-PRO-FOR')
r('uk-emp','Employers: HMPPS, Scottish Prison Service, NHS secure services, private secure hospitals, youth custody, police, local authorities, charities, universities; independent work: assessments, expert reports, training','list','text','UK-PRO-FOR')
r('uk-spec','Specialities: risk assessment, sexual or violent offending, personality disorder services, substance misuse, young people','list','text','UK-PRO-FOR')
r('uk-life','Adult prisons, young offender institutions, community with probation, headquarters designing programmes; assessments that help colleagues judge the risk of harm; research and advice','list','text','UK-HMPPS-LIFE')
r('uk-start','Many psychologists of the service start as group workers or facilitators and apply for a trainee post later; trainee applications open once a year; registration paid for','1','time a year','UK-HMPPS-PSY')
r('uk-train','Trainee: Stage 2 qualification of 2 to 4 years, paid by the service, a personal training plan and a senior psychologist who supervises','2--4','years','UK-HMPPS-TRAIN')
r('uk-apply','Trainee selection: online situational judgement test, behaviour-based assessment, online assessment centre; up to 5 months from application to first day; security, identity and employment checks; merit list for up to 12 months','5; 12','months','UK-HMPPS-APPLY')
r('uk-career','Senior psychologist: may need two years of registration; principal: at least two years of qualified experience, specialist; regional or theme lead; directorate lead','2','years','UK-HMPPS-CAREER')
r('nl-pj','Reports for the court: asked for by the judge or the public prosecutor, also by a lawyer; whether the suspect has a mental disorder or another problem of development, chance of repetition, need of treatment; ambulatory in the remand prison or clinical in an observation clinic in serious or complicated cases; family cases: divorce, children placed out of home; reporters are psychiatrists or psychologists with special training and an entry in the register NRGD; employed or independent; the institute comments on every report','list','text','NL-NIFP-PJ')
r('nl-youth','Reports in youth criminal cases concern people from the age of 12','12','years of age','NL-NIFP-PJ')
r('nl-pbc','Pieter Baan Centrum: psychiatric observation clinic for suspects at the order of a judge','list','text','NL-NIFP-PBC')
r('nl-tap','Ter Apel prison, psychologist: intake of prisoners who will be sent back to another country; panic about deportation, short intervention, extra supervision; analysis of the offence and risk assessment; salary a month for 36 hours','3496--5535','EUR a month','NL-DJI-TA')
r('nl-zwo','Zwolle prison: fixed caseload of prisoners; weekly meeting with psychiatrist, doctor, nurse; unexpected incidents, prisoners in isolation; rounds of the wing; a wing for women who offend repeatedly','25--30','prisoners','NL-DJI-ZW')
r('us-flo','Florence, Colorado, federal prison, GS 12 to 13: evaluations of mentally ill inmates with personality, cognitive and neuropsychological tests; care levels; suicide prevention; licence at doctoral level','91870--142022','USD a year','US-BOP-FLO')
r('us-col','Coleman, Florida, federal prison: inmates in restrictive housing; assessments, interventions, consultation with officers; reports for the courts; correctional responsibilities come before all others','89508--138370','USD a year','US-BOP-COL')
r('us-staff','Federal prisons, staff psychologist: reports for the courts in study and observation cases; reports on inmates with sudden bizarre behaviour, sleeplessness, suicidal thoughts; also help for staff','list','text','US-BOP-STAFF')
r('us-jj','New York, John Jay College, M.A. in forensic psychology: grade average of at least 3.0; 12 credits of psychology','3.0; 12','grade point average; credits','US-JJ-FAQ')
r('es-iipp','Spain, prison service, higher technicians, free access 2025: places in all; for psychologists 28 + 2 + 1; degree in psychology','56; 31','places','ES-BOE-IIPP')
r('es-uvfi','Spain, institutes of legal medicine: integrated assessment units with a forensic doctor, a psychologist and a social worker','list','text','ES-RD144')
r('fr-grid','France, ministry of justice, psychologist, normal class, index pay a month without bonuses: step 1 (1 year); 2 (1); 3 (2); 4 (2); 5 (2.5); 6 (3); 11 (last); upper class, last step','1944.50; 1993.73; 2047.88; 2146.33; 2274.33; 2446.62; 3337.65; 4066.22','EUR a month','FR-JUR-PSYJ')
r('fr-douai','France, youth justice, Douai: educational investigations ordered by a judge; interviews with the young person and the family, at the unit or at home; written reports that help the decision of the court','list','text','FR-CSP-DOUAI')
r('br-field','Brazil, university description of the field: expert in civil, criminal, labour and family courts; custody of children, adoption, contested wills; insanity; reports added to the file; prisoners who ask for semi-open prison or parole; hearings','list','text','BR-UFC-PSI')
r('br-sp','São Paulo, court of justice: psychologists and social workers of the courts for children, family, domestic violence, crimes against children; supervision course on the way from the case to the report, groups of 30','30','places','BR-TJSP-EJUS')
r('br-pju','Brazil, federal courts, analista judiciário, base pay a month from July 2026, class A steps 1; 3; 4; class B step 6; class C step 11; judicial allowance of 140 % on top; one step a year','6683.70; 7090.74; 7494.93; 7951.36; 9459.43; 140','BRL a month; %','BR-LEI11416')
r('br-puj2','The same with the allowance of 140 %, computed: x 2.4','16040.88; 17017.78; 17987.83; 19083.26; 22702.63','BRL a month','BR-LEI11416')
r('in-nfsu','India, M.Sc. Forensic Psychology, National Forensic Sciences University: two years; degree in psychology with 55 %; merit rank in the test CUET-PG','2; 55','years; %','IN-NFSU-FAQ')
r('in-fsl','Delhi, forensic science laboratory, lie detection: senior scientific officer level 10, master in psychology, clinical or forensic psychology or criminology, three years of experience; promotion from junior scientific officer, level 7, after five years, or senior scientific assistant, level 6; four posts (draft rules)','10; 3; 7; 5; 6; 4','levels; years; posts','IN-FSL-LD')
r('id-apsifor','Indonesia: association of forensic psychology with 300 members in 2019; terrorism, corruption, murder, abuse cases; no separate degree, certificate of competence; recommendations heard by judges','300','members','ID-UGM-FOR')
c.scale('fr',[1944.50,2047.88,2146.33,2446.62],12,'S','forepsy:fr-grid','Ministry of justice, psychologist, index pay without bonuses.')
c.scale('nl',[3496.31,(3854.80,4132.76),4636.63,5535.40],12,'S','scipay:nl-rijk forepsy:nl-tap','Prison service, scale 10 of central government, one step a year.')
for p,v in zip(PT,[34287.76,34287.76,34994.36,36407.56]): c.cell('es',p,v,ids='lawbpay:es-n24',note='Civil servant of group A1 on a post of level 24.' if p=='0' else '',method='pay of a civil servant of group A1 on a level-24 post in a region, with the three-year supplements, assumed for the prison service',src='ES-CAIB26')
pt_ts(c,'Civil service, degree post; the prison service recruits psychologists in it.')
for p,v in zip(PT,[16040.88,(17017.78,17987.83),19083.26,22702.63]):
    lo,hi=v if isinstance(v,tuple) else (v,v); c.cell('br',p,lo,hi,period='month',per=13,ids='forepsy:br-puj2 occth:br-13',note='Federal courts, analyst, with the judicial allowance.' if p=='0' else '',method='analyst of the federal courts, one step a year, assumed; courts of the states have tables of their own',src='BR-LEI11416')
c.scale('in',[35400,(37600,38700),44900,56100],12,'E','scipay:in-l6 scipay:in-l7 scipay:in-l10 forepsy:in-fsl','Forensic laboratory, lie detection, without allowances.','level 6, then level 7, then level 10 after five years there',src='IN-7CPC-RULES')
c.scale('id',[2903600,2995000,(3089300,3220000),3533900],12,'E','scipay:id-pns3b','Civil service, basic pay without allowances.','civil-service grade III/b, later III/c, entry with a professional degree',src='ID-PP42')
c.scale('sa',[8010,(8840,9255),10085,12160],12,'E','scipay:sa-g8','General civil-service scale, grade 8, basic pay.','grade 8 of the general scale assumed for a psychologist with a master',src='SA-PSAU-GEN')
c.us_bls('neurop:us-wage',54990,110840,'other psychologists','US-ONET-NPW','National wages of the smaller groups of psychologists together.')
for p,v in zip(PT,[54148,(54148,57398),57398,(57398,73513)]):
    lo,hi=v if isinstance(v,tuple) else (v,v); c.cell('uk',p,lo,hi,kind='S',ids='forepsy:uk-pay forepsy:uk-career',note='Prison service, starting pay of the band: registered, then senior, later principal.' if p=='0' else '')
c.write()
