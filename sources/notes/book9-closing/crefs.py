"""\\cref at the first mention of another career of the book in the paragraph on the neighbouring jobs. Done once."""
import re,glob,os
T={}
for p in glob.glob('parts/book9/careers/*.tex'):
    m=re.search(r'\\chapter\{(.*?)\}\\label\{ch:(.*?)\}',open(p,encoding='utf8').read());T[m[2]]=m[1].replace('\\&','&')
N=[]
for s,t in T.items():
    n=t if re.match(r'[A-Z]{2}|(FP|IT|ESG)',t) else t[0].lower()+t[1:]
    N.append((n,s))
N.sort(key=lambda x:-len(x[0]))
tot=0
for p in sorted(glob.glob('parts/book9/careers/*.tex')):
    me=os.path.basename(p)[:-4];t=open(p,encoding='utf8').read();a=t.index('\\section{The job}');b=t.index('\\section{Related')
    body=t[a:b]
    def f(m):
        global tot
        par=m[0];used=set()
        for n,s in N:
            if s==me or '{ch:%s}'%s in par: continue
            k=re.search(r'(?<![\w{-])'+re.escape(n[0]).replace(n[0],'[%s%s]'%(n[0],n[0].upper()))+re.escape(n[1:]).replace('\\ ',r'\s+')+r's?(?![\w}-])(?!\s*\()',par)
            if not k: continue
            if any(o in k[0] for o in ()): continue
            # inside a longer title already handled?
            pre=par[max(0,k.start()-20):k.start()]
            par=par[:k.end()]+' (\\cref{ch:%s})'%s+par[k.end():];tot+=1;print(me,'->',s,'|',re.sub(r'\s+',' ',par[max(0,k.start()-40):k.end()+45]))
        return par
    nb=re.sub(r'(?s)\\paragraph\{(?:Difference|What sets|Neighbour|How it differs|Not the same|The difference|Compared|Beside|Between)[^}]*\}.*?(?=\n\s*\n)',f,body)
    if nb!=body: open(p,'w',encoding='utf8').write(t[:a]+nb+t[b:])
print(tot)
for p in sorted(glob.glob('parts/book9/careers/*.tex')):
    t=open(p,encoding='utf8').read();b=t[:t.index('\\section{Related')]
    if b.count('\\cref{ch:')<2: print(os.path.basename(p),b.count('\\cref{ch:')-0,re.findall(r'paragraph\{([^}]*)\}',b)[:9])
