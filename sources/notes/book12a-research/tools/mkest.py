#!/usr/bin/env python3
"""mkest.py <slug> <prefix> <job words>: prints ledger rows for the E cells of data/pay/<slug>.csv (between markers in the ledger)."""
import csv,sys,re,glob
slug,pre,job=sys.argv[1:4]
key={}
for f in glob.glob('sources/ledger/*.md')+glob.glob('sources/data_ledger.md'):
    for l in open(f,encoding='utf-8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)==6 and ':' in c[0]: key[c[0]]=c[4]
N=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom');N['in']='India'
C=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP');C['in']='INR'
rows=[]
last={}
for r in csv.DictReader(open(f'data/pay/{slug}.csv',encoding='utf-8')):
    if r['kind']!='E': continue
    own=f"{pre}:{r['cc']}-est-{r['point']}"
    ids=r['ledger'].split()
    if own not in ids: print('MISSING own id',own,file=sys.stderr)
    src=[i for i in ids if i!=own]
    k=next((key[i] for i in src if i in key),None)
    if not k: print('no source key for',own,file=sys.stderr); k='?'
    v=r['low'] if r['high'] in ('',r['low']) else r['low']+'--'+r['high']
    m=r['method'].replace('\\,','').replace('\\%','%')
    rows.append(f"| {own} | Estimate, {N[r['cc']]}, {job}, {r['point'].replace('-','--')} years: {m} ({', '.join(src)}) | {v} | {C[r['cc']]} a {r['period']} | {k} | 2026-12-23 |")
f=f'sources/ledger/{slug}.md'; s=open(f,encoding='utf-8').read()
a,b='<!-- estimates -->\n','<!-- /estimates -->\n'
new=a+'\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n'+'\n'.join(rows)+'\n\n'+b
s=re.sub(re.escape(a)+'.*?'+re.escape(b),lambda m:new,s,flags=re.S) if a in s else s.rstrip('\n')+'\n\n'+new
open(f,'w',encoding='utf-8').write(s); print(len(rows),'estimate rows')
# copy missing source lines
srcl={}
for g in ['sources/ledger/study-12a-teachpay.md']+sorted(glob.glob('sources/ledger/study-*.md'))+sorted(glob.glob('sources/ledger/*.md')):
    for l in open(g,encoding='utf-8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)==3 and c[2].startswith('http'): srcl.setdefault(c[0],l.rstrip('\n'))
s=open(f,encoding='utf-8').read().split('\n')
have=set(); used=set(); lastsrc=None
for i,l in enumerate(s):
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)==3 and c[2].startswith('http'): have.add(c[0]); lastsrc=i
    if len(c)==6 and ':' in c[0]: used.add(c[4])
add=[srcl[k] for k in sorted(used-have) if k in srcl]
for k in sorted(used-have):
    if k not in srcl: print('source line not found:',k,file=sys.stderr)
s[lastsrc+1:lastsrc+1]=add
open(f,'w',encoding='utf-8').write('\n'.join(s)); print(len(add),'source lines copied')
