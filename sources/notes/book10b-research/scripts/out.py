# rank check: country points against the median of the other countries (PPP)
import csv,statistics as st,sys
for s in sys.argv[1:]:
    D={}
    for r in csv.DictReader(open(f'figdata/out/{s}_ppp.csv')):
        k=list(r.values()); D.setdefault(r.get('point',k[1]),{})[r.get('cc',k[0])]=float(k[-1] or 0)
    o=[]
    for p in ('0','5','10'):
        v=D.get(p,{})
        for c,x in v.items():
            m=st.median([y for d,y in v.items() if d!=c])
            if x>1.8*m: o.append(f'{c}@{p} {x/1000:.0f}k vs {m/1000:.0f}k ({x/m:.1f})')
    print(s,'|','; '.join(o))
