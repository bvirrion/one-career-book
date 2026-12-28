# addrow.py ledger-name : stdin lines "S key|title|url" and "R id|quantity|value|unit|source"; appends to a shared ledger of this half
# ids are given WITH their prefix (artapay: or artasch:)
import sys,re
p='/home/bvirrion/repositories/one-course/one-career-book/sources/ledger/%s.md'%sys.argv[1]
assert '/study-13a-' in p
t=open(p).read(); a,b=t.split('\n## Rows',1)
for l in sys.stdin.read().splitlines():
    if not l.strip(): continue
    k,r=l[0],[x.strip() for x in l[2:].split('|')]
    if k=='S':
        assert len(r)==3,l
        if '| %s |'%r[0] not in a: a=a.rstrip('\n')+'\n| %s | %s | %s |\n'%tuple(r)
    else:
        assert len(r)==5,l; assert '| %s |'%r[0] not in b,r[0]; assert '| %s |'%r[4] in a or '| %s |'%r[4] in open(p.rsplit('/ledger',1)[0]+'/data_ledger.md').read() or '| %s |'%r[4] in b,r[4]
        b=b.rstrip('\n')+'\n| %s | %s | %s | %s | %s | 2026-12-23 |\n'%tuple(r)
open(p,'w').write(a+'\n## Rows'+b); print('ok')
