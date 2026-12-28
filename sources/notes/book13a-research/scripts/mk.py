"""mk.py: writes a career's ledger and pay CSV from one spec (used by careers/<slug>.py)."""
import csv,os,re
R='/home/bvirrion/repositories/one-course/one-career-book/'
D='2026-12-23'
PT=['0','2-3','5','10']; NAME=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); NAME['in']='India'
EP='base'
import glob
SHARED=set(k for g in glob.glob(R+'sources/ledger/study-*.md') for k in re.findall(r'^\| ([A-Z][A-Za-z0-9-]+) \|',open(g).read(),re.M))|set(re.findall(r'^\| ([A-Z0-9][A-Z0-9-]+) \|',open(R+'sources/data_ledger.md').read(),re.M))
def four(x): return x if isinstance(x,list) else [x]*4
def fmt(v): 
    s=('%.2f'%v).rstrip('0').rstrip('.'); return s
class P:
    def __init__(s,cc,kind,vals,ids,note='',method='',q='',src='',period='year',per='',year=2026):
        s.__dict__.update(cc=cc,kind=four(kind),vals=vals,ids=four(ids),note=note,method=four(method),q=four(q),src=src,period=period,per=per,year=four(year))
UNIT=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP'); UNIT['in']='INR'
def career(slug,pre,intro,sources,rows,pay):
    est=[];out=[]
    for p in pay:
        if p.kind[0]=='none':
            out.append([p.cc,'none','','','','','','','',p.ids[0],p.note,'']);continue
        for i,pt in enumerate(PT):
            v=p.vals[i]; lo,hi=v if isinstance(v,tuple) else (v,v)
            ids=p.ids[i]; m=''
            if p.kind[i]=='E':
                k='%s:%s-est-%s'%(pre,p.cc,pt)
                val=fmt(lo) if lo==hi else fmt(lo)+'; '+fmt(hi)
                est.append((k,'Estimate, %s, %s years: %s'%(NAME[p.cc],pt.replace('-','--'),p.q[i]),val,'%s %s'%(UNIT[p.cc],{'year':'a year','month':'a month','hour':'an hour'}[p.period]),p.src))
                ids=k+' '+ids; m=p.method[i]
            out.append([p.cc,pt,fmt(lo),fmt(hi),p.period,p.per,p.year[i],p.kind[i],EP,ids,p.note if i==0 else '',m])
    with open(R+'data/pay/%s.csv'%slug,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')); w.writerows(out)
    write(slug,intro,sources,[(pre+':'+a,)+tuple(b) for a,*b in rows]+est)
    print(slug,len(rows)+len(est),'rows;',len(est),'E cells')
LINES={}
for g in glob.glob(R+'sources/ledger/study-*.md'):
    for l in open(g):
        k=re.match(r'^\| ([A-Z][A-Za-z0-9-]+) \| (.*) \| (\S+) \|$',l.strip())
        if k: LINES[k.group(1)]=(k.group(2),k.group(3))
DL=set(re.findall(r'^\| ([A-Z0-9][A-Z0-9-]+) \|',open(R+'sources/data_ledger.md').read(),re.M))
def write(name,intro,sources,rows):
    sources=dict(sources)
    for r in rows:
        if r[4] not in sources and r[4] not in DL and r[4] in LINES: sources[r[4]]=LINES[r[4]]
    ids=[r[0] for r in rows]; assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
    for r in rows: assert len(r)==5,r; assert r[4] in sources or r[4] in SHARED,(r[0],r[4])
    t=['# Ledger --- '+intro,'','## Sources','','| key | source | URL |','|---|---|---|']
    t+=['| %s | %s | %s |'%(k,v[0],v[1]) for k,v in sources.items()]
    t+=['','## Rows','','| id | quantity | value | unit | source | accessed |','|---|---|---|---|---|---|']
    t+=['| %s | %s | %s | %s | %s | %s |'%(a,b,c,d,e,D) for a,b,c,d,e in rows]
    open(R+'sources/ledger/%s.md'%name,'w').write('\n'.join(t)+'\n')
# presets -------------------------------------------------
def us(bls,p10,med,what,p10_m='10th percentile'):
    q=[ '10th percentile of %s (bls:%s)'%(what,bls),'a quarter of the way from the 10th percentile to the median of %s (bls:%s)'%(what,bls),'half way from the 10th percentile to the median of %s (bls:%s)'%(what,bls),'median of %s (bls:%s)'%(what,bls)]
    m=[p10_m,'a quarter of the way from the 10th percentile to the median','half way from the 10th percentile to the median','median']
    return dict(kind='E',vals=[p10,round(p10+(med-p10)/4),round((p10+med)/2),med],ids='bls:'+bls,q=q,method=m,year=2025)
def fr(row,bands,what,ages=('23 to 26','23 to 26','27 to 30','31 to 34')):
    B={'20':(20000,21999),'22':(22000,23999),'24':(24000,25999),'26':(26000,27999),'28':(28000,29999),'30':(30000,34999),'35':(35000,39999),'40':(40000,49999)}
    return dict(kind='E',vals=[B[b] for b in bands],ids=row,q=['pay band of the age group %s of %s (%s), the official figures giving age and not experience'%(a,what,row) for a in ages],method=['pay band of the ages '+a for a in ages],year=2023)
def off(d,lst):
    d=dict(d); d['kind']='O'; d['ids']=d['ids']+' '+lst; return d
AGES=' Ages 23 to 26 stand for entry and two to three years, 27 to 30 for five and 31 to 34 for ten years.'
def steps(vals,row,what,kind='E',q='',**k):
    return dict(kind=kind,vals=vals,ids=row,method=what,q=(q or what)+' (%s)'%row.split()[0],**k)
A='artapay:'
def uk(row,vals,labels,what,**k):
    return dict(kind='E',vals=vals,ids=row,q=['%s of %s in full-time work (%s)'%(x,what,row) for x in labels],method=labels,year=2025,src='ONS-ASHE-T14',**k)
def es(level,what,kind='E'):
    v={1:[28664.12,28664.12,29972.65,32589.71],2:[22224.26,22224.26,23210.80,25183.87]}[level]
    return P('es',kind,v,[A+'es-ing',A+'es-ing',A+'es-ing-5 '+A+'es-ing-tri',A+'es-ing-10 '+A+'es-ing-tri'],year=2024,src='ES-ING-24',note='Agreement of the engineering and technical offices, minimum for %s with seniority.'%('a master' if level==1 else 'a degree'),method='minimum for a degree assumed',q='level %d of the agreement of engineering and technical offices with its seniority supplements, assumed for %s'%(level,what))
def ptts(what,kinds=('S','S','E','E')):
    return P('pt',list(kinds),[1499.15,1499.15,1499.15,1762.31],['scipay:pt-ts occth:pt-14','scipay:pt-ts occth:pt-pos1 occth:pt-14','scipay:pt-ts occth:pt-14','scipay:pt-ts occth:pt-14'],period='month',per=14,src='DGAEP-SRAP',note='Degree career of the public service, in which town halls employ %s.'%what,method=['first position assumed','first position assumed','first position of the career assumed','second position of the career assumed'],q=['first position of the degree career (scipay:pt-ts) assumed']*3+['second position of the degree career (scipay:pt-ts) assumed'])
def brE(what,note='Degree posts of the federal universities, bonus for higher diplomas left out.',kind='E'):
    return P('br',kind,[5215.39,(5651.82,5883.55),6375.89,7794.61],'scipay:br-pcce scipay:br-pcc-step occth:br-13 '+A+'br-pcc-e',period='month',per=13,src='MGI-T91',note=note,method='class of the degree posts at federal universities assumed',q='class E of the technical staff of federal universities (scipay:br-pcce), one step a year, assumed for %s'%what)
def ind(level,what,note='',kind='E'):
    v={4:None,6:[35400,37600,41100,47600],7:[44900,47600,52000,60400],10:[56100,59500,65000,75400]}[level]
    return P('in',kind,v,'scipay:in-l%d'%level,period='month',per=12,src='IN-7CPC-RULES',note=note or 'Level %d of the public pay table; allowances left out.'%level,method='level %d of the public pay table assumed'%level,q='pay level %d of the central matrix (scipay:in-l%d), one step a year, assumed for %s'%(level,level,what))
def idmin(what):
    return P('id','E',[5730000,5910000,6100000,6690000],['indpay:id-est-0 minw:id-ump','indpay:id-est-2-3','indpay:id-est-5','indpay:id-est-10'],period='month',per=12,src='MW-ID-UMP',note='The minimum wage of Jakarta, raised with seniority as in the civil service: a floor rather than a middle.',method='minimum wage of Jakarta with seniority',q='the Jakarta minimum wage of 2026 with the seniority growth of the civil service (indpay:id-sen), a floor for %s in the capital'%what)
def sag(g,what):
    v={6:None,7:[7010,(7740,8105),8835,10660]}[g]
    return P('sa','E',v,'scipay:sa-g%d'%g,period='month',per=12,year=2023,src='SA-PSAU-GEN',note='State scale, grade %d; allowances left out.'%g,method='grade %d of the state scale assumed'%g,q='grade %d of the general civil-service scale (scipay:sa-g%d), one step a year, assumed for %s'%(g,g,what))
def ptav(ids,note):
    return P('pt','A',[1351.02,1366.02,1381.02,1426.02],[A+x for x in ids],period='month',per=14,note=note)
def idpns(what):
    return P('id','E',[2785700,2873500,(2964000,3089300),(3390500,3533900)],'scipay:id-pns3',period='month',per=12,year=2024,src='ID-BKN-PP5',note='Basic pay of a civil servant with a degree; allowances left out.',method='civil-service scale assumed',q='civil-service basic pay of a graduate (scipay:id-pns3), assumed for %s'%what)
def saeng(what,kind='E'):
    return P('sa',kind,[8650,(9450,9850),10750,13150],A+'sa-eng-1',period='month',per=12,year=2024,src='SA-HRSD-ENG',note='State scale of engineering jobs, one step a year and a level after four; allowances left out.',method='state scale of engineering jobs assumed',q='state scale of engineering jobs (artapay:sa-eng-1), one step a year and the next level after four steps, assumed%s'%(' for '+what if what else ''))
def nlbna(vals,ids,kinds,what,labels):
    return P('nl',kinds,vals,ids,period='month',per=12,src='NL-CAO-ARCH',note="Agreement of the architects' offices; holiday pay of 8~\\% left out.",method=['%s assumed'%l for l in labels],q=["%s of the architects' offices (%s), assumed for %s"%(l,i.split()[-1],what) for l,i in zip(labels,ids)])
def ptavE(what):
    p=ptav(['pt-aveiro','pt-aveiro-sen','pt-aveiro-sen','pt-aveiro-sen'],'Agreement of the shops and services of Aveiro, level of the designers; seniority supplement included.')
    p.kind=['E']*4; p.src='PT-BTE23'; p.method=['level of the designers assumed']*4; p.q=['level 6 of the agreement of Aveiro (artapay:pt-aveiro), which holds the designers, with its seniority supplement, assumed for %s'%what]*4; return p
def us2(row,p10,med,what):
    d=us('x',p10,med,what); d['ids']=row; d['q']=[q.replace('bls:x',row) for q in d['q']]; return d
def nlcbs(vals,row,what,occ,labels=('lowest quarter','halfway from the lowest quarter to the median','median','halfway from the median to the highest quarter')):
    return P('nl','E',vals,'artapay:'+row+' bizbpay:place ststfi:nl-bi-week',period='hour',per=2080,year=2025,src='CBS-86355',note='Official hourly pay of %s, all ages, 40 hours for 52 weeks; no holiday pay added.'%occ,method=['CBS, %s, 40 x 52 hours'%l for l in labels],q=['CBS hourly pay of %s (artapay:%s), %s, for %s'%(occ,row,l,what) for l in labels])
