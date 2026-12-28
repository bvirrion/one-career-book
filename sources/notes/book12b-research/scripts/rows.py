# print a career's own ledger rows (no estimates), short form: rows.py <slug> [prefix-regex-for-others]
import re,sys
s=sys.argv[1]; R='/home/bvirrion/repositories/one-course/one-career-book/'
for l in open(R+f'sources/ledger/{s}.md',encoding='utf8'):
    m=re.match(r'\| ([a-z]+:[^\s|]+) \| (.*)',l)
    if m and '-est-' not in m[1]:
        c=[x.strip() for x in m[2].split('|')]; print(m[1].split(':')[1],'|',c[0],'|',c[1],'|',c[2])
