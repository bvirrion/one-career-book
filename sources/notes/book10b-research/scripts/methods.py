import csv,sys
for s in sys.argv[2:]:
    d={}
    for r in csv.DictReader(open('data/pay/%s.csv'%s)):
        if r['kind']=='E' and r['cc'] in sys.argv[1].split(','): d.setdefault(r['cc'],[]).append(r['point']+': '+r['method'])
    print('#',s); [print('  ',c,' | '.join(v)) for c,v in d.items()]
