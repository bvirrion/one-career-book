"""Ledger + pay CSV writer for one career (called by sh/c_<slug>.py)."""
import csv
ROOT='/home/bvirrion/repositories/one-course/one-career-book/'
class C:
    def __init__(s,slug,prefix,name,no,date='2026-12-22',intro=''):
        s.slug,s.p,s.name,s.no,s.d,s.intro=slug,prefix,name,no,date,intro; s.S=[];s.R=[];s.P=[]
    def src(s,k,t,u): s.S.append((k,t,u))
    def row(s,i,q,v,u,src): s.R.append((i,q,v,u,src))
    def est(s,i,q,v,u,src): s.R.append((i,'Estimate, '+q,v,u,src))
    def pay(s,cc,pt,low,high,period,per,year,kind,led,note='',method='',basis='base'):
        assert kind!='E' or method,(cc,pt); s.P.append([cc,pt,low,high,period,per,year,kind,basis,led,note,method])
    def write(s):
        import re,glob
        have={k for k,_,_ in s.S}; shared=open(ROOT+'sources/data_ledger.md').read() if __import__('os').path.exists(ROOT+'sources/data_ledger.md') else ''
        for *_,ks in s.R:
            for k in [x.strip() for x in ks.split(';')]:
                if k in have or f'| {k} |' in shared: continue
                for f in ['study-sciences-pay','study-sciences-schools','study-minimum-wage']+[g.split('/')[-1][:-3] for g in sorted(glob.glob(ROOT+'sources/ledger/*.md'))]:
                    m=re.search(r'^\| '+re.escape(k)+r' \| (.*?) \| (http\S*) *\|',open(ROOT+f'sources/ledger/{f}.md').read(),re.M)
                    if m: s.S.append((k,m[1],m[2])); have.add(k); break
        t=f"# Ledger --- {s.name} (prefix `{s.p}`), Book 8, no. {s.no}, written {s.d}\n\n{s.intro}\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n"
        t+=''.join(f'| {k} | {a} | {u} |\n' for k,a,u in s.S)
        t+="\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n"
        t+=''.join(f'| {s.p}:{i} | {q} | {v} | {u} | {k} | {s.d} |\n' for i,q,v,u,k in s.R)
        open(ROOT+f'sources/ledger/{s.slug}.md','w').write(t)
        assert len({(a[0],a[1]) for a in s.P})+3*sum(a[1]=="none" for a in s.P)==40,len(s.P)
        with open(ROOT+f'data/pay/{s.slug}.csv','w',newline='') as f:
            w=csv.writer(f,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
            for r in s.P: w.writerow(r)
        from collections import Counter
        print(s.slug,len(s.R),'rows',Counter(r[7] for r in s.P),'E by country',dict(Counter(r[0] for r in s.P if r[7]=='E')))
