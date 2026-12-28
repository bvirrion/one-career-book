import re,glob,os
rows={}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f,encoding='utf8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>2 and re.match(r'[a-z0-9]+:',c[0]): rows[c[0]]=c[1]
k=0
for p in sorted(glob.glob('parts/book9/careers/*.tex')):
    s=os.path.basename(p)[:-4];t=open(p,encoding='utf8').read();t=t[t.index('\\section{The job}'):t.index('\\section{Related')]
    for q in re.split(r'\n\s*\n',t):
        q=q.strip()
        if not q.startswith('\\paragraph') or re.match(r'\\paragraph\{\d',q): continue
        ids=re.findall(r'[a-z0-9]+:[\w-]+',' '.join(re.findall(r'% ledger:(.*)',q)))
        b=re.sub(r'\s+',' ',re.sub(r'% ledger:.*','',q));h=re.match(r'\\paragraph\{(.*?)\}(.*)',b);w=h[2].split()
        S=[x for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])',h[2].strip()) if x]
        if len(S)==1 and len(w)<22:
            k+=1;print(f'{s} | {h[1]} |{h[2]}');[print('     ',i,'|',rows.get(i,'?')[:330]) for i in ids]
print(k)
