from ed import *
def ns(s,key,txt,url):
    p=lp(s); L=open(p,encoding='utf8').read().split('\n')
    if not any(l.startswith(f'| {key} |') for l in L):
        a=[i for i,l in enumerate(L) if l.startswith('## Rows')][0]
        while not L[a-1].startswith('|'): a-=1
        L.insert(a,f'| {key} | {txt} | {url} |'); open(p,'w',encoding='utf8').write('\n'.join(L))
def recite(s,old,new,n=1):
    p=path(s); t=open(p,encoding='utf8').read(); k=t.count('% ledger: '+old+'\n')
    if n and k!=n: print('!! recite',s,old,k)
    open(p,'w',encoding='utf8').write(t.replace('% ledger: '+old+'\n','% ledger: '+new+'\n'))
def swap(s,ids,default):
    """drop ids from comments; where nothing is left, put default (after checking that it supports)"""
    p=path(s); t=open(p,encoding='utf8').read()
    def f(m):
        a=[x.strip() for x in m[1].split(',')]; b=[x for x in a if x not in ids]
        if a!=b and not b:
            b=[default] if isinstance(default,str) else list(default)
            i=t.rfind('\n',0,m.start()); print('~~',s,re.sub(r'\s+',' ',t[max(0,m.start()-160):m.start()]),'=>',b)
        return '% ledger: '+', '.join(b)
    t2=re.sub(r'% ledger: *([^\n]*)',f,t); open(p,'w',encoding='utf8').write(t2)
