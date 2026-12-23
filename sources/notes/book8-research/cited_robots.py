"""Every ledger row cited by Book 8 (text and pay files), its source URL, checked against robots.txt; prints all but OPEN."""
import re,subprocess,glob,os,collections
rows,src={},{}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)==3 and c[2].startswith('http'): src[(f,c[0])]=c[2]
        elif len(c)>=6 and re.fullmatch(r'[a-z0-9]+:[\w-]+',c[0]): rows[c[0]]=(f,c[4])
use=collections.defaultdict(set)
for f in glob.glob('parts/book8/careers/*.tex'):
    s=os.path.basename(f)[:-4]
    for g in (f,f'data/pay/{s}.csv'):
        for i in re.findall(r'\b[a-z0-9]+:[a-z][\w-]*',open(g).read()):
            if i in rows: use[i].add(s)
hosts={}
for i,ss in sorted(use.items()):
    f,ks=rows[i]
    for k in ks.split(';'):
        u=src.get((f,k.strip()))
        if not u: continue
        if u not in hosts: hosts[u]=subprocess.run(['python3','tools/robots_ok.py',u],capture_output=True,text=True).stdout.strip()
        if not hosts[u].startswith('OPEN'): print(hosts[u].split()[0],i,k.strip(),u[:90],sorted(ss))
print(len(use),'rows',len(hosts),'urls')
