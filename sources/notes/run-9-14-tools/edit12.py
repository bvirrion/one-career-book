"""Editing helpers for the fixer of Book 12 (import in a script). Every edit fails loudly when its text is not found exactly once."""
import re,csv,io,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
cur=None; bad=[]
def _p(s): return f'{R}/parts/book12/careers/{s}.tex'
def S(s):
    global cur; cur=s
def _get(): return open(_p(cur),encoding='utf8').read()
def _put(t): open(_p(cur),'w',encoding='utf8').write(t)
def r(old,new):
    t=_get(); n=t.count(old)
    if n!=1: bad.append((cur,n,old[:90])); print('!!',cur,n,old[:90]); return
    _put(t.replace(old,new))
def p(start,new=None,ids=None):
    """replace the line that starts with `start` (keeps its ledger comment, or takes `ids`); None deletes it"""
    t=_get().split('\n'); k=[i for i,l in enumerate(t) if l.startswith(start)]
    if len(k)!=1: bad.append((cur,len(k),start[:90])); print('!!',cur,len(k),start[:90]); return
    i=k[0]
    if new is None:
        del t[i]
        if i<len(t) and not t[i].strip() and not t[i-1].strip(): del t[i]
    else:
        m=re.search(r'(\s*% ledger:.*)$',t[i])
        c=(' % ledger: '+ids if ids else (m.group(1) if m else ''))
        if new.rstrip().endswith('\\\\') and c.startswith(' %'): c=c[1:]
        t[i]=new+c
    _put('\n'.join(t))
def ids(start,newids):
    t=_get().split('\n'); k=[i for i,l in enumerate(t) if l.startswith(start)]
    if len(k)!=1: bad.append((cur,len(k),start[:90])); print('!!ids',cur,len(k),start[:90]); return
    t[k[0]]=re.sub(r'% ledger:.*$','% ledger: '+newids,t[k[0]]); _put('\n'.join(t))
def box(text,newids=None):
    """whole text of the measure box"""
    t=_get(); m=re.search(r'\\begin\{measure\}\n(.*?)\n\\end\{measure\}',t,re.S)
    old=re.search(r'% ledger:.*',m.group(1)).group(0)
    c='% ledger: '+newids if newids else old
    _put(t[:m.start(1)]+text.strip()+' '+c+t[m.end(1):])
F=['cc','point','low','high','period','per_year','year','kind','basis','ledger','note','method']
def cells(cc,pts,slug=None,**kw):
    """change the rows of a country; pts: '*' or a list of points"""
    s=slug or cur; f=f'{R}/data/pay/{s}.csv'; rows=list(csv.DictReader(open(f,encoding='utf8'))); n=0
    for x in rows:
        if x['cc']==cc and (pts=='*' or x['point'] in pts):
            for a,b in kw.items(): x[a]=str(b)
            n+=1
    if not n: bad.append((s,cc,pts)); print('!! no cell',s,cc,pts)
    _w(f,rows)
def _w(f,rows):
    o=io.StringIO(); w=csv.DictWriter(o,F,lineterminator='\n'); w.writeheader(); w.writerows(rows); open(f,'w',encoding='utf8').write(o.getvalue())
def copyrow(cc,src,pts='*',slug=None):
    """take the rows of `cc` over from the pay file of `src`"""
    s=slug or cur; f=f'{R}/data/pay/{s}.csv'; rows=list(csv.DictReader(open(f,encoding='utf8')))
    a={x['point']:x for x in csv.DictReader(open(f'{R}/data/pay/{src}.csv',encoding='utf8')) if x['cc']==cc}
    for i,x in enumerate(rows):
        if x['cc']==cc and (pts=='*' or x['point'] in pts): rows[i]=dict(a[x['point']])
    _w(f,rows)
def led(row,ledger=None,after=None):
    """add or replace a ledger row '| id | text | qty | unit | source | date |' in sources/ledger/<ledger or cur>.md"""
    f=f'{R}/sources/ledger/{ledger or cur}.md'; t=open(f,encoding='utf8').read().rstrip('\n').split('\n')
    i=re.match(r'\|\s*([\w:.-]+)',row).group(1); k=[j for j,l in enumerate(t) if re.match(r'\|\s*'+re.escape(i)+r'\s*\|',l)]
    if k: t[k[0]]=row
    else:
        l=max(j for j,x in enumerate(t) if re.match(r'\|\s*[\w-]+:[\w.-]+\s*\|',x)); t.insert(l+1,row)
    open(f,'w',encoding='utf8').write('\n'.join(t)+'\n')
def unled(i,ledger=None):
    f=f'{R}/sources/ledger/{ledger or cur}.md'; t=open(f,encoding='utf8').read().split('\n')
    n=[l for l in t if not re.match(r'\|\s*'+re.escape(i)+r'\s*\|',l)]
    if len(n)==len(t): print('!! no row',i)
    open(f,'w',encoding='utf8').write('\n'.join(n))
def done():
    print('FAILED:',len(bad)); [print('  ',b) for b in bad]
# --- tables of the chapter: route table (4 columns) and school table (3 columns)
NM=['France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom']
def _split(l):
    m=re.search(r'\s*\\\\\s*(% ledger:.*)?$',l); c=m.group(1) or ''; return re.split(r' & ',l[:m.start()]),c
def _row(country,ncol,fn):
    t=_get().split('\n'); k=[i for i,l in enumerate(t) if l.startswith(country+' & ') and len(_split(l)[0])==ncol]
    if len(k)!=1: bad.append((cur,len(k),country,ncol)); print('!! row',cur,len(k),country,ncol); return
    a,c=_split(t[k[0]]); a,c=fn(a,c)
    if a is None: del t[k[0]]
    else: t[k[0]]=' & '.join(a)+' \\\\'+c
    _put('\n'.join(t))
def tab(country,ncol,col,val,ids=None):
    """set column `col` (0 = country) of the row of a country in the table with ncol columns"""
    def f(a,c): a[col]=val; return a,('% ledger: '+ids if ids else c)
    _row(country,ncol,f)
def ln(country,val,ids=None): tab(country,4,2,val,ids)
def ent(country,val,ids=None): tab(country,4,3,val,ids)
def sel(country,val,ids=None): tab(country,3,2,val,ids)
def _join(x): return x[0] if len(x)==1 else ', '.join(x[:-1])+' and '+x[-1]
THE={'Netherlands':'the Netherlands','United States':'the United States','United Kingdom':'the United Kingdom'}
def nosel(*countries,drop=True):
    """delete rows of the school table that say nothing on places or selection; name the countries in the note below"""
    if drop:
        for c in countries: _row(c,3,lambda a,c:(None,None))
    t=_get(); rx=r'No figure on places or selection was found for ([^.]*)\.'; m=re.search(rx,t); have=set(countries)
    if m:
        for n in NM:
            if re.search(r'\b'+n+r'\b',m.group(1)): have.add(n)
    s='No figure on places or selection was found for '+_join([THE.get(n,n) for n in NM if n in have])+'.'
    if m: t=t[:m.start()]+s+t[m.end():]
    else:
        i=t.index('Country & School'); j=t.index('\\end{tabularx}}\n',i)+len('\\end{tabularx}}\n')
        n=t[j:j+400]
        t=t[:j]+'\\par\\smallskip{\\small '+s+'}\n'+t[j:]
    _put(t)
def addsel(line,before=None):
    """add a row to the school table (full line), before the row of country `before` or at the end"""
    t=_get(); i=t.index('Country & School'); e=t.index('\\bottomrule',i)
    if before: e=t.index('\n'+before+' & ',i)+1
    _put(t[:e]+line+'\n'+t[e:])
def last(sentence):
    pass
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); CN['in']='India'
CU=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP'); CU['in']='INR'
def E(cc,pt,lo,hi,formula,inputs,src,method,per='year',n='',year=None,basis='total',pre=None):
    """an estimated cell with its ledger row <prefix>:<cc>-est-<pt>"""
    import csv as _c
    f=f'{R}/sources/ledger/{cur}.md'; t=open(f,encoding='utf8').read(); pre=pre or re.search(r'prefix `(\w+)`',t).group(1)
    i=f'{pre}:{cc}-est-{pt}'; q=f'{lo}' if lo==hi else f'{lo}; {hi}'
    lab='2--3' if pt=='2-3' else pt
    led(f"| {i} | Estimate, {CN[cc]}, {lab} years: {formula} ({inputs}) | {q} | {CU[cc]} a {per} | {src} | 2026-12-23 |")
    kw=dict(low=lo,high=hi,period=per,per_year=n,kind='E',basis=basis,ledger=f'{i} {inputs}',method=method)
    if year: kw['year']=year
    cells(cc,[pt],**kw)
def note(cc,text):
    f=f'{R}/data/pay/{cur}.csv'; rows=list(csv.DictReader(open(f,encoding='utf8'))); k=0
    for x in rows:
        if x['cc']==cc: x['note']=text if k==0 else ''; k+=1
    _w(f,rows)
def how(text,slug=None):
    """append to the measure box how the estimates were made (once)"""
    if slug: S(slug)
    t=_get(); m=re.search(r'\\begin\{measure\}\n(.*?)\n\\end\{measure\}',t,re.S); b,s,c=m.group(1).partition('% ledger')
    if text.strip() in b: return
    _put(t[:m.start(1)]+b.rstrip()+' '+text.strip()+' '+s+c+t[m.end(1):])
def x(old,new):
    """replace inside the measure box; text may be wrapped"""
    t=_get(); m=re.search(r'\\begin\{measure\}\n(.*?)\n\\end\{measure\}',t,re.S); b=m.group(1)
    rx=re.compile(r'\s+'.join(map(re.escape,old.split())))
    if len(rx.findall(b))!=1: bad.append((cur,len(rx.findall(b)),'BOX '+old[:80])); print('!! box',cur,old[:80]); return
    b=rx.sub(lambda k:new,b); _put(t[:m.start(1)]+b+t[m.end(1):])
def w(old,new):
    """replace anywhere; the text may be wrapped over lines"""
    t=_get(); rx=re.compile(r'\s+'.join(map(re.escape,old.split()))); n=len(rx.findall(t))
    if n!=1: bad.append((cur,n,old[:90])); print('!!',cur,n,old[:90]); return
    _put(rx.sub(lambda k:new,t))
