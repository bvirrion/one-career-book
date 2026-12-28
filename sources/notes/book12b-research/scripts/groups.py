import csv,collections,sys
S="psychologist counselling-psychologist educational-psychologist occupational-psychologist neuropsychologist psychotherapist counsellor addiction-counsellor clinical-psychologist forensic-psychologist health-psychologist sports-psychologist".split()
g=collections.defaultdict(list)
for n,s in enumerate(S,1):
    rows=[r for r in csv.reader(open(f'data/pay/{s}.csv',encoding='utf8')) if r and not r[0].startswith('#') and len(r)>8]
    by=collections.defaultdict(list); k=collections.Counter(); e=collections.Counter()
    for r in rows:
        if len(r[0])!=2: continue
        by[r[0]].append(tuple(r[2:4])); k[r[7]]+=1
        if r[7]=='E': e[r[0]]+=1
    print(n,s,dict(k),' '.join(f'{a}{b}' for a,b in e.items()))
    for c,v in by.items(): g[c,tuple(v)].append(n)
for c in 'fr nl es pt br in id sa us uk'.split(): print(c,[v for (a,_),v in g.items() if a==c and len(v)>1])
