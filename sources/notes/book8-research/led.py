"""Add sources and rows to a Book 8 ledger, drop rows, and set pay cells. Used by small one-off scripts."""
import re,csv,os,sys,glob
ROOT='/home/bvirrion/repositories/one-course/one-career-book/'
D='2026-12-22'
class L:
    def __init__(s,slug,prefix):
        s.f=ROOT+f'sources/ledger/{slug}.md'; s.p=prefix; s.slug=slug; s.t=open(s.f,encoding='utf8').read()
    def src(s,k,title,url):
        if re.search(r'^\| '+re.escape(k)+r' \|',s.t,re.M): return
        i=s.t.index('\n\n## Rows'); s.t=s.t[:i].rstrip('\n')+f'\n| {k} | {title} | {url} |'+s.t[i:]
    def reuse(s,k):
        if re.search(r'^\| '+re.escape(k)+r' \|',s.t,re.M): return
        for g in sorted(glob.glob(ROOT+'sources/ledger/*.md')):
            m=re.search(r'^\| '+re.escape(k)+r' \| (.*?) \| (http\S*) *\|',open(g,encoding='utf8').read(),re.M)
            if m: s.src(k,m[1],m[2]); return
        raise SystemExit('no source '+k)
    def row(s,i,q,v,u,k):
        for x in k.split(';'): s.reuse(x.strip())
        r=f'| {s.p}:{i} | {q} | {v} | {u} | {k} | {D} |'
        pat=re.compile(r'^\| '+re.escape(f'{s.p}:{i}')+r' \|.*$',re.M)
        if pat.search(s.t): s.t=pat.sub(lambda m:r,s.t)
        else: s.t=s.t.rstrip('\n')+'\n'+r+'\n'
    def drop(s,*ids):
        for i in ids: s.t=re.sub(r'^\| '+re.escape(f'{s.p}:{i}')+r' \|.*\n','',s.t,flags=re.M)
    def save(s):
        # drop sources no row uses
        head,rows=s.t.split('## Rows',1)
        used=set()
        for l in rows.splitlines():
            c=[x.strip() for x in l.split('|')]
            if len(c)>6: used|={x.strip() for x in c[5].split(';')}
        out=[]
        for l in head.splitlines():
            m=re.match(r'\| ([A-Z0-9][A-Z0-9a-z-]+) \| .*http',l)
            if m and m[1] not in used: print('unused source dropped',m[1]); continue
            out.append(l)
        s.t='\n'.join(out)+'\n## Rows'+rows
        open(s.f,'w',encoding='utf8').write(s.t)
        print(s.slug, len(re.findall(r'^\| '+s.p+':',s.t,re.M)),'rows')
def pay(slug,cc,cells):
    """cells: {pt:(low,high,period,per,year,kind,ledger,note,method)}; replaces the country's rows."""
    f=ROOT+f'data/pay/{slug}.csv'; R=list(csv.DictReader(open(f,encoding='utf8'))); H=list(R[0])
    for r in R:
        if r['cc']==cc and r['point'] in cells:
            lo,hi,pe,n,y,k,led,note,me=cells[r['point']]
            assert k!='E' or me
            r.update(low=lo,high=hi,period=pe,per_year=n,year=y,kind=k,basis='base',ledger=led,note=note,method=me)
    with open(f,'w',encoding='utf8',newline='') as g:
        w=csv.DictWriter(g,H,lineterminator='\n'); w.writeheader(); w.writerows(R)
SH={ 'UK-PROSPECTS-RESLS':('Prospects (Jisc), job profile: Research scientist (life sciences)','https://www.prospects.ac.uk/job-profiles/research-scientist-life-sciences'),
'ES-BOE-FSE27':None}
