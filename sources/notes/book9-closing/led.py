"""Ledger edits. src(file,key,title,url); row(file,id,claim,value,unit,key); drop(file,*ids or keys); rekey(file,id,key); csvsub(slug,old,new)."""
import re
L='sources/ledger/%s.md'
def rd(p): return open(p,encoding='utf8').read()
def wr(p,t): open(p,'w',encoding='utf8').write(t)
def lines(f): return rd(L%f).split('\n')
def first(l): return l.strip('| ').split('|')[0].strip() if l.startswith('|') else None
def src(f,k,t,u):
    X=lines(f)
    if any(first(l)==k for l in X): print('!! source there',f,k);return
    i=max(n for n,l in enumerate(X) if re.match(r'\| [A-Z0-9][A-Z0-9-]+ \|',l) or l.startswith('| key |') or (l.startswith('|---') and X[n-1].startswith('| key')))
    X.insert(i+1,f'| {k} | {t} | {u} |');wr(L%f,'\n'.join(X))
def row(f,i,c,v,u,k):
    X=lines(f);new=f'| {i} | {c} | {v} | {u} | {k} | 2026-12-23 |'
    for n,l in enumerate(X):
        if first(l)==i: X[n]=new;wr(L%f,'\n'.join(X));return
    j=max(n for n,l in enumerate(X) if re.match(r'\| [a-z0-9]+:',l));X.insert(j+1,new);wr(L%f,'\n'.join(X))
def drop(f,*ids):
    X=lines(f)
    for i in ids:
        if not any(first(l)==i for l in X): print('!! not there',f,i)
    wr(L%f,'\n'.join(l for l in X if first(l) not in ids))
def rekey(f,i,k):
    X=lines(f);h=0
    for n,l in enumerate(X):
        if first(l)==i: c=l.strip().strip('|').split('|');c[-2]=f' {k} ';X[n]='|'+'|'.join(c)+'|';h=1
    if not h: print('!! rekey',i)
    wr(L%f,'\n'.join(X))
def srcurl(f,k,t,u):
    X=lines(f);h=0
    for n,l in enumerate(X):
        if first(l)==k: X[n]=f'| {k} | {t} | {u} |';h=1
    if not h: print('!! srcurl',k)
    wr(L%f,'\n'.join(X))
def csvsub(s,o,n,count=None):
    p=f'data/pay/{s}.csv';t=rd(p)
    if o not in t: print('!! csv',s,o[:60]);return
    wr(p,t.replace(o,n))
def texid(s,o,n):
    p=f'parts/book9/careers/{s}.tex';t=rd(p);r=re.escape(o)+r'(?![\w-])'
    def f(m):
        ids=[x.strip() for x in m[1].split(',')];out=[]
        for x in ids: out+= (n.split() if x==o else [x])
        return '% ledger: '+', '.join(dict.fromkeys(x for x in out if x))
    wr(p,re.sub(r'% ledger: *([^\n]*)',lambda m:f(m) if re.search(r,m[1]) else m[0],t))
def csvid(s,o,n):
    p=f'data/pay/{s}.csv';wr(p,re.sub(re.escape(o)+r'(?![\w-])',n,rd(p)))
