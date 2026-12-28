"""Pay rows with notes, methods, ledger ids of a country across Book 12: meth12.py cc [slug...]"""
import csv,sys
from mat12 import order,R
cc=sys.argv[1]
for n,s in enumerate(order,1):
    if len(sys.argv)>2 and s not in sys.argv[2:]: continue
    print('##',n,s)
    for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')):
        if r['cc']==cc: print('  ',r['point'],r['low'],r['high'] if r['high']!=r['low'] else '',r['period'],r['per_year'],r['kind'],r['basis'],'|',r['ledger'],'|',r['note'],'|',r['method'])
