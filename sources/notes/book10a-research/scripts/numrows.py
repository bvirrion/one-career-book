import re,glob,sys
rows={}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f):
        m=re.match(r'\|\s*([a-z0-9]+:[A-Za-z0-9-]+)\s*\|(.*)',l)
        if m:
            c=[x.strip() for x in m.group(2).split('|')]; rows[m.group(1)]=(c[0],c[1])
L=open(sys.argv[1]).read().split('\n'); B=[L[i:i+3] for i in range(0,len(L)-2,3)]
sk=[0,0]; out=[]
for i,(h,t,r) in enumerate(B):
    n=h.split()[1:]
    if re.search(r':1[123]$',h.split()[0]) and '\\usd' in t: sk[0]+=1; continue
    left=[x for x in n if not re.search(r'Book~?\s*'+re.escape(x)+r'\b',t)]
    if not left: sk[1]+=1; continue
    out.append((h.split()[0],left,t.strip(),r.strip().strip('[]').split(', ')))
print(len(B),'glance',sk[0],'book',sk[1],'rest',len(out))
a,b=int(sys.argv[2]),int(sys.argv[3])
for j,(h,n,t,r) in list(enumerate(out))[a:b]:
    print(f'#{j} {h} <<{" ".join(n)}>> {t[:520]}')
    for x in r:
        if x in rows: print('   ',x,'|',rows[x][0][:260],'|',rows[x][1][:150])
        else: print('   ',x,'MISSING')
