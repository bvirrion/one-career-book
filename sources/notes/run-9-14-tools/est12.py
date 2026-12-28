"""Estimated cells of Book 12, short: est12.py <slug...>"""
import csv,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat12 import order,R
for s in (sys.argv[1:] or order):
    d={}
    for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')): d.setdefault(r['cc'],[]).append(r)
    print('##',s,sum(x['kind']=='E' for v in d.values() for x in v))
    for cc,v in d.items():
        k=''.join(x['kind'] for x in v)
        f=lambda x:('%.4g'%(float(x['low'])*float(x['per_year'] or 1)/1000))+('-%.4g'%(float(x['high'])*float(x['per_year'] or 1)/1000) if x['high']!=x['low'] else '')
        m=[]
        for x in v:
            if x['method'] and x['method'] not in m: m.append(x['method'])
        print('  ',cc,k,' '.join(map(f,v)),'|',v[0]['note'][:120],'|',' // '.join(m)[:230])
