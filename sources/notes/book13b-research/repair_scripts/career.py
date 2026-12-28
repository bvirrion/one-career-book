import csv,io,re
R='/home/bvirrion/repositories/one-course/one-career-book/'
D='2026-12-23'
STD={
'INSEE-BTS2023':'| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv | data/derived/PAY_DATA.md |',
'CBS-86355':'| CBS-86355 | CBS StatLine 86355, hourly pay by occupation (BRC 2014), 2025, via data/derived/nl_cbs_86355.csv | data/derived/PAY_DATA.md |',
'ONS-ASHE-T14':'| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv | data/derived/PAY_DATA.md |',
'ONS-ASHE-T20':'| ONS-ASHE-T20 | ONS, Annual Survey of Hours and Earnings 2025, Table 20 (occupation by age), via data/derived/uk_ashe2025r_t20.csv | data/derived/PAY_DATA.md |',
'INE-EES-OCC':'| INE-EES-OCC | INE, Encuesta de Estructura Salarial 2022, by occupation, via data/derived/es_ine_ees2022_occ.csv | data/derived/PAY_DATA.md |',
'INE-EES-AGE':'| INE-EES-AGE | INE, Encuesta de Estructura Salarial 2022, by age, via data/derived/es_ine_ees2022_age.csv | data/derived/PAY_DATA.md |',
'B13B-SHARED':'| B13B-SHARED | rows of other ledgers named in the quantity column | sources/ledger/study-13b-pay.md |'}
P=['0','2-3','5','10']
def f(x): return ('%.2f'%x).rstrip('0').rstrip('.') if isinstance(x,float) else str(x)
class C:
    def __init__(s,slug,pre,no,name,codes,intro=''):
        s.slug,s.pre,s.no,s.name,s.codes,s.intro=slug,pre,no,name,codes,intro; s.src=[];s.rows=[];s.csv=[];s.keys=[]
    def source(s,k,t,u): s.src.append(f'| {k} | {t} | {u} |'); s.keys.append(k)
    def row(s,i,q,v,u,k): s.rows.append((i,f'| {s.pre}:{i} | {q} | {v} | {u} | {k} | {D} |',k))
    # one pay line; vals = 4 items: number or (low,high); kinds str or list; leds list/str; methods list/str
    def pay(s,cc,vals,period,py,year,kinds,leds,note='',methods=''):
        ex=lambda x:x if isinstance(x,list) else [x]*4
        kinds,leds,methods,years=ex(kinds),ex(leds),ex(methods),ex(year)
        for p,v,k,l,m,y in zip(P,vals,kinds,leds,methods,years):
            lo,hi=v if isinstance(v,tuple) else (v,v)
            l=' '.join(w if ':' in w else s.pre+':'+w for w in l.split())
            s.csv.append([cc,p,f(lo),f(hi),period,py if period!='year' else '',y,k,'base',l,note if p=='0' else '',m if k=='E' else ''])
    # standard estimates
    def idn(s,g,why):
        T={'3a':('scipay:id-pns3','III/a, III/a, III/a and III/b, III/b and III/c',[2785700,2873500,(2964000,3089300),(3390500,3533900)]),
           '2c':('scipay:id-pns2c','II/c with a three-year diploma',[2485900,2564200,2645000,2902800]),
           '2a':('scipay:id-pns2a','II/a after upper secondary school',[2184000,2288200,2360300,2511300]),
           '3b':('scipay:id-pns3b','III/b with a master\'s degree',[2903600,2995000,(3089300,3220000),(3533900,3683400)])}[g]
        for p,v in zip(P,T[2]):
            vv=v if not isinstance(v,tuple) else f'{v[0]}-{v[1]}'
            s.row('id-est-'+p,f'Estimate, Indonesia {p} years: no published pay found; civil-service basic pay, grades {T[1]} ({T[0]}), {why}',vv,'IDR a month','B13B-SHARED')
        s.pay('id',T[2],'month',12,2024,'E',[f'id-est-{p} {T[0]}' for p in P],f'Basic pay of a civil servant, in place of a published figure for {s.name}; allowances left out.','civil-service scale assumed')
    def sa(s,g,why):
        G={1:[3000,3270,3405,3675,4350],2:[3430,3760,3925,4255,5080],3:[3945,4325,4515,4895,5845],4:[4530,4990,5220,5680,6830],5:[5240,5770,6035,6565,7890],6:[6065,6675,6980,7590,9115],7:[7010,7740,8105,8835,10660],8:[8010,8840,9255,10085,12160],9:[9275,10215,10685,11625,13975]}[g]
        v=[G[0],(G[1],G[2]),G[3],G[4]]
        for p,x,st in zip(P,v,['1','3 and 4','6','11']):
            xx=x if not isinstance(x,tuple) else f'{x[0]}-{x[1]}'
            s.row('sa-est-'+p,f'Estimate, Saudi Arabia {p} years: no published pay found; general civil-service scale, grade {g}, step {st} (scipay:sa-g{g}), {why}',xx,'SAR a month','B13B-SHARED')
        s.pay('sa',v,'month',12,2025,'E',[f'sa-est-{p} scipay:sa-g{g}' for p in P],f'General scale of the public service, in place of a published figure for {s.name}.',f'grade {g} of the general scale assumed')
    def us(s,bls,p10,med,per,who):
        q=round(p10+0.5056*(med-p10),2 if per=='hour' else 0); t=round(med*1.0745,2 if per=='hour' else 0)
        if per!='hour': q,t=int(q),int(t)
        u='USD an hour' if per=='hour' else 'USD a year'
        s.row('us-est',f'Estimate, United States ({bls}, hosp:us-years): entry the tenth percentile {p10}; 2--3 years {p10} + 0.5056 x {f(round(med-p10,2))} = {q}; 5 years the median {med}; 10 years {med} x 1.0745 = {t}',f'{p10}; {q}; {med}; {t}',u,'B13B-SHARED')
        s.pay('us',[p10,q,med,t],per,2080 if per=='hour' else '',2025,'E',f'us-est {bls} hosp:us-years',f'National wages of employed {who}'+(', read as a full-time year.' if per=='hour' else '.'),['10th percentile','between the 10th percentile and the median','median','the median times the Dutch 5-to-10-year rise'])
    def nl(s,brc,p25,med,p75,note):
        q=round(p25+0.5056*(med-p25),2); t=round(med*1.0745,2)
        s.row('nl-cbs',f'Netherlands, employees 2025, {brc}, hourly pay: lower quartile, median, upper quartile',f'{p25}; {med}; {p75}','EUR an hour','CBS-86355')
        s.row('nl-est',f'Estimate, Netherlands, from {s.pre}:nl-cbs: entry the lower quartile; 2--3 years {p25} + 0.5056 x {f(round(med-p25,2))} = {q} (ststfi:nl-share); 5 years the median; 10 years {med} x 1.0745 = {t} (ststfi:nl-r)',f'{p25}; {q}; {med}; {t}','EUR an hour','CBS-86355')
        s.pay('nl',[p25,q,med,t],'hour',2080,2025,'E',['nl-est nl-cbs','nl-est nl-cbs ststfi:nl-share','nl-est nl-cbs','nl-est nl-cbs ststfi:nl-r'],note,['lower quartile of the group','between the lower quartile and the median','median of the group','the median times the Dutch 5-to-10-year rise'])
    def uk(s,soc,vals,names,note):
        s.row('uk-ashe',f'United Kingdom, ASHE 2025, SOC {soc}, full-time, gross a year: '+'; '.join(f'{n} {v}' for n,v in zip(names,vals)),'; '.join(map(str,vals)),'GBP a year','ONS-ASHE-T14')
        r=[round(v) for v in vals]
        s.row('uk-est',f'Estimate, United Kingdom, from {s.pre}:uk-ashe: entry, 2--3, 5 and 10 years at '+', '.join(names),'; '.join(map(str,r)),'GBP a year','ONS-ASHE-T14')
        s.pay('uk',r,'year','',2025,'E','uk-est uk-ashe',note,names)
    def save(s):
        used={k for _,_,k in s.rows}
        L=[f'# Ledger --- {s.name} (prefix `{s.pre}`), Book 13, no. {s.no} of half B, written {D}','',f'Pay counts from the first paid post in the job. Shared rows: study-13b-pay.md (`artbpay`), study-13b-schools.md (`artbsch`), study-sciences-pay.md (`scipay`), study-science-degrees.md (`scideg`), study-us-bls-9-14.md (`bls`), study-hospitality-pay.md (`hosp`).',f'Codes (not printed): {s.codes}.']
        if s.intro: L.append(s.intro)
        L+=['','## Sources','','| key | source | URL |','|---|---|---|']+s.src+[v for k,v in STD.items() if k in used]
        miss=used-set(s.keys)-set(STD); assert not miss,miss
        for k in s.keys:
            if k not in used: print('unused source',k)
        L+=['','## Rows','','| id | quantity | value | unit | source | accessed |','|---|---|---|---|---|---|']+[r for _,r,_ in s.rows]
        open(R+f'sources/ledger/{s.slug}.md','w').write('\n'.join(L)+'\n')
        with open(R+f'data/pay/{s.slug}.csv','w',newline='') as fh:
            w=csv.writer(fh,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')); w.writerows(s.csv)
        ids=[]; 
        for r in s.csv:
            for i in r[9].split():
                if i not in ids: ids.append(i)
        own={s.pre+':'+i for i,_,_ in s.rows}
        bad=[i for i in ids if i.startswith(s.pre+':') and i not in own]; assert not bad,bad
        n=sum(r[7]=='E' for r in s.csv)
        import subprocess; o=subprocess.run(['python3','tools/pay_table.py',s.slug],cwd=R,capture_output=True,text=True); print((o.stdout+o.stderr).strip()[-300:]) if '10 of 10' not in o.stdout or o.returncode else None
        print('cells',len(s.csv),'E',n); open(R.replace(R,'/tmp/claude-1000/s/970553487341/scratchpad/book13b/')+f'ids_{s.slug}.txt','w').write(', '.join(ids))
def shared(which,src=[],rows=[]):
    p=R+f'sources/ledger/study-13b-{which}.md'; t=open(p).read()
    for k,a,u in src:
        if f'| {k} |' not in t: t=t.replace('\n\n## Rows',f'\n| {k} | {a} | {u} |\n\n## Rows',1)
    pre={'pay':'artbpay','schools':'artbsch'}[which]
    for i,q,v,u,k in rows:
        assert f'| {pre}:{i} |' not in t,i; assert f'| {k} |' in t,k
        t=t.rstrip('\n')+f'\n| {pre}:{i} | {q} | {v} | {u} | {k} | {D} |\n'
    open(p,'w').write(t)
