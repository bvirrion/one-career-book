"""Rows of a career's own ledger that its chapter and pay file do not cite: unused12.py <slug...>"""
import re,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')
for s in sys.argv[1:]:
    u=open(f'{R}/parts/book12/careers/{s}.tex').read()+open(f'{R}/data/pay/{s}.csv').read()
    used=set(re.findall(r'\b[a-z]+:[\w-]+(?:\.[\w-]+)*',u))
    print('##',s)
    for l in open(f'{R}/sources/ledger/{s}.md'):
        m=re.match(r'\| ([a-z]+:[\w.-]+) \| (.*?) \| ',l)
        if m and m[1] not in used and '-est-' not in m[1]: print('  ',m[1],'|',m[2][:330])
