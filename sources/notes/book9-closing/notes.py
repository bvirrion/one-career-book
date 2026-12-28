import csv,sys,re
part=sys.argv[1]
gs={'a':['banking','markets-and-investment'],'b':['operations','accounting-and-audit','insurance-and-valuation']}
for g in gs[part[0]]:
  for s in re.findall(r'^\\input\{.*/(.*?)\}',open(f'parts/book9/groups/{g}.tex').read(),re.M):
    print('#',s)
    R=list(csv.DictReader(open(f'data/pay/{s}.csv')))
    for cc in 'fr nl es pt br in id sa us uk'.split():
        r=[x for x in R if x['cc']==cc]; k=''.join(x['kind'] for x in r)
        if k=='EEEE': continue
        am='; '.join(x['low']+('-'+x['high'] if x['high']!=x['low'] else '') for x in r)
        nt=' / '.join(dict.fromkeys(x['note'] for x in r if x['note']))[:210]
        print(cc,k,r[0]['period'][0]+(r[0]['per_year']),am,'|',nt)
