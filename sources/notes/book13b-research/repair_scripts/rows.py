import re,sys
R='/home/bvirrion/repositories/one-course/one-career-book/'
for s in sys.argv[1:]:
    print('=====',s)
    for l in open(R+f'sources/ledger/{s}.md'):
        m=re.match(r'\| ([a-z]+:([\w-]+)) \| (.*?) \| .* \|',l)
        if m and 'est' not in m[2].split('-'): print(m[2],'|',m[3].replace('United Kingdom, same page','UK=')[:900])
    t=open(R+f'parts/book13/careers/{s}.tex').read()
    b=re.search(r'section\{Routes in\}.*?begin\{tabularx\}(.*?)end\{tabularx\}',t,re.S)
    k=re.findall(r'begin\{tabularx\}(.*?)end\{tabularx\}',t,re.S)
    if len(k)>1: print('SEL:',' ## '.join(x.split('\\\\%')[0] for x in k[1].split('\n')[4:-2]))
    print('PAYNOTES:'); 
    for l in open(R+f'data/pay/{s}.csv').read().split('\n')[1:]:
        c=l.split(','); 
        if len(c)>7 and c[1] in('0','10'): print(c[0],c[1],c[2],c[3],c[7],end='; ')
    print()
