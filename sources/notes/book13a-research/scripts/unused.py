# unused.py slug... : ledger rows of a career that its text does not cite (estimates left out)
import re,sys
R='/home/bvirrion/repositories/one-course/one-career-book/'
for s in sys.argv[1:]:
    t=open(R+'parts/book13/careers/%s.tex'%s).read(); print('==',s)
    for l in open(R+'sources/ledger/%s.md'%s):
        m=re.match(r'\| ([a-z0-9]+:[\w-]+) \| (.*)',l)
        if m and '-est-' not in m[1] and not re.search(re.escape(m[1])+r'(?![\w-])',t): print(m[1],'|',m[2].rsplit(' | ',2)[0][:520])
