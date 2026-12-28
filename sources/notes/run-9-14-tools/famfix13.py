"""Family check of Book 13 (2026-12-24): one basis per country inside a family. Run once."""
import os,sys,re,csv
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import edit13 as e
from edit13 import S,r,led,cells,note,copyrow,R
D='2026-12-24'
def sub(rx,new,n=1):
    t=e._get(); u,k=re.subn(rx,lambda m:new,t,count=1,flags=re.S)
    if k!=n: e.bad.append((e.cur,k,rx[:80])); print('!!',e.cur,k,rx[:80]); return
    e._put(u)
def ids_all(old,new):
    t=e._get(); e._put(t.replace(old,new))
def before_E(sentence,ids=None):
    """a sentence before 'NN cells marked' in the box"""
    t=e._get(); a=t.index('\\begin{measure}'); b=t.index('\\end{measure}',a); x=t[a:b]
    m=re.search(r'(All )?\b\d+\s+cells\s+(are\s+)?marked',x)
    x=x[:m.start()]+sentence+' '+x[m.start():]
    if ids: x=x.replace('% ledger: ','% ledger: '+ids+', ',1)
    e._put(t[:a]+x+t[b:])
def led_kill(i):
    """delete an unused ledger row"""
    e.unled(i)
SH='study-13b-pay'
# --- 1. Portugal, RTP: table of 2026, one step after six years, everywhere
PTS='| PT-BTE43 | '+D+' |'
G={'real':('director (realizador) and producer (produtor), stage 1 steps A, B, C; stage 2; stage 3; stage 4','1546; 1620; 1700; 1873; 1968; 2067; 2287; 2409; 2537; 2889; 3042; 3195'),
 'sono':('sound designer (sonorizador), stage 1 steps A, B, C; stage 2','1582; 1659; 1740; 1968; 2067; 2174'),
 'pres':('announcer and presenter (locutor/apresentador), stage 1 steps A, B, C; stage 2; stage 3','1317; 1378; 1442; 1582; 1659; 1740; 1919; 2016; 2118'),
 'som':('sound technician (técnico de som), stage 1 steps A, B, C; stage 2; stage 3','1299; 1347; 1409; 1546; 1620; 1700; 1919; 2016; 2118'),
 'imag':('image technician (técnico de imagem), stage 1 steps A, B, C; stage 2; stage 3','1271; 1317; 1378; 1546; 1620; 1700; 1919; 2016; 2118')}
for k,(t,q) in G.items(): led(f'| artapay:pt-rtp-{k} | Portugal, public broadcaster RTP, 2026, {t} | {q} | EUR a month {PTS}',ledger='study-13a-pay')
ST='artbpay:pt-rtp-step'
def rtp(s,key,a,b,who,kind='A',est=None,why=None):
    S(s); L=f'artapay:pt-rtp-{key} {ST}'
    if kind=='E' and est:
        led(f'| {est} | Estimate, Portugal: {why} (artapay:pt-rtp-{key}), one step after six years ({ST}), amounts of 2026 | {a}; {b} | EUR a month {PTS}'); L=est+' '+L
    for p,v in (('0',a),('2-3',a),('5',a),('10',b)):
        if kind=='E' and not est:
            pre=re.search(r'(\w+):pt-est-'+p,open(f'{R}/data/pay/{s}.csv').read()).group(1); i=f'{pre}:pt-est-{p}'
            led(f"| {i} | Estimate, Portugal, {p.replace('2-3','2--3')} years: {why} (artapay:pt-rtp-{key}), one step after six years ({ST}) | {v} | EUR a month {PTS}"); LL=i+' '+L
        else: LL=L
        cells('pt',[p],low=v,high=v,period='month',per_year=14,year=2026,kind=kind,ledger=LL,method=(why if kind=='E' else ''))
    note('pt',f'{who} of the public broadcaster RTP, 14 payments; one step after six years, without a promotion.')
rtp('film-director','real',1546,1620,'Director (\\loc{realizador})')
rtp('documentary-maker','real',1546,1620,'Director (\\loc{realizador})')
rtp('film-and-tv-producer','real',1546,1620,'Producer (\\loc{produtor})')
rtp('camera-operator','imag',1271,1317,'Image technician')
rtp('drone-camera-operator','imag',1271,1317,'Image technician')
rtp('sound-engineer','som',1299,1347,'Sound technician')
rtp('lighting-technician','light',1317,1378,'Lighting technician')
rtp('film-and-video-editor','edit',1317,1378,'Picture editor')
rtp('radio-and-tv-presenter','pres',1317,1378,'Announcer and presenter')
rtp('sound-designer','sono',1582,1659,'Sound designer (\\loc{sonorizador})')
rtp('set-designer','scen',1378,1442,'Scenography technician')
rtp('lighting-designer','light',1317,1378,'Lighting technician')
rtp('motion-graphics-designer','graf',1347,1409,'Graphics technician')
rtp('screenwriter','real',1546,1620,'Producer','E','screen:pt-est','no pay published for writers; the producers of the public broadcaster assumed')
rtp('playwright','real',1546,1620,'Producer','E','playwr:pt-est','no pay published for writers; the producers of the public broadcaster assumed')
rtp('music-producer','real',1546,1620,'Producer','E','musipro:pt-est','no pay published for music producers; the producers of the public broadcaster assumed')
rtp('cinematographer','imag',1546,1620,'Image technician, second stage,','E','cinema:pt-est','no post of director of photography; the second stage of the image technicians of the public broadcaster assumed')
rtp('production-designer','real',1546,1620,'Director','E','proddesi:pt-est','no post of production designer; the first stage of the directors of the public broadcaster assumed')
rtp('animator','graf',1347,1409,'Graphics technician','E',None,'graphics technician of the public broadcaster assumed')
rtp('visual-effects-artist','edit',1317,1378,'Picture editor','E',None,'picture editor of the public broadcaster assumed')
rtp('game-artist','mm',1163,1214,'Technician of multimedia platforms','E',None,'technician of multimedia platforms of the public broadcaster assumed')
rtp('3d-modeller','scen',1378,1442,'Scenography technician','E',None,'scenography technician of the public broadcaster assumed')
S('art-director')
for p,v in (('5',1620),('10',1700)):
    led(f'| artdir:pt-est-{p} | Estimate, Portugal, {p} years: graphics technician of the public broadcaster at the second stage (artapay:pt-rtp-graf), step {"A" if p=="5" else "B"}, assumed for a leading designer | {v} | EUR a month {PTS}')
    cells('pt',[p],low=v,high=v,year=2026,ledger=f'artdir:pt-est-{p} artapay:pt-rtp-graf',method='second stage of the graphics technicians of the public broadcaster assumed')
note('pt','Level of the graphic designer in Aveiro, then the second stage of the graphics technicians of the public broadcaster.')
# ids in the boxes and texts
for s in 'film-director documentary-maker film-and-tv-producer camera-operator drone-camera-operator sound-engineer lighting-technician film-and-video-editor radio-and-tv-presenter sound-designer screenwriter playwright music-producer cinematographer'.split():
    S(s); k=dict(**{'camera-operator':'imag','drone-camera-operator':'imag','cinematographer':'imag','sound-engineer':'som','lighting-technician':'light','film-and-video-editor':'edit','radio-and-tv-presenter':'pres','sound-designer':'sono'}).get(s,'real')
    t=e._get(); t=re.sub(r'artbpay:pt-rtp-jobs, |, artbpay:pt-rtp-jobs\b','',t); t=re.sub(r'artbpay:pt-rtp(?![-\w])',f'artapay:pt-rtp-{k}',t); e._put(t)
S('film-director');r('The Portuguese public broadcaster paid a director at least \\eur{1296.50} a month in 2022','The Portuguese public broadcaster pays a director at least \\eur{1546} a month')
S('documentary-maker');r('Portuguese public broadcaster paid directors at least \\eur{1296.50} a month in 2022','Portuguese public broadcaster pays directors at least \\eur{1546} a month')
S('film-and-tv-producer');r('The Portuguese public broadcaster paid producers at least \\eur{1296.50} a month in 2022','The Portuguese public broadcaster pays producers at least \\eur{1546} a month')
S('cinematographer');r('stand in, from \\eur{1296.50} a month in 2022','stand in, from \\eur{1546} a month')
S('sound-engineer');r('Portuguese public broadcaster paid sound technicians at least \\eur{1039.50} a month in 2022','Portuguese public broadcaster pays sound technicians at least \\eur{1299} a month')
S('lighting-technician');sub(r'The Portuguese public broadcaster paid lighting technicians at least\s+\\eur\{1067\.50\} in 2022\.','The Portuguese public broadcaster pays lighting technicians at least\n\\eur{1317}.')
S('radio-and-tv-presenter');r('The Portuguese public broadcaster paid announcers and presenters at least \\eur{1067.50} a month in 2022','The Portuguese public broadcaster pays announcers and presenters at least \\eur{1317} a month')
S('sound-designer');r('The Portuguese public broadcaster paid sound designers at least \\eur{1332.50} a month in 2022','The Portuguese public broadcaster pays sound designers at least \\eur{1582} a month')
for s in 'camera-operator film-and-video-editor radio-and-tv-presenter drone-camera-operator sound-designer'.split():
    S(s); sub(r'\s*\(2022\)','')
S('sound-engineer');sub(r'public broadcaster in 2022, and India','public broadcaster, and India')
S('lighting-technician');sub(r'public broadcaster in 2022\.','public broadcaster.')
# --- 2. Saudi Arabia: heads not below those under command
g7=dict(zip(('0','2-3','5','10'),((7010,7010),(7740,8105),(8835,8835),(10660,10660)))); g8=dict(zip(('0','2-3','5','10'),((8010,8010),(8840,9255),(10085,10085),(12160,12160))))
for s,pre,g,n in (('theatre-director','theadir',g7,7),('film-and-tv-producer','filmpro',g8,8)):
    S(s); f=f'{R}/sources/ledger/{s}.md'; t=open(f).read()
    for p,(a,b) in g.items():
        q=str(a) if a==b else f'{a}; {b}'; lab=p.replace('2-3','2--3')
        led(f'| {pre}:sa-est-{p} | Estimate, Saudi Arabia, {lab} years: grade {n} of the general scale of the public service (scipay:sa-g{n}) assumed, the grade taken for the heads of a production in this book | {q} | SAR a month | B13B-SHARED | {D} |')
        cells('sa',[p],low=a,high=b,ledger=f'{pre}:sa-est-{p} scipay:sa-g{n}',method=f'grade {n} of the general scale assumed')
    x=e._get(); x=x.replace(f'scipay:sa-g{n-1}',f'scipay:sa-g{n}'); e._put(x); sub(r'Saudi\s+Arabia\s+is\s+grade\s+%d'%(n-1),f'Saudi Arabia is grade {n}')
# --- 3. Indonesia: theatre director on the American ratio, like the other directors
S('theatre-director'); k=74240/62960
for p,(a,b) in {'0':(5729876,6000000),'2-3':(6000000,8500000),'5':(8000000,10000000),'10':(10000000,10000000)}.items():
    a2,b2=(round(v*k,-4) for v in (a,b)); a2,b2=int(a2),int(b2); lab=p.replace('2-3','2--3'); q=str(a2) if a2==b2 else f'{a2}; {b2}'
    led(f'| theadir:id-est-{p} | Estimate, Indonesia, {lab} years: pay guide of graphic designers (artapay:id-kk-gd, first band raised to minw:id-ump) times 1.18, the American ratio of the medians of producers and directors in the performing arts (74,240, bls:producers-and-directors) and graphic designers (artapay:us-lw-graph) | {q} | IDR a month | ID-KK | {D} |')
    cells('id',[p],low=a2,high=b2,ledger=f'theadir:id-est-{p} artapay:id-kk-gd minw:id-ump artapay:us-lw-graph bls:producers-and-directors',method='graphic designers of the guide, times 1.18')
note('id','Pay guide for graphic designers in Indonesia, times the American ratio of the two jobs; never below the legal minimum of Jakarta.')
sub(r'times\s+the\s+Dutch\s+ratio\s+between\s+the\s+two\s+jobs','times the American ratio between the two jobs')
ids_all('artapay:nl-0221','artapay:us-lw-graph')
# --- 4. India: one film school for the family of film, one grant for the family of music
def ind(s,est,rows,text,extra,n):
    S(s); q='; '.join(str(v) for v in dict.fromkeys(v for v,_,_ in rows.values()))
    led(f'| {est} | Estimate, India: {text} | {q} | INR a month | B13B-SHARED | {D} |')
    for p,(v,m,kd) in rows.items(): cells('in',[p],low=v,high=v,period='month',per_year=12,year=2026,kind=kd,ledger=(est+' '+extra if kd=='E' else extra.split()[0]),method=m if kd=='E' else '')
    if n: note('in',n)
P=('0','2-3','5','10')
ind('film-and-tv-producer','filmpro:in-est',{'0':(87675,'','S'),'2-3':(87675,'','S'),'5':(113600,'assistant professor of producing','E'),'10':(134900,'associate professor of producing','E')},'from artbpay:in-srfti: from 5 years the assistant professor of producing of the film school in Kolkata, from 10 years the associate professor, eight years as a producer required','artbpay:in-srfti',None)
ind('film-director','filmdir:in-est',{'0':(43500,'cameraman who plans the production','E'),'2-3':(87675,'production manager of a film school','E'),'5':(113600,'assistant professor of direction','E'),'10':(134900,'associate professor of a neighbouring field','E')},'entry the cameraman with three years who also plans the production (artbpay:in-nitttr, 43,500), 2--3 years the production manager of the film school in Kolkata, 5 years its assistant professor of direction, 10 years the associate professor of the neighbouring fields (artbpay:in-srfti)','artbpay:in-srfti artbpay:in-nitttr',None)
ind('cinematographer','cinema:in-est',{'0':(43500,'cameraman who plans the production','E'),'2-3':(70200,'videographer of a film school','E'),'5':(113600,'assistant professor of cinematography','E'),'10':(134900,'associate professor of cinematography','E')},'entry the cameraman with three years who also plans the production (artbpay:in-nitttr), 2--3 years the videographer of the film school in Kolkata, who needs two years, 5 years its assistant professor of cinematography, 10 years the associate professor (artbpay:in-srfti)','artbpay:in-srfti artbpay:in-nitttr','Contract posts at central institutes, all-in pay.')
ind('production-designer','proddesi:in-est',{'0':(31500,'graphics assistant, public television','E'),'2-3':(70200,'specialist of a film school','E'),'5':(113600,'assistant professor of a film school','E'),'10':(134900,'associate professor of a film school','E')},'entry graphics assistant of public television, 84 assignments at 4,500 (artbpay:in-dd) = 378,000 a year; then the film school in Kolkata (artbpay:in-srfti), the school used for the whole family of film jobs: a specialist with two years, the assistant professor, the associate professor','artbpay:in-dd artbpay:in-srfti',None)
ind('sound-designer','soundes:in-est',{'0':(24500,'editing assistant, public television','E'),'2-3':(70200,'sound recordist of a film school','E'),'5':(113600,'assistant professor of sound','E'),'10':(134900,'associate professor of sound','E')},'entry editing assistant of public television, 24,500 a month (artbpay:in-dd-calc); then the film school in Kolkata (artbpay:in-srfti): sound recordist, assistant professor, associate professor of sound','artbpay:in-dd-calc artbpay:in-srfti',None)
ind('music-producer','musipro:in-est',{'0':(35000,'assistant by the assignment','E'),'2-3':(70200,'sound recordist of a film school','E'),'5':(70200,'sound recordist of a film school','E'),'10':(113600,'assistant professor of sound','E')},'the row of the sound engineer: assistant by the assignment at the public broadcaster (artbpay:in-dd-calc), then sound recordist and assistant professor of sound at the film school in Kolkata (artbpay:in-srfti)','artbpay:in-dd-calc artbpay:in-srfti','Posts of sound engineers at the public broadcaster and a film school.')
sub(r'The Indian cells multiply a broadcaster\'s fee for arrangers by 24 to 48 recordings\s+a year\.','The Indian cells are the posts of sound engineers at the public broadcaster and a film school.')
ind('orchestral-musician','orchmus:in-est',{'0':(10000,'grant for artists of a group','E'),'2-3':(10000,'grant for artists of a group','E'),'5':(10000,'grant for artists of a group','E'),'10':(15000,'grant for the head of a group','E')},"the state's grant for artists of a music group, as for singers and musicians (artbpay:in-gsp); the orchestra in Mumbai prints no pay",'artbpay:in-gsp','State grant for groups of dance, music and theatre: artist, then guru.')
sub(r'India\s+takes\s+assistants\s+and\s+coordinators\s+of\s+the\s+public\s+broadcaster\s+and\s+a\s+festival\.',"India is the state's grant for artists of a group.")
ids_all('artbpay:in-dd-calc','artbpay:in-gsp'); ids_all('artbpay:in-ftii-rec, ',''); ids_all('artbpay:in-nsd-brm, ','')
S('concert-promoter'); copyrow('in','artist-manager')
f=f'{R}/data/pay/concert-promoter.csv'; t=open(f).read(); t=t.replace('taleage:in-est','concpro:in-est'); open(f,'w').write(t)
led(f'| concpro:in-est | Estimate, India: sellers of advertising time of the public broadcaster (taleage:in-pb, taleage:in-pb1), as for agents and managers: entry and 2--3 years the range outside the metropolitan cities, 5 years 42,000, 10 years 50,000 | 35000-42000; 42000; 50000 | INR a month | B13B-SHARED | {D} |')
sub(r'the\s+Indian\s+cells\s+are\s+legal\s+minimum\s+wages\.','the Indian cells are those of sellers of advertising time at the public broadcaster.')
ids_all('trava:in-est, hosp:in-delhi','concpro:in-est, taleage:in-pb, taleage:in-pb1')
# --- 5. United Kingdom
S('production-designer'); cells('uk',['10'],low=49466,high=49466,method='sixth decile')
led(f'| proddesi:uk-est | Estimate, United Kingdom, from proddesi:uk-ashe: entry, 2--3, 5 and 10 years at lowest decile, third decile, median, sixth decile, the last as for film directors | 29516; 36502; 45529; 49466 | GBP a year | ONS-ASHE-T14 | {D} |')
S('automotive-designer')
for p,v,m in (('0',26000,'starting pay of product designers'),('2-3',34000,'a third of the way from the first to the last cell'),('5',42000,'two thirds of the way from the first to the last cell')):
    lab=p.replace('2-3','2--3')
    led(f'| autodes:uk-est-{p} | Estimate, United Kingdom, {lab} years: '+('starting pay of product designers of the state careers service (proddes:uk-npay); the range of the page (autodes:uk-pay) begins below the legal minimum of a full week' if p=='0' else f'{m}: 26,000 and 50,000 (proddes:uk-npay, autodes:uk-pay)')+f' | {v} | GBP a year | UK-ICAN | {D} |')
    cells('uk',[p],low=v,high=v,ledger=f'autodes:uk-est-{p} proddes:uk-npay autodes:uk-pay',method=m)
note('uk','Range of a careers site for schools; its lower end lies under the legal minimum for a full week, so the starting pay of product designers is used.')
ids_all('indpay:uk-floor, autodes:uk-pay','proddes:uk-npay, autodes:uk-pay')
for s,pre in (('animator','animat'),('motion-graphics-designer','motides'),('concept-artist','concart'),('3d-modeller','dmod')):
    S(s); hi=30000 if s=='3d-modeller' else 25000
    led(f'| {pre}:uk-est-0 | Estimate, United Kingdom, 0 years: 25,000, the entry pay of an effects artist in the same guide (visuart:uk-pay)'+(', to 30,000, the top of the entry range (dmod:uk-gpay)' if hi>25000 else '; the entry band of the guide for this job lies below the legal minimum of a full week')+f' | 25000{"; 30000" if hi>25000 else ""} | GBP a year | UK-PROSP | {D} |')
    x={y['point']:y for y in csv.DictReader(open(f'{R}/data/pay/{s}.csv')) if y['cc']=='uk'}
    cells('uk',['0'],low=25000,high=hi,ledger=x['0']['ledger'].replace('indpay:uk-floor','visuart:uk-pay'),method='entry pay of effects artists'+(' to the top of the entry range' if hi>25000 else ''))
    n=x['0']['note']; cells('uk',['0'],note=re.sub(r'which is used instead','so the entry pay of effects artists is used',re.sub(r'legal minimum for a full week, which is used instead','legal minimum for a full week, so the entry pay of effects artists is used',n)))
    ids_all('indpay:uk-floor','visuart:uk-pay')
# --- 6. France: the band of all ages is not a beginner's pay
for s,pre,who in (('comic-artist','comiart','comic artist'),('painter-and-fine-artist','painart','painter'),('sculptor','sculpt','sculptor')):
    S(s)
    for p,a,b in (('0',30000,34999),('2-3',30000,34999),('5',35000,39999)):
        lab=p.replace('2-3','2--3')
        led(f'| {pre}:fr-est-{p} | Estimate, France, {lab} years: official pay by age of graphic, fashion and decoration designers, illustrators included (artapay:fr-465A), at the ages used in this book, for a {who}; the band of visual artists (artapay:fr-354A) covers all ages and is kept for 10 years | {a}; {b} | EUR a year | INSEE-BTS2023 | {D} |')
        cells('fr',[p],low=a,high=b,ledger=f'{pre}:fr-est-{p} artapay:fr-465A artapay:fr-354A',method='pay band of designers of the same age')
    led(f'| {pre}:fr-est-10 | Estimate, France, 10 years: pay band of visual artists on a payroll, all ages (artapay:fr-354A), the only band published for the group with the {who} | 40000; 49999 | EUR a year | INSEE-BTS2023 | {D} |')
    note('fr',f'Private employees: designers by age, then the band of all ages of visual artists, a small group in which INSEE counts the {who}.')
    t=e._get(); t=t.replace('artapay:fr-354A,','artapay:fr-354A, artapay:fr-465A,',1) if 'artapay:fr-465A' not in t else t; e._put(t)
S('comic-artist'); sub(r'France\s+is\s+the\s+only\s+published\s+band\s+of\s+the\s+small\s+official\s+group\s+in\s+which\s+INSEE\s+counts\s+comic\s+artists\.','France is the official pay of young designers; the cell at ten years is the only band of the small group in which INSEE counts comic artists.')
S('sculptor'); sub(r'France\s+is\s+the\s+only\s+band\s+published\s+for\s+the\s+small\s+official\s+group\s+with\s+the\s+sculptor;\s+the','France is the official pay of young designers and, at ten years, the only band published for the small group with the sculptor. The')
S('painter-and-fine-artist'); sub(r'France\s+is\s+the\s+only\s+band\s+published\s+for\s+the\s+small\s+official\s+group\s+with\s+the\s+painter\.','France is the official pay of young designers and, at ten years, the only band published for the small group with the painter.')
S('fashion-model')
for p in ('0','2-3'):
    led(f"| fashmod:fr-est-{p} | Estimate, France, {p.replace('2-3','2--3')} years: official pay of graphic, fashion and decoration designers aged 23 to 26 (artapay:fr-465A); the band of the group with the models (artapay:fr-354F) covers all ages and is kept for the later years | 30000; 34999 | EUR a year | INSEE-BTS2023 | {D} |")
    cells('fr',[p],low=30000,high=34999,ledger=f'fashmod:fr-est-{p} artapay:fr-465A artapay:fr-354F',method='pay band of young designers')
note('fr','Designers aged 23 to 26, then employees all year round in the official group of variety and circus artists, whose list names the model; one band for all ages.')
sub(r'France\s+is\s+the\s+official\s+pay\s+of\s+the\s+group\s+of\s+variety\s+artists,\s+in\s+which\s+INSEE\s+counts\s+models\.','France is the official pay of young designers, then that of the group of variety artists of all ages, in which INSEE counts models.')
t=e._get(); e._put(t.replace('artapay:fr-354F,','artapay:fr-354F, artapay:fr-465A,',1))
# --- 7. Netherlands: effects artist on the survey of the animator
S('visual-effects-artist'); copyrow('nl','animator')
f=f'{R}/data/pay/visual-effects-artist.csv'; t=open(f).read().replace('animat:nl-est','visuart:nl-est'); open(f,'w').write(t)
for p,v,m in (('0',24.5,'lowest quarter'),('2-3',27.95,'halfway from the lowest quarter to the median'),('5',31.4,'median'),('10',39.3,'highest quarter')):
    led(f"| visuart:nl-est-{p} | Estimate, Netherlands, {p.replace('2-3','2--3')} years: CBS hourly pay of authors and artists (artapay:nl-021), {m} of all ages, placed on the years by this book, as for the animator | {v} | EUR an hour | CBS-86355 | {D} |")
sub(r'The\s+Netherlands,\s+Spain,\s+Portugal\s+and\s+Brazil\s+show\s+the\s+pay\s+of\s+picture\s+and\s+film\s+editors,\s+the\s+nearest\s+job\s+with\s+published\s+pay\.','The Dutch survey covers authors and artists together, as for the animator. Spain, Portugal and Brazil show the pay of picture and film editors, the nearest job with published pay.')
t=e._get(); t=re.sub(r'artbpay:nl-omr-calc, artbpay:nl-omr-cam','artapay:nl-021, bizbpay:place, ststfi:nl-bi-week',t); e._put(t)
# --- 8. Brazil: sound engineer on the post of sound technician, like the live sound engineer
S('sound-engineer'); copyrow('br','live-sound-engineer'); e.unled('souneng:br-est')
t=e._get(); t=t.replace('souneng:br-est, ',''); t=re.sub(r'(\\begin\{measure\}.*?)artbpay:br-cg-rec',r'\1artbpay:br-sndtec, artbpay:br-tae',t,count=1,flags=re.S); e._put(t)
sub(r'The\s+United\s+States\s+shows\s+its\s+national\s+wages\s+and\s+Brazil\s+the\s+pay\s+at\s+hiring,\s+both\s+for\s+people\s+of\s+all\s+ages,\s+placed\s+on\s+the\s+years\s+by\s+this\s+book\.','The United States shows its national wages for people of all ages, placed on the years by this book, and Brazil the sound technicians of the federal universities.')
# --- 9. Spain: set designer in television only
S('set-designer'); cells('es',['10'],low=2125.69,high=2125.69,ledger='artbpay:es-av'); note('es','Agreement of the audiovisual production, set decorator in television.')
sub(r'Spain\s+the\s+minimum\s+of\s+a\s+decorator\s+in\s+television,\s+then\s+in\s+low-budget\s+films;\s+Portugal\s+the\s+steps\s+of\s+the\s+public\s+broadcaster\.\s+This\s+book\s+places\s+the\s+years\s+in\s+these\s+grades\.','Spain the minimum of a decorator in television; Portugal the scenography technicians of the public broadcaster. This book places the years in the French halls.')
# --- 10. sentences on what does not compare
S('lighting-designer');before_E("The British row does not compare with the West End minimum of the lighting technician (\\cref{ch:lighting-technician}).")
S('choreographer');before_E("The American and British rows do not compare with those of the dancer (\\cref{ch:dancer}), which rest on one ballet company and on the West End.")
S('dancer');before_E("These are single companies and large theatres, so the rows do not compare with those of the choreographer (\\cref{ch:choreographer}).")
S('theatre-director');before_E("The American row begins with the lowest tenth of all directors, the Spanish one covers venues and the Brazilian one universities, so they do not compare with the companies in the chapters on actors (\\cref{ch:actor}) and dancers (\\cref{ch:dancer}).")
S('conductor');before_E("These posts do not compare with the large orchestras in the chapter on orchestral musicians (\\cref{ch:orchestral-musician}).")
S('interior-designer');before_E("The Indian row is contract pay and does not compare with the basic public pay of the architect (\\cref{ch:architect}).")
S('architect');r('France shows official median bands\nby age.','France shows official median bands\nby age.') if False else None
sub(r'India\s+the\s+public\s+pay\s+level\s+for\s+posts\s+with\s+a\s+degree\.','India the public pay level for posts with a degree, without allowances.')
before_E("The Portuguese and Brazilian rows do not compare with the public scales of the urban designer (\\cref{ch:urban-designer}).")
S('landscape-architect');before_E("The Spanish agreement is that of gardening firms and does not compare with the engineering offices of the architect (\\cref{ch:architect}).")
S('art-director');before_E("The Spanish row does not compare with that of the graphic designer (\\cref{ch:graphic-designer}), which follows the printing trade.")
S('production-designer');sub(r'Portugal\s+is\s+the\s+public\s+scale\s+for\s+graduates,','Portugal is the level of directors at the public broadcaster,')
sub(r'India\s+posts\s+in\s+public\s+television\s+and\s+at\s+film\s+schools\.','India posts in public television and at a film school.')
t=e._get(); e._put(t.replace('scipay:pt-ts','artapay:pt-rtp-real, artbpay:pt-rtp-step'))
S('sound-designer');sub(r'India\s+takes\s+posts\s+in\s+public\s+television\s+and\s+at\s+film\s+schools\.','India takes posts in public television and at a film school.')
S('film-director');sub(r'India\s+takes\s+a\s+cameraman\s+who\s+plans\s+the\s+shoot,\s+then\s+teachers\s+of\s+directing\s+at\s+film\s+schools\.','India takes a cameraman who plans the shoot, then a production manager and teachers at a film school.')
S('film-and-tv-producer');sub(r'India\s+the\s+contract\s+post\s+of\s+production\s+manager\s+at\s+a\s+film\s+school\.','India the contract post of production manager at a film school, then teachers of producing.')
S('screenwriter')
e.done()
