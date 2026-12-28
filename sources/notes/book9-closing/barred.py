"""Rows of Book 9 that rest on a given host and where they are used. usage: barred.py host-regex"""
import re,glob,os,sys
H=sys.argv[1];car=sorted(os.path.basename(p)[:-4] for p in glob.glob('parts/book9/careers/*.tex'))
tex={s:open(f'parts/book9/careers/{s}.tex',encoding='utf8').read() for s in car};csv={s:open(f'data/pay/{s}.csv',encoding='utf8').read() for s in car if os.path.exists(f'data/pay/{s}.csv')}
F=['sources/ledger/%s.md'%s for s in car]+glob.glob('sources/ledger/study-9[ab]-*.md')
src={}
rows={}
for f in F:
    for l in open(f,encoding='utf8'):
        if not l.startswith('|'): continue
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>=3 and re.search(H,l) and re.match(r'[A-Z0-9][A-Z0-9-]+$',c[0]): src.setdefault(f,set()).add(c[0])
    for l in open(f,encoding='utf8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if re.match(r'[a-z0-9]+:',c[0]) and set(re.findall(r'[A-Z0-9][A-Z0-9-]+',c[-2] if len(c)>2 else ''))&src.get(f,set()): rows[c[0]]=(f,c[1],c[-2])
nt=nc=0
for k,(f,d,s) in rows.items():
    r=re.escape(k)+r'(?![\w-])'
    T=[(x,len(re.findall(r,t))) for x,t in tex.items() if re.search(r,t)];C=[(x,len(re.findall(r,t))) for x,t in csv.items() if re.search(r,t)]
    nt+=sum(n for _,n in T);nc+=sum(n for _,n in C)
    print(k,'|',s,'| tex',T,'| csv',C,'|',d[:int(sys.argv[2]) if len(sys.argv)>2 else 90])
print(len(rows),'rows',nt,'tex',nc,'csv')
