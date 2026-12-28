import csv,sys
for s in sys.argv[1:]:
  print("##",s); out={}
  for r in csv.DictReader(open(f"data/pay/{s}.csv")):
    d=out.setdefault(r['cc'],{'v':[],'k':'','u':r['period']+('x'+r['per_year'] if r['per_year'] else ''),'n':r['note'],'m':r['method'],'l':r['ledger']})
    d['v'].append(r['low'] if r['low']==r['high'] else r['low']+'-'+r['high']); d['k']+=r['kind'] or r['point']
  for c,d in out.items(): print(c,d['k'],d['u'],' / '.join(d['v']),'|',d['n'][:130],'|',d['l'][:60],'|',d['m'][:45] if d['m'] else '')
