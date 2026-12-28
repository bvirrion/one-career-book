"""payline.py <slug>: replaces PAY and @E@ in chap/<slug>.txt from the pay table (or refreshes the line made before)."""
import sys,csv,re
R='/home/bvirrion/repositories/one-course/one-career-book/'; s=sys.argv[1]; p=f'{R}sources/notes/book9b-research/chap/{s}.txt'; t=open(p).read()
pay=list(csv.DictReader(open(f'{R}data/pay/{s}.csv'))); E=sum(r['kind']=='E' for r in pay)
led={(r['cc'],r['point']):r['ledger'].split()[0] for r in pay}
u=[(r['cc'],r['point'],float(r['usd_low']),float(r['usd_high'])) for r in csv.DictReader(open(f'{R}figdata/out/{s}_usd.csv'))]
C=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); C['in']='India'
lo=min((x for x in u if x[1]=='0'),key=lambda x:x[2]); hi=max((x for x in u if x[1]=='0'),key=lambda x:x[3]); top=max((x for x in u if x[1]=='10'),key=lambda x:x[3])
L=f'G Pay | From USD{lo[2]:.0f} a year ({C[lo[0]]}) to USD{hi[3]:.0f} ({C[hi[0]]}) at the start; after ten years, up to USD{top[3]:.0f} ({C[top[0]]}). %% '+', '.join(dict.fromkeys(led[(x[0],x[1])] for x in (lo,hi,top)))
t=re.sub(r'^(PAY|G Pay \|.*)$',lambda m:L,t,flags=re.M); t=re.sub(r'(@E@|\d+) cells \(\\textsf\{E\}\)',lambda m:f'{E} cells (\\textsf{{E}})',t); open(p,'w').write(t); print(L,'| E',E)
