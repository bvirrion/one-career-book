"""Pay inside a family of neighbouring jobs. python3 family_check.py <book> [factor]
A cell is listed when the career's place in its group (PPP pay / group median of the country)
is far from the place the same career has in the other countries. A listed cell is a question, not an error."""
import csv,glob,re,sys,statistics as st
n=sys.argv[1]; F=float(sys.argv[2]) if len(sys.argv)>2 else 1.6
def read(p):
    try: return list(csv.DictReader(open(p,encoding='utf8')))
    except FileNotFoundError: return []
tot=0
for g in sorted(glob.glob(f'parts/book{n}/groups/*.tex')):
    S=re.findall(r'careers/([a-z0-9-]+)',open(g).read()); V={};K={}
    for s in S:
        for r in read(f'figdata/out/{s}_ppp.csv'):
            if r['ppp']: V[s,r['cc'],r['point']]=float(r['ppp'])
        for r in read(f'data/pay/{s}.csv'): K[s,r['cc'],r['point']]=r['kind']
    ccs=sorted({k[1] for k in V}); out=[]
    for pt in ('0','10'):
        med={c:st.median([V[s,c,pt] for s in S if (s,c,pt) in V] or [1]) for c in ccs}
        for s in S:
            R={c:V[s,c,pt]/med[c] for c in ccs if (s,c,pt) in V}
            if len(R)<4: continue
            m=st.median(R.values())
            for c,x in R.items():
                q=x/m
                if q>F or q<1/F: out.append((max(q,1/q),f'{s} {c} {pt}y {K.get((s,c,pt),"?")}: {q:.2f} x its usual place'))
    out.sort(reverse=True); tot+=len(out)
    print(f'## {g.split("/")[-1][:-4]}: {len(S)} careers, {len(out)} cells'); [print('  ',t) for _,t in out]
print(f'book {n}: {tot} cells beyond a factor of {F}')
