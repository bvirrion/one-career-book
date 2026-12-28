import re,glob,os,csv,sys
H={}
for l in open('sources/halves.tsv'):
    h,g,_=l.rstrip('\n').split('\t')
    H.setdefault(h,[]).append(g)
ref=['book3/careers/store-manager','book8/careers/environmental-health-officer','book2/careers/miner']
def stat(f):
    t=re.sub(r'(?<!\\)%.*','',open(f).read())
    b=re.sub(r'\\begin\{(tikzpicture|tabularx|ataglance)\}.*?\\end\{\1\}','',t,flags=re.S)
    p=[len(x.split()) for x in re.split(r'\n\s*\n',b) if len(x.split())>4 and not x.strip().startswith('\\section')]
    q=len(re.findall(r'``',b)); num=len(re.findall(r'\d',b))
    s=[len(x.split()) for x in re.split(r'(?<=[.?!])\s+',re.sub(r'\s+',' ',b)) if x.strip()]
    slug=os.path.basename(f)[:-4]; k=[r['kind'] for r in csv.DictReader(open('data/pay/%s.csv'%slug))] if os.path.exists('data/pay/%s.csv'%slug) else []
    return len(b.split()),sum(p)/max(1,len(p)),sum(s)/max(1,len(s)),q,b.count('?'),k.count('E')
print('%-32s %6s %6s %6s %5s %5s %4s'%('','words','w/para','w/sent','quote','?','E'))
for r in ref: print('%-32s %6d %6.1f %6.1f %5d %5d %4d'%((r.split('/')[-1],)+stat('parts/%s.tex'%r)))
for h,gs in H.items():
    n=re.sub('[ab]','',h); S=[]
    for g in gs: S+=re.findall(r'^\\input\{(parts/book\d+/careers/[^}]+)\}',open('parts/book%s/groups/%s.tex'%(n,g)).read(),re.M)
    if '-v' in sys.argv: 
        for s in S: print('  %-30s %6d %6.1f %6.1f %5d %5d %4d'%((s.split('/')[-1],)+stat(s+'.tex')))
    if S:
        a=[stat(s+'.tex') for s in S]; m=[sum(x)/len(a) for x in zip(*a)]
        print('%-32s %6d %6.1f %6.1f %5.1f %5.1f %4.1f'%(('%s (%d)'%(h,len(S)),)+tuple(m)))
