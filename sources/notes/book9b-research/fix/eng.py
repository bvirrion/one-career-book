"""Pay engine of the fixer of half 9B: replaces the cells of a country in data/pay/<slug>.csv and keeps the ledger's estimate rows in step."""
import csv,re,io,os,glob
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../..'))+'/'
H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')
N={'fr':'France','nl':'Netherlands','es':'Spain','pt':'Portugal','br':'Brazil','in':'India','id':'Indonesia','sa':'Saudi Arabia','us':'United States','uk':'United Kingdom'}
CUR={'fr':'EUR','nl':'EUR','es':'EUR','pt':'EUR','br':'BRL','in':'INR','id':'IDR','sa':'SAR','us':'USD','uk':'GBP'}
PT={'0':'0 years','2-3':'2 to 3 years','5':'5 years','10':'10 years'}
D='2026-12-24'
def lp(s): return R+f'sources/ledger/{s}.md'
def pre(s):
    t=open(lp(s),encoding='utf8').read(); return re.search(r'prefix `([a-z0-9]+)`',t)[1]
def readpay(s): return list(csv.DictReader(open(R+f'data/pay/{s}.csv',encoding='utf8')))
def writepay(s,rows):
    f=io.StringIO(); w=csv.DictWriter(f,H,lineterminator='\n'); w.writeheader()
    for r in rows: w.writerow({k:r.get(k,'') or '' for k in H})
    open(R+f'data/pay/{s}.csv','w',encoding='utf8').write(f.getvalue())
def num(x):
    x=float(x); return str(int(x)) if x==int(x) else ('%.2f'%x)
_src={}
def srcline(key,near):
    for f in [near]+sorted(glob.glob(R+'sources/ledger/*.md')):
        for l in open(f,encoding='utf8'):
            if l.startswith(f'| {key} |'): return l.rstrip('\n')
    raise SystemExit('no source '+key)
def led(s,rid,q,val,unit,src,date=D):
    """write or replace one row in the career's ledger; add the source line when missing"""
    p=lp(s); L=open(p,encoding='utf8').read().split('\n')
    if not any(l.startswith(f'| {src} |') for l in L):
        a=[i for i,l in enumerate(L) if l.startswith('## Rows')][0]
        while not L[a-1].startswith('|'): a-=1
        x=srcline(src,p)
        if '(shared key)' not in x:
            c=x.split(' | '); c[1]+=' (shared key)'; x=' | '.join(c)
        L.insert(a,x)
    row=f'| {rid} | {q} | {val} | {unit} | {src} | {date} |'
    k=[i for i,l in enumerate(L) if l.startswith(f'| {rid} |')]
    if k: L[k[0]]=row
    else:
        while not L[-1].strip(): L.pop()
        L+= [row,'']
    open(p,'w',encoding='utf8').write('\n'.join(L))
def pay(s,cc,cells,period=None,per_year=None,year=None,basis=None,note=None,src=None,unit=None):
    """cells: {point: None (keep) | (low, high, kind, ledger ids, method)}; for kind E an estimate row <p>:<cc>-est-<pt> is written and put first"""
    P=pre(s); rows=readpay(s); old=[r for r in rows if r['cc']==cc]; b=old[0]
    per=period or b['period']; new=[]
    for pt in ('0','2-3','5','10'):
        o=[r for r in old if r['point']==pt][0]; c=cells.get(pt)
        if c is None: r=dict(o)
        else:
            lo,hi,k,ids,m=c; r=dict(cc=cc,point=pt,low=num(lo),high=num(hi),kind=k,ledger=ids,method=m if k=='E' else '',year=year or o['year'],basis=basis or o['basis'])
            if k=='E':
                rid=f'{P}:{cc}-est-{pt}'
                if src is None: raise SystemExit('src for '+s+cc)
                v=num(lo) if lo==hi else f'{num(lo)}--{num(hi)}'
                u=unit or f"{CUR[cc]} a {per}"
                led(s,rid,f"Estimate, {N[cc]}, {PT[pt]}: {m} ({ids})",v,u,src)
                r['ledger']=(rid+' '+ids).strip()
        r['period']=per; r['per_year']=b['per_year'] if per_year is None else per_year
        r['note']=note if (note is not None and pt=='0') else ('' if note is not None else o.get('note',''))
        new.append(r)
    out=[]; done=False
    for r in rows:
        if r['cc']==cc:
            if not done: out+=new; done=True
        else: out.append(r)
    writepay(s,out)
