#!/usr/bin/env python3
"""pay2.py <spec.json>: second-run pay generator for Book 1 (official tables + proxy estimates).
Writes data/pay/<slug>.csv and appends pay rows to sources/ledger/<slug>.md (which must exist with a Sources table
and a '## Rows' table). Spec keys:
 slug, p (prefix), uk {soc,title,grp}, es {sub}, fr {pcs}, nl {brc}, us {p10,p50,ids,label}, proxy {slug,name,ratio,ratio_id},
 rows {cc: [[point,lo,hi,period,per_year,year,kind,basis,ids,note,method],...]} overriding a country.
"""
import csv, json, math, os, re, sys
R='/home/bvirrion/repositories/one-course/one-career-book'; D=R+'/data/derived/'
DATE='2026-12-12'
ORDER=['fr','nl','es','pt','br','in','id','sa','us','uk']; PTS=['0','2-3','5','10']
NLSHARE=('ststfi:nl-share',0.5056); NLR=('ststfi:nl-r',1.0745)
def sig3(x):
    if x==0: return 0
    d=2-int(math.floor(math.log10(abs(x)))); v=round(x,d); return int(v) if d<=0 else v
def r10(x): return int(round(x,-1))
def fmt(x): return '{:,}'.format(int(round(x))) if float(x).is_integer() or x>100 else ('%g'%x)
spec=json.load(open(sys.argv[1])); slug=spec['slug']; p=spec['p']
rows={}; led=[]
def L(sfx,q,v,u,src): led.append('| %s:%s | %s | %s | %s | %s | %s |'%(p,sfx,q,v,u,src,DATE))
# ---------- UK
if 'uk' in spec:
    u=spec['uk']; soc=u['soc']; grp=u.get('grp',soc[:2])
    t14={(r['soc2020'],r['basis']):r for r in csv.DictReader(open(D+'uk_ashe2025r_t14.csv'))}
    if 'median' in u: occ=float(u['median']); jobs=''
    else: occ=float(t14[(soc,'full-time')]['median']); jobs=t14[(soc,'full-time')]['jobs_k']
    gall=float(t14[(grp,'full-time')]['median'])
    t20={(r['age'],r['soc2020']):r for r in csv.DictReader(open(D+'uk_ashe2025r_t20.csv'))}
    g={a:float(t20[(a,grp)]['median']) for a in ['18-21','22-29','30-39','40-49']}
    gt=t20[('22-29',grp)]['title'] if t20[('22-29',grp)]['title'] else grp
    def gage(a):
        if a<=26: return g['22-29']
        if a<=35: return g['22-29']+(a-26)/9*(g['30-39']-g['22-29'])
        return g['30-39']+(a-35)/9.5*(g['40-49']-g['30-39'])
    ages=[22,24.5,27,32]; vals=[r10(occ*gage(a)/gall) for a in ages]
    jtxt=' (%s thousand jobs)'%jobs if jobs.strip() else ' (job count not published)'
    if 'median' in u: L('uk-ashe','UK, SOC 2020 %s %s: ASHE 2025 Table 14 publishes no full-time median for the unit; the median shown by the Skills England occupational map for the occupation (%s) is used'%(soc,u['title'],u['median_id']),'%.0f'%occ,'GBP a year',u['median_src'])
    else: L('uk-ashe','UK, ASHE 2025 Table 14, SOC 2020 %s %s, full-time employee jobs: median gross annual pay%s'%(soc,u['title'],jtxt),'%.0f'%occ,'GBP a year','ONS-ASHE-T14')
    L('uk-ashe-age','UK, ASHE 2025 Table 20, SOC 2020 group %s, full-time median gross annual pay by age: 18-21 %s, 22-29 %s, 30-39 %s, 40-49 %s; all ages %s (Table 14)'%(grp,*[fmt(g[a]) for a in ['18-21','22-29','30-39','40-49']],fmt(gall)),'%.0f--%.0f'%(g['22-29'],g['40-49']),'GBP a year','ONS-ASHE-T20')
    L('uk-est-ashe','Estimate, UK: the occupation median (%s:uk-ashe) times its group\'s age-band median over the all-ages median, read linearly between band midpoints (22-29 at age 26, 30-39 at 35, 40-49 at 44.5) and held at the 22-29 value below 26; the 18-21 band, which counts apprentices, is left out; work as a qualified worker assumed to start at about 22, so entry is age 22, 2-3 years 24.5, 5 years 27, 10 years 32: entry %s, 2-3 years %s, 5 years %s, 10 years %s'%(p,*map(fmt,vals)),'%d--%d'%(vals[0],vals[3]),'GBP a year','ONS-ASHE-T20')
    rows['uk']=[[pt,v,v,'year','',2025,'E','base','%s:uk-est-ashe %s:uk-ashe %s:uk-ashe-age'%(p,p,p),'','ASHE 2025 SOC %s median x group %s age profile, age %g'%(soc,grp,a)] for pt,v,a in zip(PTS,vals,ages)]
# ---------- ES
if 'es' in spec:
    sub=spec['es']['sub']; maj=sub[0]
    occ={}; tit=''
    for r in csv.DictReader(open(D+'es_ine_ees2022_occ.csv')):
        if r['cno11']==sub: occ[r['statistic']]=r['eur_gross_annual']; tit=r['title']
    med=float(occ['Percentil 50'])
    ag={}; mt=''
    for r in csv.DictReader(open(D+'es_ine_ees2022_age.csv')):
        if r['cno11_major_group'].strip('"').startswith(maj+' '): ag[r['age']]=float(r['eur_gross_annual_mean']); mt=r['cno11_major_group'].strip('"')
    a25,a34,a44,aall=ag['Menos de 25 años'],ag['De 25 a 34 años'],ag['De 35 a 44 años'],ag['Todas las edades']
    def eage(a):
        if a<=22: return a25
        if a<=30: return a25+(a-22)/8*(a34-a25)
        return a34+(a-30)/10*(a44-a34)
    ages=[20,22.5,25,30]; vals=[r10(med*eage(a)/aall) for a in ages]
    L('es-ees','Spain, INE wage structure survey 2022, CNO-11 subgroup %s %s: median gross annual pay (mean %s, P10 %s, P90 %s)'%(sub,tit,fmt(float(occ['Media'])),fmt(float(occ['Percentil 10'])),fmt(float(occ['Percentil 90']))),'%.0f'%med,'EUR a year','INE-EES-OCC')
    L('es-ees-age','Spain, INE wage structure survey 2022, major group %s, mean gross annual pay by age: under 25 %s, 25-34 %s, 35-44 %s, all ages %s'%(mt,fmt(a25),fmt(a34),fmt(a44),fmt(aall)),'%.0f--%.0f'%(a25,a44),'EUR a year','INE-EES-AGE')
    L('es-est-ees','Estimate, Spain: the subgroup median (%s:es-ees) times the major group\'s age-band mean over its all-ages mean, read linearly between band midpoints (under 25 at age 22, 25-34 at 30, 35-44 at 40); work assumed to start at about 20, so entry is age 20, 2-3 years 22.5, 5 years 25, 10 years 30: entry %s, 2-3 years %s, 5 years %s, 10 years %s'%(p,*map(fmt,vals)),'%d--%d'%(vals[0],vals[3]),'EUR a year','INE-EES-AGE')
    rows['es']=[[pt,v,v,'year','',2022,'E','base','%s:es-est-ees %s:es-ees %s:es-ees-age'%(p,p,p),'','EES 2022 subgroup %s median x major group %s age profile, age %g'%(sub,maj,a)] for pt,v,a in zip(PTS,vals,ages)]
# ---------- FR
if 'fr' in spec:
    pcs=spec['fr']['pcs']; bands={}; tit=''
    for r in csv.DictReader(open(D+'fr_insee_bts2023.csv')):
        if r['pcs_ese']==pcs: bands[r['age_band_upper']]=r['median_band_label']; tit=r['title']
    def lohi(lbl):
        n=[int(x.replace(' ','').replace(' ','')) for x in re.findall(r'[\d][\d   ]*\d',lbl)]
        return (n[0],n[1]) if len(n)==2 else (n[0],n[0])
    want=[('23','19-22'),('27','23-26'),('27','23-26'),('31','27-30')]
    out=[]; desc=[]
    for up,lab in [('23','19-22'),('27','23-26'),('31','27-30'),('35','31-34'),('all','all ages')]:
        if up in bands: desc.append('%s %s'%(lab,bands[up].replace(' euros','').replace('à','to')))
    used=[]
    for (up,lab),pt in zip(want,PTS):
        k=up
        if k not in bands:
            alt=[x for x in ['27','31','35'] if x in bands and int(x)>=int(up)]
            k=alt[0] if alt else 'all'
        lo,hi=lohi(bands[k]); labk={'23':'19-22','27':'23-26','31':'27-30','35':'31-34','all':'all ages'}[k]
        used.append(labk)
        rows.setdefault('fr',[]).append([pt,lo,hi,'year','',2023,'E','base','%s:fr-est-bts %s:fr-bts'%(p,p),'','BTS 2023 PCS %s, ages %s'%(pcs,labk) if k!='all' else 'BTS 2023 PCS %s, all ages (no band for the age)'%pcs])
    L('fr-bts','France, INSEE Base Tous salariés 2023, PCS-ESE %s %s, full-time jobs held all year, median band of gross annual pay by age: %s'%(pcs,tit,'; '.join(desc)),'bands','EUR a year','INSEE-BTS2023')
    L('fr-est-bts','Estimate, France: the median band of the age group each point falls in (%s:fr-bts), work assumed to start at about 20: entry %s, 2-3 years %s, 5 years %s, 10 years %s (a missing band is replaced by the next older band)'%(p,*used),'bands','EUR a year','INSEE-BTS2023')
# ---------- NL
if 'nl' in spec:
    nlover='nl' in spec.get('rows',{})  # a hand-written rows.nl wins: the CBS row is still written, nl-est is left alone
    brc=spec['nl']['brc']; r0=None
    for r in csv.DictReader(open(D+'nl_cbs_86355.csv')):
        if r['title'].split(' ')[0]==brc and r['year']=='2025': r0=r
    p25,med,p75=float(r0['hourly_p25']),float(r0['hourly_median']),float(r0['hourly_p75'])
    v=[p25, round(p25+NLSHARE[1]*(med-p25),2), med, round(med*NLR[1],2)]
    L('nl-cbs','Netherlands, CBS 86355, BRC %s, 2025: gross hourly pay P25 %s, median %s, P75 %s (special payments such as the 8 %% holiday allowance excluded); %s thousand employees'%(r0['title'],p25,med,p75,r0['employees_k']),'%s'%med,'EUR an hour','CBS-86355')
    if not nlover: L('nl-est','Estimate, Netherlands: entry = the 2025 lower quartile (%s:nl-cbs) %s; 5 years = the median %s; 2-3 years = P25 + %s x (median - P25) = %s; 10 years = median x %s = %s; hourly pay times 2,080 hours (40 a week), holiday allowance not added'%(p,p25,med,NLSHARE[1],v[1],NLR[1],v[3]),'%s--%s'%(v[0],v[3]),'EUR an hour','CBS-86355')
    meth=['the lower quartile of the occupation\'s hourly pay, taken as entry pay','between the lower quartile and the median (Dutch scale)','the occupation\'s median hourly pay','the median times the Dutch 5-to-10-year rise']
    ids=['%s:nl-est %s:nl-cbs'%(p,p),'%s:nl-est %s:nl-cbs %s'%(p,p,NLSHARE[0]),'%s:nl-est %s:nl-cbs'%(p,p),'%s:nl-est %s:nl-cbs %s'%(p,p,NLR[0])]
    rows['nl']=[[pt,x,x,'hour',2080,2025,'E','base',i,'',m] for pt,x,i,m in zip(PTS,v,ids,meth)]
# ---------- US
if 'us' in spec:
    u=spec['us']; p10,p50=u['p10'],u['p50']
    v=[p10, int(round(p10+NLSHARE[1]*(p50-p10),-1)), p50, int(round(p50*NLR[1],-1))]
    L('us-est','Estimate, United States: entry = the 10th percentile of annual wages (%s) %s; 5 years = the median (%s) %s; 2-3 years = p10 + %s x (median - p10) = %s; 10 years = median x %s = %s'%(u['ids'][0],fmt(p10),u['ids'][1],fmt(p50),NLSHARE[1],fmt(v[1]),NLR[1],fmt(v[3])),'%d--%d'%(v[0],v[3]),'USD a year',u['src'])
    meth=['the 10th percentile of annual wages, taken as entry pay','halfway from the 10th percentile to the median (Dutch scale)','the median annual wage','the median times the Dutch 5-to-10-year rise']
    ids=['%s:us-est %s'%(p,u['ids'][0]),'%s:us-est %s %s %s'%(p,u['ids'][0],u['ids'][1],NLSHARE[0]),'%s:us-est %s'%(p,u['ids'][1]),'%s:us-est %s %s'%(p,u['ids'][1],NLR[0])]
    rows['us']=[[pt,x,x,'year','',2025,'E','base',i,'',m] for pt,x,i,m in zip(PTS,v,ids,meth)]
# ---------- proxy
if 'proxy' in spec:
    px=spec['proxy']; rat=px['ratio']
    prow=[r for r in csv.DictReader(open(R+'/data/pay/%s.csv'%px['slug']))]
    for cc in px.get('ccs',['pt','br','in','id','sa']):
        if cc in rows: continue
        for r in [x for x in prow if x['cc']==cc]:
            lo,hi=float(r['low'])*rat,float(r['high'])*rat
            lo,hi=sig3(lo),sig3(hi)
            sfx='%s-est-%s'%(cc,r['point'])
            pid=r['ledger'].split()[0]
            L(sfx,'Estimate, %s, %s years: the %s\'s cell (%s, %s--%s %s) times %s (%s) = %s--%s, three significant figures'%(cc.upper(),r['point'],px['name'],pid,r['low'],r['high'],r['period'],rat,px['ratio_id'],lo,hi),'%s--%s'%(lo,hi),'local currency a %s'%r['period'],px['src'])
            rows.setdefault(cc,[]).append([r['point'],lo,hi,r['period'],r['per_year'],r['year'],'E',r['basis'],'%s:%s %s %s'%(p,sfx,pid,px['ratio_id']),'',"the %s's pay in the same country times the %s"%(px['name'],px['how'])])
# ---------- overrides
for cc,lst in spec.get('rows',{}).items(): rows[cc]=lst
miss=[c for c in ORDER if len(rows.get(c,[]))!=4]
if miss: sys.exit('missing countries: %s'%miss)
with open(R+'/data/pay/%s.csv'%slug,'w',newline='') as f:
    w=csv.writer(f); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
    for c in ORDER:
        for r in sorted(rows[c],key=lambda r:PTS.index(str(r[0]))): w.writerow([c]+[str(x) for x in r])
lp=R+'/sources/ledger/%s.md'%slug; s=open(lp).read()
have=set(re.findall(r'^\| ([a-z0-9]+:[A-Za-z0-9-]+) \|',s,re.M))
new=[l for l in led if l.split(' | ')[0][2:] not in have]
upd=0
for l in led:
    k=l.split(' | ')[0][2:]
    if k in have:
        s=re.sub(r'^\| %s \|.*$'%re.escape(k),l.replace('\\','\\\\'),s,flags=re.M); upd+=1
s=s.rstrip('\n')+'\n'+''.join(x+'\n' for x in new)
open(lp,'w').write(s); print('pay rows: +%d new, %d updated'%(len(new),upd))
