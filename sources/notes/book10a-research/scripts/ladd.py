# ladd.py slug prefix < lines:  S|key|source|url   R|id|claim|value|unit|key   X|id  (delete) ; same id replaces
import sys,re
slug,prefix=sys.argv[1:3]; p=f'/home/bvirrion/repositories/one-course/one-career-book/sources/ledger/{slug}.md'
L=open(p,encoding='utf8').read().rstrip('\n').split('\n'); D='2026-12-23'
def lastrow(tag):
    i=next(k for k,l in enumerate(L) if l.startswith(tag)); j=i
    for k in range(i,len(L)):
        if L[k].startswith('|'): j=k
        elif L[k].startswith('## ') and k>i: break
    return j
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip(): continue
    f=[x.strip() for x in l.split('|')]
    if f[0]=='S':
        r=f'| {f[1]} | {f[2]} | {f[3]} |'; pre=f'| {f[1]} |'; tag='## Sources'
    elif f[0]=='R':
        assert len(f)==6,(len(f),l); r=f'| {prefix}:{f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | {D} |'; pre=f'| {prefix}:{f[1]} |'; tag='## Rows'
    elif f[0]=='X':
        n=len(L); L=[x for x in L if not x.startswith(f'| {prefix}:{f[1]} |') and not x.startswith(f'| {f[1]} |')]; assert len(L)<n,f[1]; continue
    else: raise SystemExit('bad '+l)
    k=[i for i,x in enumerate(L) if x.startswith(pre)]
    if k: L[k[0]]=r
    else: L.insert(lastrow(tag)+1,r)
open(p,'w',encoding='utf8').write('\n'.join(L)+'\n')
