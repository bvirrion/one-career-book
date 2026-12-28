"""Rewrite the Pay line of the at-a-glance box from the pay table: python3 glance.py <slug> ... (from the repo root)."""
import csv,re,sys
NAME=dict(fr='France',nl='the Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='the US',uk='the UK')
NAME['in']='India'
def glance(s):
    u=list(csv.DictReader(open(f'figdata/out/{s}_usd.csv'))); led={(r['cc'],r['point']):r['ledger'].split() for r in csv.DictReader(open(f'data/pay/{s}.csv'))}
    ids=[]; part=[]
    for pt in ('0','10'):
        q=[r for r in u if r['point']==pt]
        mid=lambda r: float(r['usd_low'])+float(r['usd_high'])
        a=min(q,key=mid); b=max(q,key=mid)
        def fmt(r,k): return f"\\usd{{{r[k]}}} "+("a year " if pt=='0' and k=='usd_low' else '')+f"({NAME[r['cc']]}{', estimate' if r['kind']=='E' else ''})"
        part.append(fmt(a,'usd_low')+' to '+fmt(b,'usd_high'))
        for r in (a,b):
            for i in led[r['cc'],pt]:
                if i not in ids: ids.append(i)
    return f"\\glance{{Pay}}{{From {part[0]} at the start; after ten years from {part[1]}.}}% ledger: {', '.join(ids)}"
if __name__=='__main__':
    for s in sys.argv[1:]:
        p=f'parts/book9/careers/{s}.tex'; t=open(p,encoding='utf8').read()
        t2=re.sub(r'^\\glance\{Pay\}.*$',lambda m: glance(s),t,flags=re.M); open(p,'w',encoding='utf8').write(t2); print(s,'changed' if t!=t2 else 'same')
