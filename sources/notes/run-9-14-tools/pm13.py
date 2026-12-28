import csv,sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat13 import order
a,b=int(sys.argv[1]),int(sys.argv[2]); W=int(sys.argv[3]) if len(sys.argv)>3 else 170
for s in order[a-1:b]:
    R=list(csv.DictReader(open(f'data/pay/{s}.csv'))); print('##',s,sum(r['kind']=='E' for r in R))
    for cc in 'fr nl es pt br in id sa us uk'.split():
        q=[r for r in R if r['cc']==cc]; k=''.join(r['kind'] for r in q)
        v=' '.join(r['low']+('-'+r['high'] if r['high']!=r['low'] else '') for r in q)
        m=[]; 
        for r in q:
            t=(r['method'] or '').strip()
            if r['kind']=='E' and t and t[:60] not in [x[:60] for x in m]: m.append(t)
        print(cc,k,v,'/'+q[0]['period'][0],'|',' || '.join(x[:W] for x in m))
