"""Helpers of the fixer of half 13A (2026-12-24), on top of edit13.py. est(): an estimated cell and its ledger row; box13(): the
measure box with the ledger ids of the pay file; sync(slugs): tables, number of E cells, glance line, orphan est rows."""
import sys,os,re,csv,subprocess,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import edit13 as e
from edit13 import *
from half13a import A,R
D='2026-12-24'
def pre(): return re.search(r'prefix `(\w+)`',open(f'{R}/sources/ledger/{e.cur}.md').read()).group(1)
def rows(s=None): return list(csv.DictReader(open(f'{R}/data/pay/{s or e.cur}.csv',encoding='utf8')))
def est(cc,pt,lo,hi,formula,inputs,method,src=None,per='year',n='',year=2026,basis='base'):
    i=f'{pre()}:{cc}-est-{pt}'; q=f'{lo}' if lo==hi else f'{lo}; {hi}'; lab='2--3' if pt=='2-3' else pt
    if not src: src=srcof(inputs.split()[0])
    led(f"| {i} | Estimate, {CN[cc]}, {lab} years: {formula} ({', '.join(inputs.split())}) | {q} | {CU[cc]} a {per} | {src} | {D} |")
    cells(cc,[pt],low=lo,high=hi,period=per,per_year=n,year=year,kind='E',basis=basis,ledger=f'{i} {inputs}',method=method)
_S={}
def srcof(i):
    if not _S:
        import glob
        for f in glob.glob(f'{R}/sources/ledger/*.md'):
            for l in open(f,encoding='utf8'):
                m=re.match(r'\|\s*([\w-]+:[\w.-]+)\s*\|',l)
                if m: _S[m[1]]=[x.strip() for x in l.strip().strip('|').split('|')][-2]
    return _S[i]
def box13(text):
    ids=[]
    for r in rows():
        for i in r['ledger'].split():
            if i not in ids: ids.append(i)
    n=sum(r['kind']=='E' for r in rows()); t=' '.join(text.split())
    t+=f' {n} cells marked \\textsf{{E}} are estimates.'
    import textwrap
    box(textwrap.fill(t,125,break_long_words=False,break_on_hyphens=False),', '.join(ids))
def orphans(s):
    f=f'{R}/sources/ledger/{s}.md'; t=open(f,encoding='utf8').read().split('\n'); use=open(f'{R}/data/pay/{s}.csv').read()+open(f'{R}/parts/book13/careers/{s}.tex').read()
    out=[l for l in t if (m:=re.match(r'\|\s*([\w-]+:\w\w-est[\w-]*)\s*\|',l)) and not re.search(re.escape(m[1])+r'(?![\w-])',use)]
    if out: open(f,'w',encoding='utf8').write('\n'.join(l for l in t if l not in out)); print('orphans',s,len(out))
def sync(sl):
    subprocess.run(['python3','sources/notes/run-9-14-tools/sync13a.py',*sl],cwd=R,check=True)
def toE(cc,pts,formula,method):
    """turn existing cells into estimates with a ledger row, same values"""
    for r in rows():
        if r['cc']==cc and (pts=='*' or r['point'] in pts):
            inp=' '.join(i for i in r['ledger'].split() if '-est-' not in i); f=lambda v:int(float(v)) if float(v)==int(float(v)) else float(v)
            est(cc,r['point'],f(r['low']),f(r['high']),formula,inp,method,per=r['period'],n=r['per_year'],year=r['year'],basis=r['basis'])
# --- text (2026-12-24, second part)
def w(old,new,ids=None):
    """replace `old` (spaces and line breaks alike) once; with ids, the next ledger comment too"""
    t=e._get(); rx=r'\s+'.join(re.escape(x) for x in old.split()); m=list(re.finditer(rx,t))
    if len(m)!=1: e.bad.append((e.cur,len(m),old[:90])); print('!!w',e.cur,len(m),old[:90]); return
    a,b=m[0].span(); rest=t[b:]
    if ids: rest=re.sub(r'% ledger:.*','% ledger: '+ids,rest,count=1)
    if new=='' and rest[:1]==' ' and t[a-1:a] in (' ','\n'): rest=rest[1:]
    e._put(t[:a]+new+rest)
def para(title,new,ids=None):
    """rewrite the paragraph \\paragraph{title} up to its ledger comment; new=None deletes it"""
    t=e._get(); k=t.count('\\paragraph{'+title+'}')
    if k!=1: e.bad.append((e.cur,k,title)); print('!!para',e.cur,k,title); return
    a=t.index('\\paragraph{'+title+'}'); m=re.compile(r'% ledger:.*').search(t,a); b=m.end()
    assert t.find('\n\n',a)==-1 or t.find('\n\n',a)>=b,(e.cur,title)
    if new is None: t2=t[:a].rstrip('\n')+'\n\n'+t[b:].lstrip('\n')
    else: 
        import textwrap
        t2=t[:a]+textwrap.fill(' '.join(new.split()),125,break_long_words=False,break_on_hyphens=False)+' '+('% ledger: '+ids if ids else m.group(0))+t[b:]
    e._put(t2)
def gl(key,new,ids=None):
    p('\\glance{'+key+'}','\\glance{'+key+'}{'+new+'}',ids)
def source(key,desc,url,ledger=None):
    f=f'{R}/sources/ledger/{ledger or e.cur}.md'; t=open(f,encoding='utf8').read().split('\n')
    if any(l.startswith(f'| {key} |') for l in t): return
    i=t.index('## Rows'); j=max(k for k in range(i) if t[k].startswith('| ')); t.insert(j+1,f'| {key} | {desc} | {url} |'); open(f,'w',encoding='utf8').write('\n'.join(t))
def lg(i,text,q,u,src): led(f'| {i} | {text} | {q} | {u} | {src} | {D} |')
def mark(which,line,sub,word,why):
    """first word of the finding on `line` (1-based) that contains `sub`; word 'part' adds only at the end"""
    f=f'{R}/sources/notes/book13-step3-findings-{which}.md'; t=open(f,encoding='utf8').read().split('\n'); l=t[line-1]
    if sub not in l: print('!!mark',which,line,sub,'|',l[:90]); return
    if word=='part': t[line-1]=l+' '+why
    else: t[line-1]=re.sub(r'^\w+(?: \([^|]*\))? \|',lambda m:f'{word} ({why}) |',l,count=1)
    open(f,'w',encoding='utf8').write('\n'.join(t))
