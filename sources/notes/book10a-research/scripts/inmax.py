import csv,re,sys
s=sys.argv[1:] or re.findall(r'^\| \d+ \| [^|]+\| ([a-z-]+) \| [a-z]+ \| done',open('sources/BOOK10A_PROGRESS.md').read(),re.M)
for x in s:
    r=list(csv.DictReader(open(f'figdata/out/{x}_ppp.csv')))
    out=[]
    for p in ['0','2-3','5','10']:
        m={y['cc']:float(y['ppp']) for y in r if y['point']==p}
        t=sorted(((v,c) for c,v in m.items()),reverse=True)[:3]
        out.append(p+': '+' '.join(f'{c}{v/1000:.0f}' for v,c in t)+f" (in{m.get('in',0)/1000:.0f})")
    print(x,'|',' | '.join(out))
