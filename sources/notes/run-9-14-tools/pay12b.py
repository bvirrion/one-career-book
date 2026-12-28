"""Fixer 12B, 2026-12-24: pay rows by family (rulings H1, H2, H4, H11, H15). Run once."""
from fix12b import *
CC='National wages of clinical and counseling psychologists.'; OT='National wages of the smaller groups of psychologists together.'
V={'19-3033.00':('Clinical and Counseling Psychologists',[55170,73210,100580,135200]),'19-3034.00':('School Psychologists',[63070,77470,95990,120310]),
'19-3032.00':('Industrial-Organizational Psychologists',[79010,107310,193950,222280]),'19-3039.00':('Psychologists, All Other',[54990,68850,110840,147240]),
'21-1013.00':('Marriage and Family Therapists',[44650,50070,66940,93840]),'21-1014.00':('Mental Health Counselors (with addiction counselors)',[38940,47100,59350,76530]),
'21-1093.00':('Social and Human Service Assistants',[34200,38150,45930,54350]),'39-9032.00':('Recreation Workers',[27600,31780,36560,43470]),
'21-1094.00':('Community Health Workers',[38810,45640,51850,62540]),'21-1021.00':('Child, Family, and School Social Workers',[42280,48270,59550,76070]),
'21-1092.00':('Probation Officers and Correctional Treatment Specialists',[46840,54250,66270,84780]),'43-4061.00':('Eligibility Interviewers, Government Programs',[38900,45910,54210,63610]),
'21-1012.00':('Educational, Guidance, and Career Counselors and Advisors',[45020,51270,64330,82870]),'31-1133.00':('Psychiatric Aides',[32090,37750,44910,49950]),
'11-9151.00':('Social and Community Service Managers',[53150,64290,80390,103200]),'19-3022.00':('Survey Researchers',[39260,51270,69460,99760]),
'15-1255.00':('Web and Digital Interface Designers',[53750,73290,104000,158820]),'19-3041.00':('Sociologists',[65160,82300,106030,137420]),
'19-3091.00':('Anthropologists and Archeologists',[49050,59400,70770,89670]),'19-3099.00':('Social Scientists and Related Workers, All Other',[66120,80860,101110,129960]),
'19-3093.00':('Historians',[42730,57290,76750,99990]),'25-4011.00':('Archivists',[39970,50680,64550,83020]),'25-4022.00':('Librarians and Media Collections Specialists',[43660,56310,68270,84480]),
'25-4012.00':('Curators',[40470,48870,63420,83080]),'19-3092.00':('Geographers',[66770,80290,102040,121870]),'19-3094.00':('Political Scientists',[83350,114030,142080,174180]),
'25-1123.00':('English Language and Literature Teachers, Postsecondary',[48270,60900,78760,103130]),'25-1126.00':('Philosophy and Religion Teachers, Postsecondary',[49140,62600,80260,104770]),
'19-3051.00':('Urban and Regional Planners',[60010,72020,89320,110030])}
U=[('psychologist','19-3033.00',CC),('counselling-psychologist','19-3033.00',CC),('clinical-psychologist','19-3033.00',CC),('health-psychologist','19-3033.00',CC),
('educational-psychologist','19-3034.00','National wages of school psychologists.'),('occupational-psychologist','19-3032.00','National wages of industrial-organizational psychologists.'),
('neuropsychologist','19-3039.00','National wages of neuropsychologists and other small groups of psychologists.'),('forensic-psychologist','19-3039.00',OT),('sports-psychologist','19-3039.00',OT),
('psychotherapist','21-1013.00','National wages of marriage and family therapists.'),('counsellor','21-1014.00','National wages of mental-health and addiction counselors.'),('addiction-counsellor','21-1014.00','National wages of addiction and mental-health counselors.'),
('family-support-worker','21-1093.00','National wages of social and human service assistants.'),('victim-support-worker','21-1093.00','National wages of social and human service assistants.'),('refugee-caseworker','21-1093.00','National wages of social and human service assistants.'),
('youth-worker','39-9032.00','National wages of recreation workers.'),('community-worker','21-1094.00','National wages of community health workers.'),('social-worker','21-1021.00','National wages of social workers for children, families and schools, the largest group.'),
('probation-officer','21-1092.00','National wages of probation officers and correctional treatment specialists.'),('housing-officer','43-4061.00','National wages of the staff who decide on claims to public programmes, housing among them.'),
('employment-adviser','21-1012.00','National wages of school and career counselors.'),('careers-adviser','21-1012.00','National wages of school and career counselors.'),
('mental-health-support-worker','31-1133.00','National wages of psychiatric aides.'),('social-care-manager','11-9151.00','National wages of social and community service managers.'),
('social-researcher','19-3022.00','National wages of survey researchers.'),('ux-researcher','15-1255.00','National wages of web and digital interface designers.'),('sociologist','19-3041.00','National wages of sociologists.'),
('criminologist','19-3041.00','National wages of sociologists, the group of the criminologists.'),('anthropologist','19-3091.00','National wages of anthropologists and archaeologists.'),('archaeologist','19-3091.00','National wages of anthropologists and archaeologists.'),
('demographer','19-3099.00','National wages of the smaller groups of social scientists together.'),('historian','19-3093.00','National wages of historians.'),('archivist','25-4011.00','National wages of archivists.'),
('librarian','25-4022.00','National wages of librarians and media collections specialists.'),('museum-curator','25-4012.00','National wages of curators.'),('museum-educator','25-4012.00','National wages of curators, among whom education curators are counted.'),
('geographer','19-3092.00','National wages of geographers.'),('political-scientist','19-3094.00','National wages of political scientists.'),('linguist','25-1123.00','National wages of university teachers of English, linguistics included.'),
('philosopher','25-1126.00','National wages of university teachers of philosophy and religion.'),('heritage-officer','19-3051.00','National wages of urban and regional planners.')]
for s,c,n in U: us(s,c,V[c][0],V[c][1],n)
# Britain
Q=['20th','25th','50th','70th']; Q75=['20th','25th','50th','75th']
for s in ('sociologist','anthropologist','demographer','criminologist','historian','geographer','political-scientist','philosopher'):
    uk(s,'2115','Social and humanities scientists',[28963,30060,43310,47778],Q,'National wages of social and humanities scientists in full-time work.')
uk('social-worker','2461','Social workers',[33762,39442,44667,49961],['10th','25th','50th','75th'],'National wages of social workers in full-time work.')
uk('housing-officer','3223','Housing officers',[27061,28666,34549,39083],Q75,'National wages of housing officers in full-time work.')
uk('family-support-worker','3221','Youth and community workers',[26296,27045,32654,37951],Q75,'National wages of youth and community workers in full-time work, the group of the job.')
for s in ('victim-support-worker','refugee-caseworker'):
    uk(s,'3229','Welfare and housing associate professionals n.e.c.',[25166,26083,30121,34898],Q75,'National wages of the smaller welfare and housing occupations in full-time work.')
uk('social-care-manager','1232','Residential, day and domiciliary care managers and proprietors',[29321,34252,42835,53251],['10th','25th','50th','75th'],'National wages of managers of residential, day and home care in full-time work.')
uk('counsellor','3224','Counsellors',[27705,28467,31031,35914],Q,'National wages of counsellors in full-time work.')
uk('careers-adviser','3572','Careers advisers and vocational guidance specialists',[27257,27667,32389,35981],Q,'National wages of careers advisers in full-time work.')
S('community-worker'); copyrow('uk','youth-worker')
rows=list(csv.DictReader(open(f'{R}/data/pay/community-worker.csv')))
for x in rows:
    if x['cc']=='uk' and x['kind']=='E':
        cell('uk',x['point'],x['low'],x['high'],'E',ids=' '.join(i for i in x['ledger'].split() if '-est-' not in i),method=x['method'],formula='as youtwor:uk-est-'+x['point']+': '+x['method'],srckey='UK-JNC-PINK',year=x['year'])
S('probation-officer')
cell('uk','0',37238,kind='S',ids='proboff:uk-over'); m='pay of a qualified officer in England and Wales, raised by the growth of the Northern Irish scale'
for pt,a,b,f in (('2-3',39108,39817,'37238 x 39152 / 37280; 37238 x 39862 / 37280'),('5',42791,None,'37238 x 42839 / 37280'),('10',45040,None,'37238 x 45091 / 37280')):
    cell('uk',pt,a,b,'E',ids='proboff:uk-over proboff:uk-ni',method=m,formula=f+' (proboff:uk-over, proboff:uk-ni)',srckey='UK-PBNI-25')
note('uk','England and Wales, first year as a qualified officer.')
S('occupational-psychologist'); cell('uk','10',55000,kind='E',ids='occupsy:uk-pay',method='top of the range with experience; senior posts pay more',formula='top of the range with experience of occupsy:uk-pay, the range of senior posts left out',srckey='UK-PRO-OCCUPSY')
# Brazil
for s in ('family-support-worker','youth-worker'): br(s,'educador-social','educador social',[1800,2200,2562,2661],'Wages at hiring of \\loc{educadores sociais} in the whole country.')
br('community-worker','agente-de-acao-social','agente de ação social',[1621,1675,2025,2866],'Wages at hiring of \\loc{agentes de ação social} in the whole country.')
for s in ('social-worker','housing-officer','victim-support-worker','refugee-caseworker'): br(s,'assistente-social','assistente social',[2081,2800,3560,4391],'Wages at hiring of social workers in the whole country.')
S('linguist')
for pt in ('2-3','5','10'): cell('br',pt,14274.86,kind='E',ids='lingui:br-goeldipay',method='first step kept; the source prints no later one',per='month',n=13,formula='first step of lingui:br-goeldipay kept, no later step in the source',srckey='BR-GOELDI')
# Netherlands
S('counselling-psychologist')
cell('nl','0',3706,kind='E',ids='math:nl-scales',method='scale 10 of the universities assumed until five years of practice are complete',per='month',n=12,formula='scale 10 of the universities (math:nl-scales), first step, assumed before the five years of practice that the post on scale 11 asks for',srckey='NL-CAO-NU')
cell('nl','2-3',4051,kind='E',ids='math:nl-scales',method='scale 10 of the universities assumed until five years of practice are complete',per='month',n=12,formula='scale 10 of the universities (math:nl-scales), step after two years, assumed',srckey='NL-CAO-NU')
cell('nl','5',4925,kind='A',ids='counpsy:nl-campus humbpay:nl-cao-nu',per='month',n=12); cell('nl','10',5760,kind='A',ids='counpsy:nl-campus humbpay:nl-cao-nu',per='month',n=12)
note('nl','Psychologist of a university: scale 10, then scale 11, which asks for five years of practice; 38 hours.')
S('clinical-psychologist')
for pt,a,b in (('0',5988,None),('2-3',6503,None),('5',7164,None)):
    x={r['point']:r for r in csv.DictReader(open(f'{R}/data/pay/neuropsychologist.csv')) if r['cc']=='nl'}[pt]
    cells('nl',[pt],low=x['low'],high=x['high'],ledger='humbpay:nl-ggz-70 clinpsy:nl-fg')
note('nl','Mental-health agreement, scale 70; after ten years up to scale 75; holiday and year-end pay on top.')
S('refugee-caseworker')
cell('nl','0',3507,kind='E',ids='humbpay:nl-sw-8s',method='first step of the social workers\' agreement; the state agency prefers five years of experience',per='month',n=12,formula='scale 8 of the social-work agreement, first step (humbpay:nl-sw-8s), as for the social worker',srckey='NL-CAO-SW26')
cell('nl','2-3',3645,3724,kind='E',ids='humbpay:nl-sw-8s',method='the same scale',per='month',n=12,formula='scale 8 of the social-work agreement, steps after two and three years (humbpay:nl-sw-8s)',srckey='NL-CAO-SW26')
cell('nl','5',3936.78,kind='S',ids='refucas:nl-pay',per='month',n=12)
cell('nl','10',4491.62,kind='E',ids='refucas:nl-pay humbpay:nl-sw-step',method='five of 16 equal yearly steps between the lowest and the highest pay of the notice',per='month',n=12,formula='3936.78 plus five of 16 equal yearly steps to the highest pay of the notice (refucas:nl-pay, humbpay:nl-sw-step)',srckey='NL-COA-CM')
note('nl','Social-work agreement, scale 8, then the scale of the state reception agency from its lowest step, 36 hours.')
# Spain, India, Indonesia
S('psychotherapist'); copyrow('es','clinical-psychologist')
S('neuropsychologist')
for pt,a,b in (('0',44900,None),('2-3',47600,49000),('5',52000,None),('10',60400,None)):
    cell('in',pt,a,b,'E',ids='humbpay:in-delhi7 scipay:in-l7',method='level 7 of the clinical psychologist of the Delhi hospitals, one cell a year',per='month',n=12,formula='level 7 of the clinical psychologist of the Delhi hospitals (humbpay:in-delhi7), one cell a year (scipay:in-l7)',srckey='IN-7CPC-RULES')
note('in','Level 7 of the government hospitals, without allowances.')
S('demographer')
cell('in','0',25000,60000,'S',ids='socires:in-iips demogr:in-leg',per='month',n=12)
for pt,a,f in (('5',65564,'60000 x 1.03^3'),('10',76006,'60000 x 1.03^8')): cell('in',pt,a,kind='E',ids='demogr:in-leg',method='pay of the research analyst raised by 3 per cent a year, the step of the public pay matrix',per='month',n=12,formula=f+' (demogr:in-leg; yearly step of 3 per cent of the central matrix)',srckey='IN-IIPS-LEG')
note('in','Contracts of the population institute in Mumbai: field investigator, then research analyst.')
S('ux-researcher')
for pt,a,f in (('0',1102000,'2133000 x 53750 / 104000'),('2-3',1503000,'2133000 x 73290 / 104000'),('5',2133000,'median of the Indian answers'),('10',3257000,'2133000 x 158820 / 104000')):
    cell('in',pt,a,kind='E',ids='uxres:sv-br uxres:us-pct',method='median of an online survey placed at five years; the other cells by the steps of the American percentiles',year=2025,formula=f+' (uxres:sv-br, uxres:us-pct)',srckey='UI-SAL26')
note('in','Median of 1520 Indian answers to an online survey of pay, all years of experience.')
S('mental-health-support-worker')
for pt,a in (('0',2485900),('2-3',2564200),('5',2645000),('10',2902800)):
    cell('id',pt,a,kind='E',ids='scipay:id-pns2c',method='civil-service grade II/c, entry with a three-year diploma, assumed',per='month',n=12,formula='civil-service grade II/c, entry with a three-year diploma, assumed (scipay:id-pns2c)',srckey='ID-BKN-PP5')
note('id','Civil service, basic pay without allowances.')
for pt in PT: cell('in',pt,20000,None,'E',ids='carpay:in-nild',method='pay of a trained caregiver of a national institute, kept at every renewal; the notice names no increase',per='month',n=12,formula='pay of a trained caregiver of a national institute (carpay:in-nild), kept at every renewal',srckey='IN-NILD-26')
note('in','Trained caregiver of a national institute, contract.')
S('community-worker')
for pt in ('0','2-3','5','10'): cells('id',[pt],low=2103000,high=2231000)
note('id','Fee in two regencies of Java, 2022; an allowance for travel and meetings comes on top.')
done()
for s,_,_ in U: pay(s)
