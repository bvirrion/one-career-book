"""Pay fixes of half 13B, 2026-12-24 (rulings R1-R14). Run ONCE."""
import csv,re,io,os
R='.'
P=dict(photographer='photog',**{'camera-operator':'cameope','cinematographer':'cinema','film-and-video-editor':'filmedi','film-director':'filmdir','film-and-tv-producer':'filmpro','screenwriter':'screen','radio-and-tv-presenter':'radipre','documentary-maker':'documak','production-designer':'proddesi','sound-designer':'soundes','talent-agent':'taleage','drone-camera-operator':'dronope','lighting-technician':'lightec','sound-engineer':'souneng','stage-manager':'stagman','makeup-artist':'makeart','actor':'actor','dancer':'dancer','choreographer':'choreo','circus-artist':'circart','singer':'singer','musician':'musici','orchestral-musician':'orchmus','instrument-teacher':'insttea','composer':'compos','music-producer':'musipro','conductor':'conduc','theatre-director':'theadir','playwright':'playwr','opera-singer':'opersin','dj':'dj','live-sound-engineer':'liveeng','artist-manager':'artiman'})
PT=['0','2-3','5','10']
def num(v):
    s=('%.2f'%v).rstrip('0').rstrip('.'); return s
def setrow(slug,cc,note,cells,est,estval,unit,srckey='B13B-SHARED',period='month',per='12',year='2026',basis='base',only=None,extra=''):
    """cells: list of four (low,high,kind,method,ids) ; est: text of the est ledger row or None"""
    f=f'{R}/data/pay/{slug}.csv'; rows=list(csv.DictReader(open(f))); F=['cc','point','low','high','period','per_year','year','kind','basis','ledger','note','method']
    p=P[slug]
    for r in rows:
        if r['cc']!=cc: continue
        c=cells[PT.index(r['point'])]
        if c is None: continue
        lo,hi,k,m,ids=c[:5]; o=c[5] if len(c)>5 else {}
        r.update(low=num(lo),high=num(hi),period=o.get('period',period),per_year=o.get('per',per),year=o.get('year',year),kind=k,basis=basis,
                 ledger=((f'{p}:{cc}-est ' if k=='E' else '')+ids).strip(),method=m if k=='E' else '')
        if r['point']=='0' and note is not None: r['note']=note
    if note is not None:
        for r in rows:
            if r['cc']==cc: r['note']=note if r['point']=='0' else ''
    b=io.StringIO(); w=csv.DictWriter(b,F,lineterminator='\n'); w.writeheader(); w.writerows(rows); open(f,'w').write(b.getvalue())
    if est:
        L=f'{R}/sources/ledger/{slug}.md'; t=open(L).read()
        new=f'| {p}:{cc}-est | {est} | {estval} | {unit} | {srckey} | 2026-12-24 |'
        t,n=re.subn(rf'^\| {p}:{cc}-est \|.*$',lambda m:new,t,flags=re.M)
        if not n:
            t=t.rstrip('\n')+'\n'+new+'\n'
        open(L,'w').write(t); 
        if '| '+srckey+' |' not in t: print('NO SOURCE KEY',slug,srckey)
def J(v): return '; '.join(num(x) if a is None else x for x,a in [(y,None) if not isinstance(y,str) else (y,1) for y in v])
def rng(a,b): return f'{num(a)}-{num(b)}' if a!=b else num(a)
r0=lambda v:round(v/10)*10
# ---------- India
def ratio(slug_steps,base,at):   # steps: four (lo,hi) NL; base value at index `at`
    b=sum(slug_steps[at])/2; return [(r0(base*l/b),r0(base*h/b)) for l,h in slug_steps]
G=[(3449.57,)*2,(3624.20,3714.81),(3902.87,)*2,(4415.74,)*2]; Fs=[(3032.79,)*2,(3186.32,3265.98),(3431.32,)*2,(3882.23,)*2]; H10=5114.49
VI=[(3077,)*2,(3304,3417),(3644,)*2,(4194,)*2]; VII=[(3272,)*2,(3514,3635),(3877,)*2,(4451,)*2]; V=[(2897,)*2,(3075,3164),(3342,)*2,(3802,)*2]
VID=[(2817,)*2,(3060,3191),(3567,)*2,(4400,)*2]; ORK=[(3207,)*2,(3431,3543),(3779,)*2,(4124,)*2]
SR='artbpay:in-srfti'; NT='artbpay:in-nitttr'; DD='artbpay:in-dd-calc'
def IN(slug,note,cells,est): 
    setrow(slug,'in',note,cells,est,'; '.join(rng(c[0],c[1]) for c in cells),'INR a month')
s=ratio(G,75000,2); s[3]=(r0(75000*H10/3902.87),)*2
IN('film-and-tv-producer','Supervising producer of a film school, a contract that asks for five years as a producer; the other cells add the steps of the Dutch public broadcasters.',
 [(*s[0],'E','the producer at five years, less the Dutch steps','artbpay:in-supprod artbpay:nl-omr-calc'),(*s[1],'E','the producer at five years, less the Dutch steps','artbpay:in-supprod artbpay:nl-omr-calc'),(75000,75000,'S','','artbpay:in-supprod'),(*s[3],'E','the producer at five years, plus the Dutch steps','artbpay:in-supprod artbpay:nl-omr-calc')],
 'Estimate, India: supervising producer 75,000 at 5 years (artbpay:in-supprod); entry, 2--3 and 10 years by the steps of the Dutch producers, 3,449.57; 3,624.20 to 3,714.81; 3,902.87; 5,114.49 (artbpay:nl-omr, artbpay:nl-omr-calc), rounded to tens')
s=ratio(G,75000,2)
IN('film-director','The pay of a supervising producer at a film school, in place of a published figure for directors, with the steps of the Dutch public broadcasters.',
 [(*x,'E',m,'artbpay:in-supprod artbpay:nl-omr-calc') for x,m in zip(s,['the producer at five years, less the Dutch steps']*2+['supervising producer of a film school','the producer at five years, plus the Dutch steps'])],
 'Estimate, India: no pay of employed film directors found; supervising producer 75,000 at 5 years (artbpay:in-supprod), the other points by the steps of the Dutch scale G for directors (artbpay:nl-omr, artbpay:nl-omr-calc), rounded to tens')
u=lambda st:r0(70200*st[3][0]/st[2][0])
IN('cinematographer','Contract posts of public institutes, all in: a cameraman who also plans the production, then the videographer of a film school.',
 [(43500,43500,'E','cameraman who plans the production',NT),(70200,70200,'E','videographer of a film school',SR),(70200,70200,'E','videographer of a film school',SR),(u(G),u(G),'E','the videographer, plus the Dutch rise from five to ten years',SR+' artbpay:nl-omr-calc')],
 f'Estimate, India: entry the cameraman with three years who also plans the production (artbpay:in-nitttr); 2--3 and 5 years the videographer of the film school in Kolkata (artbpay:in-srfti); 10 years the same pay times 4,415.74 / 3,902.87, the rise of Dutch scale G (artbpay:nl-omr-calc)')
IN('film-and-video-editor','Assistant editor paid by the assignment at public television, 84 a year; then the editor of a film school, a contract post, all in.',
 [(24500,24500,'E','the most that 84 assignments a year give to an assistant',DD),(70200,70200,'S','',SR),(70200,70200,'S','',SR),(u(Fs),u(Fs),'E','the editor, plus the Dutch rise from five to ten years',SR+' artbpay:nl-omr-calc')],
 'Estimate, India: entry the ceiling of an editing assistant booked by the assignment at public television (artbpay:in-dd-calc); 10 years the editor of the film school in Kolkata, 70,200 (artbpay:in-srfti), times 3,882.23 / 3,431.32, the rise of Dutch scale F (artbpay:nl-omr-calc)')
IN('documentary-maker','Camera posts at public institutes, all in, in place of a published figure for documentary makers.',
 [(28500,28500,'E','camera operator, educational films',NT),(38500,43500,'E','camera operator who plans the shoot',NT),(70200,70200,'E','videographer of a film school',SR),(u(G),u(G),'E','the videographer, plus the Dutch rise from five to ten years',SR+' artbpay:nl-omr-calc')],
 'Estimate, India, posts of central institutes (artbpay:in-nitttr, in-srfti): cameraman without experience, with two to three years, videographer of a film school at 5 years; 10 years the same times 4,415.74 / 3,902.87, the rise of Dutch scale G (artbpay:nl-omr-calc)')
IN('production-designer','Graphics assistant of public television paid by the assignment, 84 a year; then the pay of the specialists on contract at a film school.',
 [(31500,31500,'E','graphics assistant, 84 assignments a year','artbpay:in-dd'),(70200,70200,'E','specialist of a film school',SR),(70200,70200,'E','specialist of a film school',SR),(u(VI),u(VI),'E','the specialist, plus the Dutch rise from five to ten years',SR+' artbpay:nl-td')],
 'Estimate, India: no pay of production designers found: entry graphics assistant of public television, 84 assignments at 4,500 (artbpay:in-dd) = 378,000 a year; 2--3 and 5 years the specialists of the film school in Kolkata (artbpay:in-srfti); 10 years the same times 4,194 / 3,644, the rise of Dutch scale VI (artbpay:nl-td)')
snd=lambda st:[(24500,24500,'E','assistant paid by the assignment, 84 a year',DD),(70200,70200,'E','sound recordist of a film school',SR),(70200,70200,'E','sound recordist of a film school',SR),(u(st),u(st),'E','the sound recordist, plus the Dutch rise from five to ten years',SR+' artbpay:nl-td')]
IN('sound-designer','Editing assistant paid by the assignment at public television, 84 a year; then the sound recordist of a film school, all in.',snd(VI),
 'Estimate, India: entry editing assistant of public television, 24,500 a month (artbpay:in-dd-calc); 2--3 and 5 years the sound recordist of the film school in Kolkata (artbpay:in-srfti); 10 years the same times 4,194 / 3,644, the rise of Dutch scale VI (artbpay:nl-td)')
c=snd(V); c[1]=(70200,70200,'S','',SR); c[2]=c[1]
IN('sound-engineer','Assistant paid by the assignment at public television, 84 a year; then the sound recordist of a film school, a contract post, all in.',c,
 'Estimate, India: entry the lower rate of an assistant booked by the assignment at public television (artbpay:in-dd-calc), as for the sound designer; 10 years the sound recordist of the film school in Kolkata, 70,200 (artbpay:in-srfti), times 3,802 / 3,342, the rise of Dutch scale V (artbpay:nl-td)')
IN('music-producer','The row of the sound engineer: assistant at public television, then sound recordist of a film school.',snd(V),
 'Estimate, India: the row of the sound engineer: assistant by the assignment at public television (artbpay:in-dd-calc), sound recordist of the film school in Kolkata (artbpay:in-srfti), at 10 years times 3,802 / 3,342, the rise of Dutch scale V (artbpay:nl-td)')
IN('live-sound-engineer',None,[(24500,24500,'E','assistant paid by the assignment, 84 a year',DD),(35000,35000,'E','assistant by the assignment, higher rate',DD),(70200,70200,'E','sound recordist',SR),(75000,75000,'E','technical coordinator','artbpay:in-nsd-brm')],
 'Estimate, India: entry and 2--3 years the two rates of an assistant booked by the assignment at public television (artbpay:in-dd-calc); 5 years the sound recordist of the film school in Kolkata (artbpay:in-srfti); 10 years the technical coordinator of a theatre festival (artbpay:in-nsd-brm)')
IN('stage-manager',None,[(24500,24500,'E','assistant paid by the assignment, 84 a year',DD),(35000,35000,'E','assistant by the assignment, higher rate',DD),(61240,61240,'E','shooting coordinator','artbpay:in-ftii-rec'),(75000,75000,'E','technical coordinator of a festival','artbpay:in-nsd-brm')],
 'Estimate, India, contract posts of public institutes: entry and 2--3 years the two rates of an assistant booked by the assignment (artbpay:in-dd-calc); 5 years shooting coordinator of a film school (artbpay:in-ftii-rec); 10 years technical coordinator of a theatre festival (artbpay:in-nsd-brm)')
s=ratio(Fs,35000,1)
IN('screenwriter','Copy editor in a news unit of the public broadcaster, who needs three years in the media, with the steps of the Dutch broadcasters.',
 [(*s[0],'E','the copy editor, less the Dutch steps','artbpay:in-copy artbpay:nl-omr-calc'),(35000,35000,'E','copy editor','artbpay:in-copy'),(*s[2],'E','the copy editor, plus the Dutch steps','artbpay:in-copy artbpay:nl-omr-calc'),(*s[3],'E','the copy editor, plus the Dutch steps','artbpay:in-copy artbpay:nl-omr-calc')],
 'Estimate, India: copy editor of the public broadcaster, 35,000 at 2--3 years (artbpay:in-copy); the other points by the steps of Dutch scale F, 3,032.79; 3,226.15 (middle of 2 and 3 years); 3,431.32; 3,882.23 (artbpay:nl-omr-calc), rounded to tens')
s=ratio(VII,35000,1)
IN('playwright','Copy editor in a news unit of the public broadcaster, who needs three years in the media, with the steps of the Dutch theatres.',
 [(*s[0],'E','the copy editor, less the Dutch steps','artbpay:in-copy artbpay:nl-td'),(35000,35000,'E','copy editor','artbpay:in-copy'),(*s[2],'E','the copy editor, plus the Dutch steps','artbpay:in-copy artbpay:nl-td'),(*s[3],'E','the copy editor, plus the Dutch steps','artbpay:in-copy artbpay:nl-td')],
 'Estimate, India: copy editor of the public broadcaster, 35,000 at 2--3 years (artbpay:in-copy); the other points by the steps of Dutch scale VII, 3,272; 3,574.50 (middle); 3,877; 4,451 (artbpay:nl-td), rounded to tens')
s=ratio(VI,50000,2)
IN('actor','Repertory company of the national drama school, which asks for five years of practice: grade B, then grade A; the first cells take off the Dutch steps.',
 [(*s[0],'E','grade B of the company, less the Dutch steps','artbpay:in-nsd-rep artbpay:nl-td'),(*s[1],'E','grade B of the company, less the Dutch steps','artbpay:in-nsd-rep artbpay:nl-td'),(50000,55000,'S','','artbpay:in-nsd-rep'),(55000,60000,'S','','artbpay:in-nsd-rep')],
 'Estimate, India: lowest pay of grade B of the repertory company, 50,000 with five years of practice (artbpay:in-nsd-rep), times 3,077 / 3,644 at entry and 3,304 to 3,417 / 3,644 at 2--3 years, the steps of Dutch scale VI (artbpay:nl-td)')
s=[(r0(50000*l/3644),r0(50000*h/3644)) for l,h in [(3077,3077),(3514,3635),(3877,3877),(4451,4451)]]
IN('theatre-director','The pay of an actor of the national repertory company, times the Dutch ratios between director and actor.',
 [(*x,'E','actor of the national repertory company, times the Dutch ratio of the two jobs','artbpay:in-nsd-rep artbpay:nl-td') for x in s],
 'Estimate, India: no salary of a stage director found: actor of grade B of the national repertory company, 50,000 at 5 years (artbpay:in-nsd-rep), times the Dutch monthly pay of directors, 3,077; 3,514 to 3,635; 3,877; 4,451, over that of an actor at 5 years, 3,644 (artbpay:nl-td)')
KK='musici:in-kk'
s=ratio(ORK,30000,3); m1='the accompanist at ten years, less the steps of Dutch orchestras'
mus=[(*x,'E',m1,KK+' artbpay:nl-ork') for x in s]
c=list(mus); c[3]=(30000,30000,'S','',KK)
IN('musician','Drum player who accompanies the classes and concerts of the national institute of Kathak dance, a contract that asks for eight to ten years on stage.',c,
 'Estimate, India: accompanist of the national institute of Kathak dance, 30,000 at 10 years (musici:in-kk), times 3,207; 3,431 to 3,543; 3,779 over 4,124, the steps of the Dutch orchestras (artbpay:nl-ork), rounded to tens')
for sl,w in (('singer','singers'),('orchestral-musician','orchestra players'),('opera-singer','opera singers')):
    c=list(mus); c[3]=(30000,30000,'E','musician of a national dance institute',KK)
    IN(sl,f'A musician of the national institute of Kathak dance, in place of a published figure for {w}.',c,
     f'Estimate, India: no salary of {w} found: musician of the national institute of Kathak dance, 30,000 with eight to ten years on stage (musici:in-kk); the earlier points by the steps of the Dutch orchestras, 3,207; 3,431 to 3,543; 3,779 over 4,124 (artbpay:nl-ork)')
s=ratio(VID,30000,3)
for sl,w in (('dancer','dancers'),('circus-artist','circus artists')):
    c=[(*x,'E','musician of a national dance institute, less the Dutch steps',KK+' artbpay:nl-td') for x in s]; c[3]=(30000,30000,'E','musician of a national dance institute',KK)
    IN(sl,f'A musician on contract at the national institute of Kathak dance, in place of a published figure for {w}.',c,
     f'Estimate, India: no salary of {w} found: musician of the national institute of Kathak dance, 30,000 with eight to ten years on stage (musici:in-kk); the earlier points by the steps of the Dutch dancers, 2,817; 3,060 to 3,191; 3,567 over 4,400 (artbpay:nl-td)')
s=[(r0(30000*l/4400),r0(30000*h/4400)) for l,h in VII]
IN('choreographer','A musician on contract at the national institute of Kathak dance, times the Dutch ratios between choreographer and dancer.',
 [(*x,'E','musician of a national dance institute, times a Dutch ratio',KK+' artbpay:nl-td') for x in s],
 'Estimate, India: no salary of choreographers found: musician of the national institute of Kathak dance, 30,000 at 10 years (musici:in-kk), times the Dutch pay of choreographers, 3,272; 3,514 to 3,635; 3,877; 4,451, over that of a dancer at 10 years, 4,400 (artbpay:nl-td)')
IN('composer','Band master on contract at a military boarding school, all in, in place of a published salary of composers.',[(40880,40880,'E','band master of a school','conduc:in-band')]*4,
 'Estimate, India: no salary of composers found: band master on contract at a military boarding school (conduc:in-band), as in the chapter on conductors; the notice has no step for experience')
# new ledger row
L='sources/ledger/musician.md'; t=open(L).read()
t=t.rstrip('\n')+'\n| musici:in-kk | India, Kathak Kendra, New Delhi, the national institute of Kathak dance under the Ministry of Culture: tabla player on contract from November 2025 to 15 May 2026, two posts, 30,000 a month all in; class 12, diploma or training in tabla, at least 8 to 10 years on stage as accompanist in Kathak; age 35 to 45 | 30000; 8-10; 35-45 | INR a month; years; age | IN-KK-TAB | 2026-12-24 |\n'
open(L,'w').write(t)
# ---------- United States
def US(slug,vals,src,note,est,period='year',per='',ids=None):
    M=['lowest tenth of all ages','lowest quarter of all ages','median of all ages','highest quarter of all ages']
    setrow(slug,'us',note,[(v,v,'E',m,ids or src) for v,m in zip(vals,M)],est,'; '.join(num(v) for v in vals),'USD an hour' if period=='hour' else 'USD a year',period=period,per=per,year='2025')
q=lambda who,src,v:f'Estimate, United States, {who} ({src}): entry the 10th percentile {num(v[0])}; 2--3 years the 25th {num(v[1])}; 5 years the median {num(v[2])}; 10 years the 75th {num(v[3])}; placing as in every chapter of the book'
def us(slug,who,src,v,note,**k): US(slug,v,src,note,q(who,src,v),**k)
T=', all ages: lowest tenth, lowest quarter, median, highest quarter.'
us('cinematographer','camera operators','artbpay:us-lw-cam',[38520,50920,74990,106660],'National wages of employed camera operators, cinematographers included'+T)
us('screenwriter','writers and authors on a payroll','artapay:us-lw-wri',[44310,58230,76910,101950],'National wages of employed writers and authors, writers for the screen among them'+T)
us('talent-agent','agents and business managers of artists, performers and athletes','taleage:us-wage',[48010,63670,82890,146430],'National wages of employed agents and business managers of artists and athletes'+T)
us('artist-manager','agents and business managers of artists, performers and athletes','taleage:us-wage',[48010,63670,82890,146430],'National wages of employed agents and business managers of artists and athletes'+T)
us('makeup-artist','make-up artists of theatre and performance','artbpay:us-lw-mua',[23360,34530,97150,143230],'National wages of employed make-up artists of theatre and performance'+T)
us('circus-artist','entertainers and performers, all other','artbpay:us-lw-oth',[14.48,17.17,18.82,29.83],'National wages of employed entertainers and performers in all other jobs, read as a full-time year'+T,period='hour',per='2080')
us('dancer','dancers','artbpay:us-lw-dan',[14.88,17.23,24.80,38.36],'National hourly wages of employed dancers, read as a full-time year of 2,080 hours'+T,period='hour',per='2080')
us('instrument-teacher','self-enrichment teachers','insttea:us-wage',[14.45,17.49,22.50,30.39],'National wages of employed teachers of courses outside school, among them music teachers, read as a full-time year'+T,period='hour',per='2080')
us('dj','disc jockeys except radio','dj:us-lwp',[13.50,16.91,21.61,37.50],'National wages of employed disc jockeys, radio excluded, read as a full-time year'+T,period='hour',per='2080')
# ---------- Netherlands, group percentiles
def NL(slug,v,cbs,who):
    v=[v[0],(v[0]+v[1])/2,v[1],v[2]]; M=['lowest quarter of the group','halfway from the lowest quarter to the median','median of the group','highest quarter of the group']
    setrow(slug,'nl',None,[(x,x,'E',m,cbs) for x,m in zip(v,M)],f'Estimate, Netherlands, {who}, employees of all ages ({cbs}): entry the lowest quarter; 2--3 years halfway to the median; 5 years the median; 10 years the highest quarter; 40 hours in 52 weeks','; '.join(num(x) for x in v),'EUR an hour','CBS-86355','hour','2080','2025')
A=[19.8,26.2,34.4]
NL('photographer',A,'photog:nl-cbs','artistic and cultural specialists'); NL('drone-camera-operator',A,'dronope:nl-cbs','artistic and cultural specialists'); NL('music-producer',A,'musipro:nl-cbs','artistic and cultural specialists')
NL('composer',[24.5,31.4,39.3],'compos:nl-cbs','authors and artists')
ids='artbpay:nl-np artbpay:nl-np-jobs'
setrow('talent-agent','nl','Agreement of the theatres and concert halls, programming staff, as for artist managers; holiday pay left out.',[(2421.01,2421.01,'E','assistant, scale 4',ids),(2756.50,2839.37,'E','programming worker, scale 5, steps 2 and 3',ids),(3347.10,3347.10,'E','all-round worker, scale 6, step 5',ids),(3850.11,3850.11,'E','all-round worker, scale 6, step 10',ids)],
 'Estimate, Netherlands: no pay of agents found; programming staff of the theatres and concert halls, who deal with impresarios and contracts (artbpay:nl-np, artbpay:nl-np-jobs), the row of the artist manager: assistant scale 4, start; programming worker scale 5, steps 2 and 3; all-round worker scale 6, steps 5 and 10','2421.01; 2756.50-2839.37; 3347.10; 3850.11','EUR a month')
setrow('musician','nl','Hourly pay advised for jazz and world music by stage of career, 36 hours a week all year, at the prices of 2024; the first cell is the legal minimum of 2026.',[(14.99,14.99,'E','legal minimum in place of the advised pay of 2024','minw:nl-hour',dict(period='hour',per='1872',year='2026')),None,None,None],
 'Estimate, Netherlands, entry: the advised pay of the starting stage, 13.27 an hour in 2024 (artbpay:nl-jazz), is below the legal minimum of 2026, 14.99 (minw:nl-hour), which replaces it: 1,872 hours = 28,061.28','28061.28','EUR a year')
rows=open('data/pay/documentary-maker.csv').read()
rows=re.sub(r'^nl,10,.*$','nl,10,4415.74,4415.74,month,12,2026,A,base,artbpay:nl-omr artbpay:nl-omr-calc artbpay:nl-omr-jobs artbpay:nl-omr-extra artbpay:nl-omr-step,,',rows,flags=re.M); open('data/pay/documentary-maker.csv','w').write(rows)
# ---------- United Kingdom
def UK(slug,v,M,src,note,who):
    setrow(slug,'uk',note,[None if x is None else (x,x,'E',m,src) for x,m in zip(v,M)],f'Estimate, United Kingdom, {who}, full-time employees of all ages: '+'; '.join(f'{p} years the {m}' for p,x,m in zip(['0','2--3','5','10'],v,M) if x)+'; placing as in every chapter of the book','; '.join(num(x) for x in v if x),'GBP a year','ONS-ASHE-T14','year','','2025')
def addsrc(slug,cid,q,val):
    L=f'sources/ledger/{slug}.md'; t=open(L).read(); t2,n=re.subn(rf'^\| {re.escape(cid)} \|.*$',lambda m:f'| {cid} | {q} | {val} | GBP a year | ONS-ASHE-T14 | 2026-12-24 |',t,flags=re.M); assert n==1,(slug,cid); open(L,'w').write(t2)
D=[29516.1,34960.2,45528.6,52584.4]; MD=['lowest tenth','lowest quarter','median','seventh decile']
for s_ in ('film-director','film-and-tv-producer','radio-and-tv-presenter','documentary-maker','production-designer'):
    c_=P[s_]+':uk-ashe'
    addsrc(s_,c_,'United Kingdom, ASHE 2025, SOC 3416, arts officers, producers and directors, full-time, gross a year: lowest tenth 29,516.1; lowest quarter 34,960.2; median 45,528.6; seventh decile 52,584.4 (highest quarter not published)','29516.1; 34960.2; 45528.6; 52584.4')
    UK(s_,D,MD,c_,None,'arts officers, producers and directors ('+c_+')')
UK('music-producer',D,MD,'filmdir:uk-ashe',None,'arts officers, producers and directors (filmdir:uk-ashe)')
C=[25880.2,26775.3,32566.9,35310.5]; MC=['lowest fifth','lowest quarter','median','sixth decile']
for s_ in ('camera-operator','cinematographer','drone-camera-operator','sound-designer','photographer','film-and-video-editor'):
    c_=P[s_]+':uk-ashe'
    addsrc(s_,c_,'United Kingdom, ASHE 2025, SOC 3417, photographers, audio-visual and broadcasting equipment operators, 18,000 jobs, full-time, gross a year: second decile 25,880.2; lowest quarter 26,775.3; median 32,566.9; sixth decile 35,310.5, the highest published (lowest tenth and highest quarter not published)','25880.2; 26775.3; 32566.9; 35310.5')
    v=list(C)
    if s_=='photographer': v=[None,C[1],C[2],None]
    if s_=='film-and-video-editor': v[3]=None
    UK(s_,v,MC,c_,None,'photographers, audio-visual and broadcasting equipment operators ('+c_+')')
W=[30639.6,32027.3,39331.0,45946.6]
for s_ in ('screenwriter','playwright'):
    c_=P[s_]+':uk-ashe'
    addsrc(s_,c_,'United Kingdom, ASHE 2025, SOC 3412, authors, writers and translators, full-time, gross a year: second decile 30,639.6; lowest quarter 32,027.3; median 39,331.0; seventh decile 45,946.6 (lowest tenth and highest quarter not published)','30639.6; 32027.3; 39331.0; 45946.6')
    UK(s_,W,['lowest fifth','lowest quarter','median','seventh decile'],c_,None,'authors, writers and translators ('+c_+')')
# ---------- France, Spain, Saudi Arabia
SM='minw:fr-smic'
setrow('singer','fr','Agreement of the private venues: backing singer, raised to the legal minimum; soloist in small halls; then singer in a cabaret, small and large.',[(1897.35,1897.35,'E','legal minimum in place of a lower rate',SM),None,(2863.58,2863.58,'E','singer in a cabaret of about 300 seats assumed','artbpay:fr-cab'),(3045.71,3045.71,'E','singer in a larger cabaret assumed','artbpay:fr-cab')],
 'Estimate, France: entry the legal minimum (minw:fr-smic), since the rate of the backing singer, 1,867.02 (artbpay:fr-prv-song), is lower; 5 and 10 years the singer in a cabaret of about 300 seats and in a larger one (artbpay:fr-cab), sizes placed on years by this book','1897.35; 2863.58; 3045.71','EUR a month')
setrow('circus-artist','fr',None,[None,None,(2863.58,2863.58,'E','act in a cabaret of about 300 seats assumed','artbpay:fr-cab'),(3106.09,3106.09,'E','act in a larger cabaret assumed','artbpay:fr-cab')],
 'Estimate, France: 5 and 10 years a variety act in a cabaret of about 300 seats and in a larger one (artbpay:fr-cab), sizes placed on years by this book','2863.58; 3106.09','EUR a month')
setrow('instrument-teacher','fr','Municipal music school or conservatoire, second of three grades, 20 teaching hours a week; bonuses left out; the first cells are raised to the legal minimum.',[(1897.35,1897.35,'E','legal minimum in place of a lower step',SM+' insttea:fr-atea'),(1897.35,1897.35,'E','legal minimum in place of a lower step',SM+' insttea:fr-atea'),None,None],
 'Estimate, France: the first steps of the scale, 1,850.97 and 1,890.35 (insttea:fr-atea), are below the legal minimum of 2026 (minw:fr-smic), which replaces them','1897.35','EUR a month')
setrow('actor','es',None,[(1221,1221,'E','legal minimum of 2026 in place of the rate of 2025','minw:es-smi artbpay:es-actm',dict(per='14')),None,None,None],
 'Estimate, Spain, entry: the lowest rate of the agreement of 2025 (artbpay:es-actm) is below the legal minimum of 2026 (minw:es-smi), which replaces it','1221','EUR a month, 14 payments')
setrow('musician','fr','Agreements of subsidised and private companies: permanent post in current music, then a musical, then short contracts.',[None,None,(3049.15,3049.15,'E','musician in a musical assumed','artbpay:fr-prv-song'),(3123.31,3123.31,'E','rate of short contracts assumed','artbpay:fr-mus')],
 'Estimate, France: 5 years the monthly minimum in a musical or an orchestra of more than ten players (artbpay:fr-prv-song), 10 years that of short contracts in current music (artbpay:fr-mus); kinds of contract placed on years by this book','3049.15; 3123.31','EUR a month')
f='data/pay/circus-artist.csv'; t=open(f).read()
t=t.replace('uk,10,43087.2,43087.2,year,,2025,A,base,circart:uk-calc artbpay:uk-eq-solt,,','uk,10,43087.2,43087.2,year,,2025,E,base,circart:uk-calc artbpay:uk-eq-solt,,"theatre of 800 to 1,099 seats assumed"'); open(f,'w').write(t)
L='sources/ledger/musician.md'; t=open(L).read()
t=t.replace('| UK-PRO-MUS |','| IN-KK-TAB | Kathak Kendra, New Delhi, walk-in interview for tabla players, 18 November 2025 | https://www.kathakkendra.in/_files/ugd/9d89bd_ccf400c2e8284c8a995c924ef9919b8c.pdf |\n| UK-PRO-MUS |',1); open(L,'w').write(t)
# photographer, Saudi Arabia: grade 5, as the camera operator
g5={r['point']:r for r in csv.DictReader(open('data/pay/camera-operator.csv')) if r['cc']=='sa'}
f='data/pay/photographer.csv'; rows=list(csv.DictReader(open(f)))
for r in rows:
    if r['cc']=='sa': r['low'],r['high']=g5[r['point']]['low'],g5[r['point']]['high']; r['ledger']=r['ledger'].replace('sa-g6','sa-g5'); r['method']=r['method'].replace('grade 6','grade 5')
b=io.StringIO(); w=csv.DictWriter(b,rows[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(rows); open(f,'w').write(b.getvalue())
L='sources/ledger/photographer.md'; t=open(L).read()
for p_,v_ in (('0','5240'),('2-3','5770-6035'),('5','6565'),('10','7890')):
    m=re.search(rf'^\| photog:sa-est-{p_} \|.*$',t,re.M); c=m[0].split('|'); c[2]=c[2].replace('grade 6','grade 5').replace('sa-g6','sa-g5'); c[3]=f' {v_} '; t=t[:m.start()]+'|'.join(c)+t[m.end():]
open(L,'w').write(t)
