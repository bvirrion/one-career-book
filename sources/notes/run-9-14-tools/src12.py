"""Which source address stands behind each ledger id used in Book 12 (tex + pay csv). src12.py <regex on url> -> id, key, url, users"""
import re,glob,csv,sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat12 import order,R
rows={};src={}
for f in glob.glob(f'{R}/sources/ledger/*.md'):
    t=open(f).read(); b=os.path.basename(f)[:-3]
    for l in t.split('\n'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if not l.startswith('|') or len(c)<2: continue
        if re.match(r'^[a-z0-9]+:\S+$',c[0]) and len(c)>=6: rows[c[0]]=(b,c)
        u=re.search(r'https?://[^\s|>)]+',l)
        if u and not re.match(r'^[a-z0-9]+:\S+$',c[0]): src[(b,c[0].strip('`'))]=l
def url(i):
    b,c=rows[i]; o=[]
    for k in re.split(r'[,;]\s*|\s+\+\s+|\s+and\s+',c[4]):
        k=k.strip().strip('`')
        l=src.get((b,k))
        if l: o+=re.findall(r'https?://[^\s|>)]+',l)
    return o or re.findall(r'https?://[^\s|>)]+',' '.join(c)) or ['?'+c[4]]
use=collections.defaultdict(set)
for s in order:
    t=open(f'{R}/parts/book12/careers/{s}.tex').read()
    for m in re.findall(r'% ledger:(.*)',t):
        for i in re.findall(r'[a-z0-9]+:[A-Za-z0-9_.-]+',m): use[i.rstrip('.')].add(s)
    for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')):
        for i in r['ledger'].split(): use[i].add(s)
if __name__=='__main__':
    rx=sys.argv[1]
    for i in sorted(use):
        if i not in rows: print('?? no row',i,sorted(use[i])); continue
        for u in url(i):
            if re.search(rx,u): print(i,'|',u[:140],'|',' '.join(sorted(use[i])))
