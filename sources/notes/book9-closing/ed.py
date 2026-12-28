"""Whitespace-tolerant replacements in chapters. sub(slug, old, new): exactly one hit or an error line."""
import re,glob,os,csv
P='parts/book9/careers/%s.tex'
def sub(slug,old,new,count=1):
    p=P%slug;t=open(p,encoding='utf8').read()
    rx=r'\s+'.join(re.escape(w) for w in old.split())
    n=len(re.findall(rx,t))
    if n!=count: print('!!',slug,n,'hits:',old[:70]);return False
    t=re.sub(rx,lambda m:new,t);open(p,'w',encoding='utf8').write(t);return True
def run(E):
    ok=0
    for s,o,n in E: ok+=sub(s,o,n)
    print(ok,'of',len(E),'done')
def boxes():
    """measure boxes: plain title, and the true number of estimated cells at the end."""
    for f in sorted(glob.glob(P%'*')):
        s=os.path.basename(f)[:-4];n=sum(r['kind']=='E' for r in csv.DictReader(open(f'data/pay/{s}.csv',encoding='utf8')))
        t=open(f,encoding='utf8').read();m=re.search(r'\\begin\{measure\}(?:\[what the figures measure\])?(.*?)\\end\{measure\}',t,re.S);b=m[1]
        w=f'{n} cells (\\textsf{{E}}) are estimates.' if n<40 else 'All 40 cells (\\textsf{E}) are estimates.'
        b,k=re.subn(r'(?:All\s+)?\d+\s+cells\s+\(\\textsf\{E\}\)\s+are\s+estimates\.|Figures\s+marked\s+\\textsf\{E\}\s+are\s+estimates\.',lambda _:w,b)
        if k!=1: print('!! box',s,k)
        t2=t[:m.start()]+'\\begin{measure}'+b+'\\end{measure}'+t[m.end():]
        if t2!=t: open(f,'w',encoding='utf8').write(t2)
if __name__=='__main__': boxes()
