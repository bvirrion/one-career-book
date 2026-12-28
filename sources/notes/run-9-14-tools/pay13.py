"""Closing pass of Book 13, applied once (2026-12-23): one basis for both halves (Indonesia: ratio on the pay guide; US: the four published percentiles;
France: open bands and one mapping of ages), army bands for musicians and singers, sculptor and painter in the US on the national survey."""
import os,sys,re,csv
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import edit13 as e
from edit13 import S,cells,led,unled,note,E,R
SH='study-13b-pay'
def srcrow(row,ledger):
    f=f'{R}/sources/ledger/{ledger}.md'; t=open(f,encoding='utf8').read().split('\n'); k=re.match(r'\|\s*([\w-]+)',row)[1]
    if any(l.startswith(f'| {k} |') for l in t): return
    i=max(j for j,l in enumerate(t) if re.match(r'\|\s*[A-Z][\w-]+\s*\|',l) and 'http' in l); t.insert(i+1,row); open(f,'w',encoding='utf8').write('\n'.join(t))
LW=[('cam','27-4031.00','camera operators, television, video and film','38520; 50920; 74990; 106660; 135180'),
('edi','27-4032.00','film and video editors','40280; 52720; 75420; 105310; 148550'),
('dir','27-2012.00','producers and directors','45780; 62670; 90360; 134800; 198540'),
('ann','27-3011.00','broadcast announcers and radio disc jockeys','28190; 35360; 47340; 75480; 138440'),
('pho','27-4021.00','photographers','30820; 36050; 44660; 62740; 91810'),
('eve','13-1121.00','meeting, convention and event planners','36830; 46970; 61160; 78790; 101700')]
for k,c,t,q in LW:
    srcrow(f'| US-ONET-LW{k.upper()} | O*NET OnLine (US Department of Labor), national wages of 2025, {t} {c[:7]} | https://www.onetonline.org/link/localwages/{c} |',SH)
    p=q.split('; '); led(f'| artbpay:us-lw-{k} | United States 2025, {t}, a year: 10th percentile {p[0]}; 25th {p[1]}; median {p[2]}; 75th {p[3]}; 90th {p[4]} | {q} | USD a year | US-ONET-LW{k.upper()} | 2026-12-23 |',SH)
srcrow('| US-ARMYBAND | United States Army Band, vacancies for musicians and singers, pay and benefits | https://usarmyband.com/vacancies |',SH)
led('| artbpay:us-army | United States, Army Band in Washington, musicians and singers of its ensembles, the Army Chorus among them: starting pay as staff sergeant 79,612 a year without and 86,416 with dependents; 30 days of paid holiday | 79612; 86416; 30 | USD a year; days | US-ARMYBAND | 2026-12-23 |',SH)
# --- United States: percentiles 10, 25, 50, 75
US={ # slug: (row, values, period, per_year, note, last cell by the Dutch rise?, factor text)
'photographer':('artbpay:us-lw-pho',[30820,36050,44660,62740],'employed photographers'),
'camera-operator':('artbpay:us-lw-cam',[38520,50920,74990,106660],'employed camera operators'),
'drone-camera-operator':('artbpay:us-lw-cam',[38520,50920,74990,106660],'employed camera operators, on the ground included'),
'film-and-video-editor':('artbpay:us-lw-edi',[40280,52720,75420,105310],'employed film and video editors'),
'film-director':('artbpay:us-lw-dir',[45780,62670,90360,134800],'employed producers and directors'),
'film-and-tv-producer':('artbpay:us-lw-dir',[45780,62670,90360,134800],'employed producers and directors'),
'radio-and-tv-presenter':('artbpay:us-lw-ann',[28190,35360,47340,75480],'employed broadcast announcers'),
'production-designer':('artbpay:us-lw-set',[41750,52830,75240,104030],'employed set and exhibit designers'),
'sound-designer':('artbpay:us-lw-snd',[37570,49910,73130,100280],'employed sound engineering technicians'),
'sound-engineer':('artbpay:us-lw-snd',[37570,49910,73130,100280],'employed sound engineering technicians'),
'live-sound-engineer':('artbpay:us-lw-snd',[37570,49910,73130,100280],'employed sound engineering technicians'),
'music-producer':('artbpay:us-lw-snd',[37570,49910,73130,100280],'employed sound engineering technicians, the group that includes music producers'),
'lighting-technician':('artbpay:us-lw-light',[42310,52770,68060,95640],'employed lighting technicians'),
'choreographer':('artbpay:us-lw-cho',[34090,41600,55310,75710],'employed choreographers'),
'composer':('compos:us-wage',[39880,53110,73710,104090],'employed music directors and composers together'),
'conductor':('compos:us-wage',[39880,53110,73710,104090],'employed music directors and composers together'),
'playwright':('artapay:us-lw-wri',[44310,58230,76910,101950],'employed writers and authors of all kinds'),
'concert-promoter':('artbpay:us-lw-eve',[36830,46970,61160,78790],'employed meeting, convention and event planners'),
}
M=['lowest tenth of all ages','lowest quarter of all ages','median of all ages','highest quarter of all ages']
PT=['0','2-3','5','10']
def pct(s,row,v,who,per='year',n='',meth=M,formula=None,extra='',txt='National wages of {}, all ages: lowest tenth, lowest quarter, median, highest quarter.',y='2025'):
    S(s); pre=re.search(r'prefix `(\w+)`',open(f'{R}/sources/ledger/{s}.md').read())[1]
    u='USD an hour' if per=='hour' else 'USD a year'
    f=formula or f'entry the 10th percentile {v[0]}; 2--3 years the 25th {v[1]}; 5 years the median {v[2]}; 10 years the 75th {v[3]}'
    led(f"| {pre}:us-est | Estimate, United States ({row}): {f} | {'; '.join(map(str,v))} | {u} | B13B-SHARED | 2026-12-23 |")
    for p,a,m in zip(PT,v,meth): cells('us',[p],low=a,high=a,period=per,per_year=n,kind='E',basis='base',ledger=f'{pre}:us-est {row}'+extra,method=m,year=y)
    note('us',txt.format(who))
for s,(r,v,w) in US.items(): pct(s,r,v,w)
D=' hosp:us-years'; MD=M[:3]+['the median times the Dutch rise from five to ten years']; TD='National wages of {}, all ages: lowest tenth, lowest quarter, median; the last figure is estimated from the median.'
def dr(v): return f'entry the 10th percentile {v[0]}; 2--3 years the 25th {v[1]}; 5 years the median {v[2]}; 10 years the median x 1.0745 (hosp:us-years) = {v[3]}'
for s,r,v,w,per,n in [
 ('talent-agent','taleage:us-wage',[48010,63670,82890,89065],'employed agents and business managers, those of athletes included','year',''),
 ('artist-manager','taleage:us-wage',[48010,63670,82890,89065],'employed agents and business managers of artists and athletes','year',''),
 ('makeup-artist','artbpay:us-lw-mua',[23360,34530,97150,104388],'employed make-up artists of theatre and performance','year',''),
 ('circus-artist','artbpay:us-lw-oth',[14.48,17.17,18.82,20.22],'employed entertainers and performers in all other jobs, read as a full-time year','hour','2080'),
 ('instrument-teacher','insttea:us-wage',[14.45,17.49,22.50,24.18],'employed teachers of courses outside school, among them music teachers, read as a full-time year','hour','2080'),
 ('dj','dj:us-lwp',[13.50,16.91,21.61,23.22],'employed disc jockeys, radio excluded, read as a full-time year','hour','2080')]:
    pct(s,r,v,w,per,n,MD,dr(v),D,TD)
# staggered or by industry
pct('cinematographer','artbpay:us-lw-cam',[50920,74990,74990,106660],'camera operators, among whom directors of photography are counted',meth=[M[1],M[2],M[2],M[3]],
    formula='camera operators; a cinematographer starts after years in the camera team: entry the 25th percentile 50920; 2--3 and 5 years the median 74990; 10 years the 75th 106660',txt='National wages of {}, all ages: lowest quarter, median, highest quarter.')
def ind(s,k,x,name):
    v=[int(round(a*x/90360,-1)) for a in (45780,62670,90360,134800)]
    pct(s,'artbpay:us-lw-dir',v,f'employed producers and directors, times the level of {name}',extra=' bls:producers-and-directors',
     formula=f'percentiles 10, 25, 50 and 75 of producers and directors times {x} / 90360 = {x/90360:.3f}, the median of {name} against that of all (bls:producers-and-directors)',meth=[m+f', times {x/90360:.2f}' for m in M])
ind('theatre-director','perf',74240,'the performing arts'); ind('documentary-maker','broad',80000,'broadcasting')
# army bands
b=79612; inc=[0,(3743.10-3401.10)*12,(3908.10-3401.10)*12,(4068.90-3401.10)*12,(4759.50-3401.10)*12]
v=[b,round(b+inc[1]),round(b+inc[2]),round(b+inc[3]),round(b+inc[4])]
for s in ('musician','singer','opera-singer'):
    S(s); pre=re.search(r'prefix `(\w+)`',open(f'{R}/sources/ledger/{s}.md').read())[1]
    led(f'| {pre}:us-est | Estimate, United States: starting pay in the Army Band 79612 (artbpay:us-army) plus the rise of basic pay of a staff sergeant (acaapay:us-enl, E-6 from 3401.10 a month to 3743.10 over two, 3908.10 over three, 4068.90 over four and 4759.50 over ten years) times 12: 2--3 years {v[1]} and {v[2]}; 5 years {v[3]}; 10 years {v[4]} | {v[1]}; {v[2]}; {v[3]}; {v[4]} | USD a year | B13B-SHARED | 2026-12-23 |')
    cells('us',['0'],low=b,high=b,period='year',per_year='',kind='S',basis='total',ledger='artbpay:us-army',method='',year='2026')
    for p,a,h in (('2-3',v[1],v[2]),('5',v[3],v[3]),('10',v[4],v[4])): cells('us',[p],low=a,high=h,period='year',per_year='',kind='E',basis='total',ledger=f'{pre}:us-est artbpay:us-army acaapay:us-enl',method='starting pay plus the rise of basic pay in the same rank',year='2026')
    note('us','Posts in the Army Band in Washington, staff sergeant without dependents, allowances included; the later cells add the rises of basic pay.')
# sculptor, painter, model
fine=[31630,37560,55490,83200]
for s,pre in (('sculptor','sculpt'),('painter-and-fine-artist','painart')):
    S(s)
    for p,a,m in zip(PT,fine,M):
        lab='2--3' if p=='2-3' else p
        led(f'| {pre}:us-est-{p} | Estimate, United States, {lab} years: {m}, fine artists on a payroll (artapay:us-lw-fine) | {a} | USD a year | US-LW-FINE | 2026-12-23 |')
        cells('us',[p],low=a,high=a,period='year',per_year='',kind='E',basis='base',ledger=f'{pre}:us-est-{p} artapay:us-lw-fine',method=m,year='2025')
    note('us','Official survey of fine artists on a payroll, all ages: lowest tenth, lowest quarter, median, highest quarter.')
S('fashion-model'); a=round(48470*1.0745)
led(f'| fashmod:us-est-10 | Estimate, United States, 10 years: median of models on a payroll 48470 (artapay:us-lw-mod) times 1.0745, the Dutch rise from five to ten years (hosp:us-years); the 75th percentile, 99320, is not used, because the figures of the best-paid models raise it | {a} | USD a year | US-LW-MOD | 2026-12-23 |')
cells('us',['10'],low=a,high=a,ledger='fashmod:us-est-10 artapay:us-lw-mod hosp:us-years',method='the median times the Dutch rise from five to ten years')
note('us','Official survey of models on a payroll, all ages: lowest tenth, lowest quarter, median; the last figure is estimated from the median.')
# --- France
S('ux-and-ui-designer')
led('| uxdes:fr-est-10 | Estimate, France, 10 years: the band of the ages 31 to 34 is open, 50,000 and more (deng:fr-insee); middle of the band before it, 45,000, times 1.129, the Dutch rise from five to ten years for ICT occupations (72.59 / 64.27) = 50,800 | 50800 | EUR a year | FR-INSEE | 2026-12-23 |')
cells('fr',['10'],low=50800,high=50800,method='open band of the ages 31 to 34, 50,000 and more; placed by the Dutch rise')
S('film-and-tv-producer')
led('| filmpro:fr-est | Estimate, France, heads of programming and production by age (filmpro:fr-bts): entry and 2--3 years the band of the ages 31 to 34, 40,000--49,999; the next band is open, 50,000 and more: 5 years 45,000 x 53.39 / 47.19 = 50,900 and 10 years 45,000 x 69.97 / 47.19 = 66,700, the rises of producers in the Dutch agreement (artbpay:nl-omr) | 40000-49999; 50900; 66700 | EUR a year | B13B-SHARED | 2026-12-23 |')
cells('fr',['5'],low=50900,high=50900,method='open band, 50,000 and more; placed by the Dutch rise'); cells('fr',['10'],low=66700,high=66700,method='open band, 50,000 and more; placed by the Dutch rise')
note('fr','Heads of programming and production, by age, counted from 31, the youngest published age; the highest band is open: 50,000 and more.')
for s,pre in (('screenwriter','screen'),('radio-and-tv-presenter','radipre')):
    S(s)
    led(f'| {pre}:fr-est | Estimate, France, journalists and editors by age (screen:fr-bts), counted from 27, the youngest published age: entry and 2--3 years 35,000--39,999; 5 and 10 years the bands at 31 and 35, 40,000--49,999 | 35000-39999; 40000-49999 | EUR a year | B13B-SHARED | 2026-12-23 |')
    for p,l,h,m in (('0',35000,39999,27),('2-3',35000,39999,27),('5',40000,49999,31),('10',40000,49999,35)): cells('fr',[p],low=l,high=h,kind='E',method=f'band of journalists and editors at age {m}')
note('fr','Journalists and editors by age, news presenters among them; employed presenters have no line of their own.')
S('screenwriter'); note('fr','Journalists and editors by age, in place of employed authors.')
S('poet'); led('| poet:fr-est-10 | Estimate, France, 10 years: pay band of trainers of adults aged 31 to 34 (langtea:fr-insee), counted from 24 | 26000; 27999 | EUR a year | FR-INSEE | 2026-12-23 |')
cells('fr',['10'],low=26000,high=27999,method='pay band of trainers of adults aged 31 to 34')
# --- United Kingdom
S('writer'); led('| writer:uk-est-0 | Estimate, United Kingdom, entry: second decile of authors, writers and translators, full time (screen:uk-ashe) | 30640 | GBP a year | ONS-ASHE-T14 | 2026-12-23 |')
cells('uk',['0'],low=30640,high=30640,ledger='writer:uk-est-0 screen:uk-ashe',method='second decile of all ages')
note('uk','Official survey of authors, writers and translators, full time, all ages: second decile, lowest quarter, median, seventh decile.')
# --- Indonesia: ratio on the pay guide of graphic designers
G=[(5729876,6000000),(6000000,8500000),(8000000,10000000),(10000000,10000000)]; FL=5729876
U='artapay:us-lw-graph'
ID={ 'photographer':(44660,'us','artbpay:us-lw-pho'),'camera-operator':(74990,'us','artbpay:us-lw-cam'),'cinematographer':(74990,'us','artbpay:us-lw-cam'),'drone-camera-operator':(74990,'us','artbpay:us-lw-cam'),
'film-and-video-editor':(75420,'us','artbpay:us-lw-edi'),'film-director':(90360,'us','artbpay:us-lw-dir'),'film-and-tv-producer':(90360,'us','artbpay:us-lw-dir'),'documentary-maker':(80000,'us','bls:producers-and-directors'),
'radio-and-tv-presenter':(47340,'us','artbpay:us-lw-ann'),'production-designer':(75240,'us','artbpay:us-lw-set'),'sound-designer':(73130,'us','artbpay:us-lw-snd'),'sound-engineer':(73130,'us','artbpay:us-lw-snd'),
'live-sound-engineer':(73130,'us','artbpay:us-lw-snd'),'music-producer':(73130,'us','artbpay:us-lw-snd'),'talent-agent':(82890,'us','taleage:us-wage'),'artist-manager':(82890,'us','taleage:us-wage'),
'lighting-technician':(68060,'us','artbpay:us-lw-light'),'choreographer':(55310,'us','artbpay:us-lw-cho'),'instrument-teacher':(46800,'us','insttea:us-wage'),'composer':(73710,'us','compos:us-wage'),'conductor':(73710,'us','compos:us-wage'),
'dj':(44949,'us','dj:us-lwp'),'concert-promoter':(61160,'us','artbpay:us-lw-eve'),
'stage-manager':(40100,'nl','artbpay:nl-td'),'makeup-artist':(37620,'nl','artbpay:nl-omr'),'actor':(43730,'nl','artbpay:nl-td'),'dancer':(42800,'nl','artbpay:nl-td'),'circus-artist':(42800,'nl','artbpay:nl-td'),
'singer':(45350,'nl','artbpay:nl-ork'),'musician':(45350,'nl','artbpay:nl-ork'),'orchestral-musician':(45350,'nl','artbpay:nl-ork'),'opera-singer':(45350,'nl','artbpay:nl-ork'),'theatre-director':(46520,'nl','artbpay:nl-td')}
for s,(m,c,row) in ID.items():
    S(s); base=62960 if c=='us' else 56780; x=round(m/base,3); C='American' if c=='us' else 'Dutch'; g=U if c=='us' else 'artapay:nl-0221'
    who=re.search(r'Ledger --- ([^(]+?) *\(',open(f'{R}/sources/ledger/{s}.md').read())[1].strip()
    for p,(a,b) in zip(PT,G):
        lo=max(FL,int(round(a*x,-4))); hi=max(lo,int(round(b*x,-4)))
        E('id',p,lo,hi,f'pay guide of graphic designers, first band raised to the minimum of Jakarta, times {x}, the {C} ratio of the two occupations ({m} / {base})',f'artapay:id-kk-gd minw:id-ump {g} {row}','ID-KK',f'graphic designers of the guide, times {x:.2f}',per='month',n='12',year='2026',basis='base')
    note('id',f'Pay guide for graphic designers in Indonesia, times the {C} ratio of the two jobs; never below the legal minimum of Jakarta.')

for s in ('screenwriter','playwright'):
    S(s); e.copyrow('id','writer'); pre=re.search(r'prefix `(\w+)`',open(f'{R}/sources/ledger/{s}.md').read())[1]
    W=[('0',5729876,5729876,'minimum wage of Jakarta'),('2-3',6500000,10000000,'content writer, 3 to 5 years'),('5',6500000,10000000,'content writer, 3 to 5 years'),('10',11000000,18000000,'content writer, over 5 years')]
    for p,l,h,m in W: E('id',p,l,h,m,'bizapay:id-kk-cw minw:id-ump','ID-KK',m,per='month',n='12',basis='base')
    note('id','Pay guide for writers of web content in Indonesia; the first band lies below the minimum wage of Jakarta, which is used in its place.')

# source keys: a key that the ledger does not define goes back to the key of the old row
BK=sys.argv[1]
for s in sorted(set(US)|set(ID)|{'talent-agent','artist-manager','makeup-artist','circus-artist','instrument-teacher','dj','cinematographer','theatre-director','documentary-maker','musician','singer','opera-singer','sculptor','painter-and-fine-artist','fashion-model','ux-and-ui-designer','film-and-tv-producer','screenwriter','radio-and-tv-presenter','poet','writer','playwright'}):
    f=f'{R}/sources/ledger/{s}.md'; t=open(f,encoding='utf8').read(); keys=set(re.findall(r'^\| ([A-Z][\w-]+) \|',t,re.M))
    old={l.split('|')[1].strip():l.split('|')[5].strip() for l in open(f'{BK}/led/{s}.md',encoding='utf8') if re.match(r'\| \w+:',l) and l.count('|')==7}
    out=[]
    for l in t.split('\n'):
        c=l.split('|')
        if re.match(r'\| \w+:',l) and len(c)==8 and c[5].strip() not in keys:
            o=old.get(c[1].strip()) ; o=o if o in keys else ('B13B-SHARED' if 'B13B-SHARED' in keys else None)
            print('key',s,c[1].strip(),c[5].strip(),'->',o); c[5]=f' {o} '; l='|'.join(c)
        out.append(l)
    open(f,'w',encoding='utf8').write('\n'.join(out))
e.done()
