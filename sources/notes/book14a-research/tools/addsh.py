# addsh.py : adds shared sources and rows to study-14a-pay.md or study-14a-schools.md
import re,sys
B='/home/bvirrion/repositories/one-course/one-career-book/sources/ledger/'
def add(f,sources,rows,pre,date='2026-12-23'):
    p=B+f; L=open(p,encoding='utf-8').read().rstrip('\n').split('\n')
    s=[i for i,l in enumerate(L) if re.search(r'\| https?://\S+ \|\s*$',l)][-1]
    for k,t,u in sources:
        if any(l.startswith('| '+k+' |') for l in L): print('have source',k); continue
        s+=1; L.insert(s,f'| {k} | {t} | {u} |')
    for i,q,v,un,k in rows:
        id=f'{pre}:{i}'
        L=[l for l in L if not l.startswith(f'| {id} |')]
        L.append(f'| {id} | {q} | {v} | {un} | {k} | {date} |')
    open(p,'w',encoding='utf-8').write('\n'.join(L)+'\n'); print(len(rows),'rows in',f)
