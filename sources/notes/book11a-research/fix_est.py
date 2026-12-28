"""Estimate rows of half 11A: name the input rows and cite their sources (convention of the closed books).
usage: python3 fix_est.py <slug>...   (run from the repo root). Rows written with source `estimate` or `computed` get the keys of
the rows they are computed from (from data/pay/<slug>.csv and from ids named in the quantity); missing Sources rows are copied."""
import csv,glob,re,sys
sys.path.insert(0,'tools')
import check_ledger as c
src={};row={}
for f in c.ledger_files():
    sec=None
    for l in open(f,encoding='utf8'):
        if l.startswith('## '): sec=l[3:].strip().lower()
        if not l.startswith('|'): continue
        cells=[x.strip() for x in l.strip().strip('|').split('|')]
        if sec=='sources': src.setdefault(cells[0],l)
        elif sec=='rows' and ':' in cells[0] and len(cells)>4: row[cells[0]]=cells
shared,_=c.read_ledger(c.SHARED)
EXTRA={'parale:us-diff':['lawapay:us-232011','lawapay:us-436012'],'courcle:br-calc':['courcle:br-gaj']}
IDR=re.compile(r'\b[a-z][A-Za-z0-9]*:[A-Za-z0-9][A-Za-z0-9_.+\-]*')
def leaf(i,d=0):
    s=[k.strip() for k in re.split('[;,]',row[i][4]) if k.strip()]
    if s and s[0] in('estimate','computed'): return []
    return s
for slug in sys.argv[1:]:
    p='sources/ledger/%s.md'%slug
    L=open(p,encoding='utf8').read().split('\n')
    inp={}
    for r in csv.DictReader(open('data/pay/%s.csv'%slug,encoding='utf8')):
        ids=(r['ledger'] or '').split()
        for e in ids:
            if re.search('-est|-calc',e): 
                for x in ids:
                    if x!=e and not re.search('-est',x): inp.setdefault(e,[]); (x in inp[e]) or inp[e].append(x)
    keys,_=c.read_ledger(p); add=[]
    for n,l in enumerate(L):
        cells=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(cells)<6: continue
        if cells[4] in('estimate','computed'):
            i=cells[0]; ids=list(dict.fromkeys(inp.get(i,[])+EXTRA.get(i,[])+[x for x in IDR.findall(cells[1]) if x in row]))
            if not ids: print('NO INPUT',i); continue
            miss=[x for x in ids if x not in cells[1]]
            if miss: cells[1]+=' (from '+', '.join(miss)+')'
            ks=list(dict.fromkeys(k for x in ids for k in leaf(x)))
            if not ks: print('NO KEY',i,ids); continue
            cells[4]='; '.join(ks)
            L[n]='| '+' | '.join(cells)+' |'
        for k in re.split('[;,]',cells[4]):
            k=k.strip()
            if ROWOK(cells[0]) if False else (c.ROW.match(L[n]) and k and k not in keys and k not in shared and k in src):
                keys.add(k); add.append(src[k].rstrip('\n'))
    if add:
        s=next(n for n,l in enumerate(L) if l.startswith('## Sources')); e=s+1
        while not L[e].startswith('|'): e+=1
        while L[e].startswith('|'): e+=1
        L[e:e]=add
    open(p,'w',encoding='utf8').write('\n'.join(L)); print(slug,len(add),'sources added')
