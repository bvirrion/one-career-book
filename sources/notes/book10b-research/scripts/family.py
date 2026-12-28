#!/usr/bin/env python3
"""family.py <group|slug,slug> [cc ...]: pay rows of neighbours side by side, country by country (local, thousands)."""
import csv,sys,re,os
R='/home/bvirrion/repositories/one-course/one-career-book/'
O="fr nl es pt br in id sa us uk".split()
def slugs(a):
    p=R+'parts/book10/groups/%s.tex'%a
    if os.path.exists(p): return re.findall(r'^\\input\{parts/book10/careers/([^}]+)',open(p).read(),re.M)
    return a.split(',')
S=slugs(sys.argv[1]); cs=sys.argv[2:] or O
D={}
for s in S:
    for r in csv.DictReader(open(R+'data/pay/%s.csv'%s)):
        D.setdefault((s,r['cc']),[]).append(r)
def a(r):
    m=float(r['per_year'] or 1); sc=1e6 if r['cc']=='id' else 1e3
    lo,hi=float(r['low'] or 0)*m/sc,float(r['high'] or r['low'] or 0)*m/sc
    f=lambda x:('%.0f'%x if x>=100 else '%.1f'%x)
    return (f(lo) if abs(hi-lo)<.05 else f(lo)+'-'+f(hi))+r['kind']+('+' if r['basis']=='total' else '')
for c in cs:
    print('=='+c)
    for s in S:
        rr=D.get((s,c),[])
        ids=[]
        for r in rr:
            for i in r['ledger'].split():
                if ('-est-' in i) or i.startswith(('bizbpay:place','minw')) : continue
                if i not in ids: ids.append(i)
        print('%-24s %s | %s'%(s[:24],'  '.join('%-13s'%a(r) for r in rr),' '.join(ids)[:110]))
