import re,sys
R='/home/bvirrion/repositories/one-course/one-career-book/'
for s in sys.argv[1:]:
    led=open(R+f'sources/ledger/{s}.md').read()
    ids=[l.split('|')[1].strip() for l in led.split('\n') if 'FR-ONISEP' in l and re.match(r'\| [a-z]+:',l)]
    t=open(R+f'parts/book2/careers/{s}.tex').read().split('\n')
    print('#####',s,len(ids),ids)
    for i,l in enumerate(t):
        hit=[x for x in ids if re.search(re.escape(x)+r'(?![\w-])',l)]
        if hit:
            j=i
            while j>0 and t[j-1].strip() and not t[j-1].startswith(('\\item','%','\\paragraph')) and '% ledger' not in t[j-1] and not t[j].startswith(('\\item','\\paragraph')): j-=1
            print(f'[{i+1}]','\n'.join(t[j:i+1])[:1500])
