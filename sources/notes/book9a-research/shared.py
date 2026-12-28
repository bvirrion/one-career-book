"""python3 shared.py <file.src>: fills '| KEY | ... | SHARED |' source lines from the ledgers."""
import re,glob,sys
src={}
for f in sorted(glob.glob('sources/ledger/*.md')):
    for l in open(f,encoding='utf8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)==3 and re.match(r'^[A-Z0-9]+(-[A-Z0-9]+)+$',c[0]) and (c[0] not in src or 'study-9a' in f): src[c[0]]=c
p=sys.argv[1]; t=open(p,encoding='utf8').read()
def r(m):
    c=src[m[1]]; return f"| {c[0]} | {c[1].replace(' (shared key)','')} (shared key) | {c[2]} |"
t=re.sub(r'^\| (\S+) \|[^|]*\| SHARED \|$',r,t,flags=re.M); open(p,'w',encoding='utf8').write(t)
