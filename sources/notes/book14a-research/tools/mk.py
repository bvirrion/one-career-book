"""mk.py <spec.py>: writes ledger, pay CSV, people file, prompt of one career from a compact spec.
spec: slug,pfx,no,codes,shared,refused,sources[(key,text,url)],rows[(id,qty,val,unit,key)],
pay{cc:(note,[4 cells])}; cell=(low,high,period,per_year,year,kind,basis,ledgers) or with ,method,esttext,estkey added
people(name,why,big5,rm,rsd,rv,vsd), prompt(stem,text)"""
import sys,csv,io
R='/home/bvirrion/repositories/one-course/one-career-book/'
s={};exec(open(sys.argv[1]).read(),s)
N=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom');N['in']='India'
C=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP');C['in']='INR'
P=['0','2-3','5','10'];import datetime;D=datetime.date.today().isoformat()
slug,pfx=s['slug'],s['pfx']
out=io.StringIO();w=csv.writer(out,lineterminator='\n')
w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
est=[]
for cc in 'fr nl es pt br in id sa us uk'.split():
    v=s['pay'][cc]
    if v[0]=='none': w.writerow([cc,'none','','','','','','','',v[1],'','']);continue
    note,cells=v
    for i,(p,c) in enumerate(zip(P,cells)):
        c=list(c)+['']*(11-len(c)); led=c[7]
        if c[5]=='E':
            eid=f'{pfx}:{cc}-est-{p}'; led=(eid+' '+led).strip()
            val=str(c[0]) if c[0]==c[1] else f'{c[0]}; {c[1]}'
            est.append((eid,f'Estimate, {N[cc]}, {p.replace("-","--")} years: {c[9] or c[8]}'+(f' ({c[7]})' if c[7] else ''),val,f'{C[cc]} a {c[2]}',c[10]))
        w.writerow([cc,p,c[0],c[1],c[2],c[3],c[4],c[5],c[6],led,note if i==0 else '',c[8]])
open(R+f'data/pay/{slug}.csv','w').write(out.getvalue())
L=[f"# Ledger --- {slug} (prefix `{pfx}`), Book 14, half A, no. {s['no']}, written {D}",'',s['shared'],f"Codes (not printed): {s['codes']}.",'Not read or not used: '+s['refused'],'','## Sources','','| key | source | URL |','|---|---|---|']
import glob
def shared(k):
    for f in sorted(glob.glob(R+'sources/ledger/study-14a*.md'))+sorted(glob.glob(R+'sources/ledger/study-*.md')):
        for l in open(f):
            if l.startswith(f'| {k} |'): return l.rstrip()
    raise SystemExit('no shared source '+k)
L+=[shared(x) if isinstance(x,str) else '| %s | %s | %s |'%x for x in s['sources']]
L+=['','## Rows','','| id | quantity | value | unit | source | accessed |','|---|---|---|---|---|---|']
L+=[f'| {pfx}:{a} | {b} | {c} | {d} | {e} | {D} |' for a,b,c,d,e in s['rows']]
L+=[f'| {a} | {b} | {c} | {d} | {e} | {D} |' for a,b,c,d,e in est]
open(R+f'sources/ledger/{slug}.md','w').write('\n'.join(L)+'\n')
if s.get('people'):
    n,why,b5,a,b,c,d=s['people']
    open(R+f'parts/book14/people/{slug}.tex','w').write(f"""% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {why}
\\section{{Who does this job}}

\\omBigFiveChart{{{n}}}{{{b5}}}

\\omReasoningChart{{{n}}}{{{n}}}{{{a}}}{{{b}}}{{{c}}}{{{d}}}
""")
if s.get('prompt'):
    st,t=s['prompt']
    open(R+f'images/book14/ai/batch_{slug}.txt','w').write(f"{st} | 3:2\n{t} Landscape format, realistic photograph style, ordinary natural faces, not any real person.\nNo readable text, no numbers on displays, no logo or brand, no real insignia or flag.\n")
print(slug,'cells',sum(1 for l in out.getvalue().splitlines()[1:]),'E',len(est),'rows',len(s['rows']))
