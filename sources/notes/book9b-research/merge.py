#!/usr/bin/env python3
"""merge.py <slug>: chap/<slug>.txt from the rewritten prose chap2/<slug>.txt and the figures and tables of the first version
(chap-first/). KEEP HEAD|IMG|ROUTE|LADDER|T1|T2; @E@ = number of estimated cells; PAY = the glance line on pay."""
import sys, csv, re
R='/home/bvirrion/repositories/one-course/one-career-book/'; N=R+'sources/notes/book9b-research/'; s=sys.argv[1]
old=open(f'{N}chap-first/{s}.txt').read().split('\n'); new=open(f'{N}chap2/{s}.txt').read().split('\n')
T=[];g=[]
for l in old+['']:
    if l.startswith('T '): g.append(l)
    elif g: T.append(g); g=[]
pay=list(csv.DictReader(open(f'{R}data/pay/{s}.csv'))); E=sum(r['kind']=='E' for r in pay)
led={(r['cc'],r['point']):r['ledger'].split()[0] for r in pay}
u=[(r['cc'],r['point'],float(r['usd_low']),float(r['usd_high'])) for r in csv.DictReader(open(f'{R}figdata/out/{s}_usd.csv'))]
C=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); C['in']='India'
lo=min((x for x in u if x[1]=='0'),key=lambda x:x[2]); hi=max((x for x in u if x[1]=='0'),key=lambda x:x[3]); top=max((x for x in u if x[1]=='10'),key=lambda x:x[3])
PAY=f'G Pay | From USD{lo[2]:.0f} a year ({C[lo[0]]}) to USD{hi[3]:.0f} ({C[hi[0]]}) at the start; after ten years, up to USD{top[3]:.0f} ({C[top[0]]}). %% '+', '.join(dict.fromkeys(led[(x[0],x[1])] for x in (lo,hi,top)))
out=[]
for l in new:
    if l=='KEEP HEAD': out+=[x for x in old if x.startswith('@') and not x.startswith('@cap')]
    elif l=='KEEP IMG': out+=[x for x in old if x.startswith('IMG ')]
    elif l in('KEEP ROUTE','KEEP LADDER'): out+=[x for x in old if x.startswith(l[5:]+' ')]
    elif l in('KEEP T1','KEEP T2'): out+=T[int(l[-1])-1]
    elif l=='PAY': out.append(PAY)
    else: out.append(l.replace('@E@',str(E)))
open(f'{N}chap/{s}.txt','w').write('\n'.join(out)); print(PAY, '| E', E)
