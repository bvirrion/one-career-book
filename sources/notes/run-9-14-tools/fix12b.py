"""Fixer 12B: helpers on top of edit12 (which it does not change)."""
import sys,os,re,csv,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import edit12 as e
from edit12 import *
R=e.R
def pre(s): return re.search(r'prefix `(\w+)`',open(f'{R}/sources/ledger/{s}.md',encoding='utf8').read()).group(1)
def src(row,ledger=None):
    """add a source row '| KEY | text | url |' to the Sources table of the ledger of the current career"""
    f=f'{R}/sources/ledger/{ledger or e.cur}.md'; t=open(f,encoding='utf8').read().split('\n'); k=re.match(r'\|\s*([\w.-]+)',row).group(1)
    j=[i for i,l in enumerate(t) if re.match(r'\|\s*'+re.escape(k)+r'\s*\|',l)]
    if j: t[j[0]]=row
    else:
        h=next(i for i,l in enumerate(t) if re.match(r'\|\s*key\s*\|',l)); i=h+2
        while t[i].startswith('|'): i+=1
        t.insert(i,row)
    open(f,'w',encoding='utf8').write('\n'.join(t))
D='2026-12-24'
def cell(cc,pt,lo,hi=None,kind='S',ids='',method='',per='year',n='',year=2026,basis='base',formula=None,srckey=None,unit=None):
    """set one cell; for kind E writes the ledger row <pre>:<cc>-est-<pt> (formula, source key)"""
    hi=lo if hi is None else hi
    if kind=='E':
        i=f'{pre(e.cur)}:{cc}-est-{pt}'; lab='2--3' if pt=='2-3' else pt
        led(f"| {i} | Estimate, {CN[cc]}, {lab} years: {formula or method} | {lo if lo==hi else str(lo)+'; '+str(hi)} | {unit or CU[cc]+' a '+per} | {srckey} | {D} |"); ids=(i+' '+ids).strip()
    cells(cc,[pt],low=lo,high=hi,period=per,per_year=n,kind=kind,basis=basis,ledger=ids,method=method if kind=='E' else '',year=year)
PT=['0','2-3','5','10']
def us(slug,code,title,vals,nt):
    """American national percentiles 10, 25, 50, 75 on 0, 2--3, 5, 10 years (book9-us-placing.md)"""
    S(slug); p=pre(slug); k='ONET-LW-'+code.replace('-','').replace('.00','').replace('.','')
    src(f"| {k} | O*NET OnLine, {code} {title}, national wages, May 2025 (U.S. Bureau of Labor Statistics) | https://www.onetonline.org/link/localwages/{code} |")
    led(f"| {p}:us-pct | {title}, United States, May 2025: 10th, 25th, 50th, 75th percentile of yearly wages; commissions counted, year-end bonuses and overtime premiums not (loanoff:us-method) | {'; '.join(map(str,vals))} | USD a year | {k} | {D} |")
    for pt,v,q in zip(PT,vals,('10th','25th','50th','75th')):
        cell('us',pt,v,kind='E',ids=f'{p}:us-pct',method='national percentile placed on the years by this book',year=2025,formula=f'{q} percentile of {p}:us-pct',srckey=k)
    note('us',nt)
def uk(slug,soc,title,vals,qs,nt,srckey='ONS-ASHE-T14'):
    """British national percentiles of full-time employees (derived table of ASHE 2025)"""
    S(slug); p=pre(slug)
    led(f"| {p}:uk-pct | ASHE 2025, {title} (SOC {soc}), full-time, year: {', '.join(qs)} percentile | {'; '.join(map(str,vals))} | GBP a year | {srckey} | {D} |")
    for pt,v,q in zip(PT,vals,qs):
        cell('uk',pt,v,kind='E',ids=f'{p}:uk-pct',method='national percentile placed on the years by this book',year=2025,formula=f'{q} percentile of {p}:uk-pct',srckey=srckey)
    note('uk',nt)
def br(slug,page,title,vals,nt):
    S(slug); p=pre(slug)
    src(f"| BR-NUM-{page.upper()[:14]} | Numerando (Brazil), wages at hiring from the register of formal contracts (Novo CAGED), October 2026, {title} | https://www.numerando.com.br/salarios/{page} |"); k=f'BR-NUM-{page.upper()[:14]}'
    led(f"| {p}:br-pct | Brazil, {title}, wages at hiring, whole country: 10th, 25th, 50th, 75th percentile | {'; '.join(map(str,vals))} | BRL a month | {k} | {D} |")
    for pt,v,q in zip(PT,vals,('10th','25th','50th','75th')):
        cell('br',pt,v,kind='E',ids=f'{p}:br-pct occth:br-13',method='national percentile of the wages at hiring, placed on the years by this book',per='month',n=13,year=2026,formula=f'{q} percentile of {p}:br-pct',srckey=k)
    note('br',nt)
THE2={'nl':'the Netherlands','us':'the US','uk':'the UK'}
def pay(slug=None):
    slug=slug or e.cur; o=subprocess.run(['python3','tools/pay_table.py',slug],cwd=R,capture_output=True,text=True)
    if o.returncode: print('!! pay',slug,o.stdout,o.stderr); bad.append(('pay',slug))
def rd(v,k): 
    if k!='E': return f'{v:.0f}'
    from math import floor,log10
    return f'{round(v,2-int(floor(log10(v)))):.0f}'
def glance(slug=None,start='at the start',lo_x='',hi_x='',lo10='',hi10=''):
    """write the pay line from the table; *_x: words added after the country"""
    s=slug or e.cur; pay(s); C={}
    for r in csv.DictReader(open(f'{R}/figdata/out/{s}_usd.csv')):
        if r['usd_low']: C.setdefault(r['point'],[]).append((float(r['usd_low']),float(r['usd_high']),r['cc'],r['kind']))
    ids=[]; o=[]
    led_={(r['cc'],r['point']):r['ledger'].split() for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv'))}
    for pt,a,b in (('0',lo_x,hi_x),('10',lo10,hi10)):
        L=min(C[pt],key=lambda x:x[0]); H=max(C[pt],key=lambda x:x[1])
        o.append(f"from {'about ' if L[3]=='E' else ''}\\usd{{{rd(L[0],L[3])}}}{' a year' if pt=='0' else ''} ({THE2.get(L[2],CN[L[2]])}{a}) to {'about ' if H[3]=='E' else ''}\\usd{{{rd(H[1],H[3])}}} ({THE2.get(H[2],CN[H[2]])}{b})")
        for z in (L,H): ids+=[i for i in led_[z[2],pt] if i not in ids]
    cur0=e.cur; S(s); p('\\glance{Pay}','\\glance{Pay}{'+'From'+o[0][4:]+f' {start}; after ten years '+o[1]+'.}',', '.join(ids)); e.S(cur0)
def _blk(start):
    t=_g().split('\n'); k=[i for i,l in enumerate(t) if l.startswith(start)]
    if len(k)!=1: bad.append((e.cur,len(k),start[:80])); print('!! par',e.cur,len(k),start[:80]); return t,None,None
    i=k[0]; j=i+1
    while j<len(t) and t[j].strip() and not re.match(r'\\(paragraph|begin|end|item|section|input|omimg|paychart|glance|label|FloatBarrier)',t[j]) : j+=1
    return t,i,j
def _g(): return open(f'{R}/parts/book12/careers/{e.cur}.tex',encoding='utf8').read()
def _w12(t): open(f'{R}/parts/book12/careers/{e.cur}.tex','w',encoding='utf8').write(t)
def par(start,new=None,ids=None,add=None):
    """replace (or delete) the whole paragraph or item that starts with `start`; keeps its ledger ids, or takes ids / adds `add`"""
    t,i,j=_blk(start)
    if i is None: return
    b='\n'.join(t[i:j]); old=[]
    for m in re.findall(r'% ledger:(.*)',b): old+=[x.strip() for x in m.split(',') if x.strip()]
    if new is None:
        del t[i:j]
        if i<len(t) and not t[i].strip() and not t[i-1].strip(): del t[i]
    else:
        o=ids.split(', ') if ids else old+([a for a in add.split(', ') if a not in old] if add else [])
        t[i:j]=[new+(' % ledger: '+', '.join(o) if o else '')]
    _w12('\n'.join(t))
def after(start,new,ids):
    """a new paragraph after the paragraph that starts with `start`"""
    t,i,j=_blk(start)
    if i is None: return
    sep=[] if new.startswith('\\item') else ['']
    t[j:j]=sep+[new+' % ledger: '+ids]; _w12('\n'.join(t))
def gl(row,new,ids=None): par('\\glance{'+row+'}','\\glance{'+row+'}{'+new+'}',ids)
def bx(text,extra=''):
    """the measure box; {E} = number of estimated cells; ledger ids taken from the pay file"""
    pay(); n=0; I=[]
    for r in csv.DictReader(open(f'{R}/data/pay/{e.cur}.csv')):
        n+=r['kind']=='E'
        for i in r['ledger'].split():
            if i not in I: I.append(i)
    if 'loanoff:us-method' not in I: I.append('loanoff:us-method')
    I+=[x for x in extra.split(', ') if x and x not in I]
    box(re.sub(r'\s+',' ',text.replace('{E}',str(n))),', '.join(I))
def delrows(*cc,note=None):
    """delete rows of the school table, with an optional sentence under the table"""
    for c in cc: e._row(c,3,lambda a,c:(None,None))
    if note:
        t=_g(); i=t.index('Country & School'); j=t.index('\\end{tabularx}}\n',i)+len('\\end{tabularx}}\n')
        _w12(t[:j]+'\\par\\smallskip{\\small '+note+'}\n'+t[j:])
def deltable():
    """delete the whole float with the school table"""
    t=_g(); i=t.index('Country & School'); a=t.rindex('\\begin{figure}',0,i); b=t.index('\\end{figure}',i)+len('\\end{figure}'); _w12(t[:a].rstrip('\n')+'\n'+t[b:].lstrip('\n') if False else t[:a].rstrip('\n')+t[b:])
