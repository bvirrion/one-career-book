"""Book 13: pay rows of neighbouring jobs side by side, by country. fam13.py cc,cc...  (k local currency; kind; short source ids)"""
import csv,sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat13 import order,R
FAM=[('games',['game-artist','3d-modeller','concept-artist','game-designer','visual-effects-artist','animator','motion-graphics-designer'])]
for cc in sys.argv[1].split(','):
    print('##',cc)
    for s in order:
        o=[];src=set()
        for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')):
            if r['cc']!=cc: continue
            if r['point']=='none': o.append('NONE'); continue
            k=float(r['per_year'] or 1); l,h=float(r['low'])*k,float(r['high'])*k
            f=lambda v:'%.3g'%(v/1000 if v<3e7 else v/1e6)
            o.append(f(l)+('-'+f(h) if h!=l else '')+r['kind'])
            src|={x.split(':')[1] if ':' in x else x for x in r['ledger'].replace(',',' ').split() if '-est' not in x and 'calc' not in x}
        print(s[:22],' '.join(o),'<',' '.join(sorted(src))[:80])
