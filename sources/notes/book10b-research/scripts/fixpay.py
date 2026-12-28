#!/usr/bin/env python3
"""fixpay.py <specfile>: replace country rows of data/pay/<slug>.csv and their -est- ledger rows.
Spec blocks:  @slug cc | note      then four lines (0, 2-3, 5, 10):  low[-high] KIND[+] period/per_year year ids... ; method
A kind E cell gets its row <prefix>:<cc>-est-<point>. Old est rows of the country go out when no cell uses them."""
import csv,sys,re,io,os
R='/home/bvirrion/repositories/one-course/one-career-book/'
P=['0','2-3','5','10']; H='cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')
SRC={}
for f in os.listdir(R+'sources/ledger'):
    if not f.endswith('.md'): continue
    for l in open(R+'sources/ledger/'+f,encoding='utf8'):
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]
        if len(c)>=6 and ':' in c[0]: SRC[c[0]]=(f,c[4])
def prefix(slug):
    m=re.search(r'prefix `([a-z0-9]+)`',open(R+'sources/ledger/%s.md'%slug).read()); return m[1]
def run(slug,cc,note,cells):
    pf=prefix(slug); p=R+'data/pay/%s.csv'%slug
    rows=list(csv.reader(open(p,encoding='utf8')))
    new=[]; est=[]
    for pt,c in zip(P,cells):
        left,_,meth=c.partition(';'); t=left.split(); v=t[0].split('-'); lo,hi=v[0],v[-1]
        kind=t[1][0]; basis='total' if '+' in t[1] else 'base'; per,_,py=t[2].partition('/'); ids=t[4:]
        for i in ids: assert i in SRC,(slug,i)
        meth=meth.strip()
        if kind=='E':
            assert meth,(slug,cc,pt); eid='%s:%s-est-%s'%(pf,cc,pt)
            val=lo if lo==hi else lo+'--'+hi
            est.append('| %s | Estimate, %s, %s years: %s; from %s | %s | per %s | %s | 2026-12-24 |'%(eid,cc.upper(),pt,meth,' '.join(ids),val,per,SRC[ids[0]][1]))
            ids=[eid]+ids
        new.append([cc,pt,lo,hi,per,py,t[3],kind,basis,' '.join(ids),note if pt=='0' else '',meth if kind=='E' else ''])
    i=next(k for k,r in enumerate(rows) if r and r[0]==cc)
    rows=[r for r in rows if not(r and r[0]==cc)]; rows[i:i]=new
    b=io.StringIO(); csv.writer(b,lineterminator='\n').writerows(rows); open(p,'w',encoding='utf8').write(b.getvalue())
    lp=R+'sources/ledger/%s.md'%slug; L=open(lp,encoding='utf8').read().rstrip('\n').split('\n')
    rx=re.compile(r'\| *%s:%s-est-(0|2-3|5|10) *\|'%(pf,cc))
    k=[x for x,l in enumerate(L) if rx.match(l)]
    gone={re.match(r'\| *(\S+)',L[x])[1] for x in k}-{re.match(r'\| (\S+)',e)[1] for e in est}
    at=k[0] if k else len(L); L=[l for l in L if not rx.match(l)]; L[at:at]=est
    open(lp,'w',encoding='utf8').write('\n'.join(L)+'\n')
    tex=open(R+'parts/book10/careers/%s.tex'%slug).read()
    left=[g for g in gone if g in tex]
    print(slug,cc,'ok','STALE in tex: '+' '.join(left) if left else '')
S=open(sys.argv[1],encoding='utf8').read()
for b in re.split(r'^@',S,flags=re.M)[1:]:
    ls=[l for l in b.strip().split('\n') if l.strip() and not l.startswith('#')]
    head,_,note=ls[0].partition('|'); slug,cc=head.split(); assert len(ls)==5,(slug,cc,len(ls))
    run(slug,cc,note.strip(),ls[1:])
