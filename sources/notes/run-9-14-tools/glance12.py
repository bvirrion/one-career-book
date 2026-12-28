"""Pay line of the glance box in one form for the whole of a book, from figdata/out/<slug>_usd.csv: true lowest and highest cell. usage: glance12.py [slug...]"""
import csv,re,glob,os,sys
N=dict(fr='France',nl='the Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='the US',uk='the UK');N['in']='India'
EXTRA={'teaching-assistant':' These amounts are for full time; most posts are part-time.','private-tutor':' These amounts suppose full-time work, which few tutors have.'}
FIRST={'school-head':'in the first year as a head','education-inspector':'in the first year as an inspector','social-care-manager':'in the first year as a manager','publisher':'in the first year as a publisher','foreign-correspondent':'in the first year as a correspondent','special-educational-needs-coordinator':'in the first year in the post'}
SKIP=('sports-referee','professional-athlete')
for f in sorted(glob.glob('parts/book12/careers/*.tex')):
    s=os.path.basename(f)[:-4]
    if len(sys.argv)>1 and s not in sys.argv[1:]: continue
    if s in SKIP: continue
    u=[r for r in csv.DictReader(open(f'figdata/out/{s}_usd.csv')) if r['usd_low']]
    led={(r['cc'],r['point']):r['ledger'].split() for r in csv.DictReader(open(f'data/pay/{s}.csv'))}
    ids=[]
    def am(r,k):   # an estimate: "about", three figures (user's fixer brief, ruling m)
        v=round(float(r[k]))
        if r['kind']!='E': return '\\usd{%d}'%v
        d=10**max(len(str(v))-3,0); return 'about \\usd{%d}'%(round(v/d)*d)
    def ext(p):
        q=[r for r in u if r['point']==p]
        a=min(q,key=lambda r:float(r['usd_low'])); b=max(q,key=lambda r:float(r['usd_high']))
        for r in (a,b):
            for i in led[(r['cc'],p)][:3]:
                if i not in ids: ids.append(i)
        return am(a,'usd_low'),N[a['cc']],am(b,'usd_high'),N[b['cc']]
    a=ext('0'); b=ext('10')
    l=f"\\glance{{Pay}}{{From {a[0]} a year ({a[1]}) to {a[2]} ({a[3]}) {FIRST.get(s,'at the start')}; after ten years from {b[0]} ({b[1]}) to {b[2]} ({b[3]}).{EXTRA.get(s,'')}}}% ledger: {', '.join(ids)}"
    x=open(f).read(); m=re.search(r'^\\glance\{Pay\}.*$',x,re.M)
    o=m[0].split('% ledger')[0]; n=l.split('% ledger')[0]
    if o!=n: print(s,'|',re.sub(r'.*?From','',o)[:170],'|',re.sub(r'.*?From','',n)[:170])
    open(f,'w').write(x[:m.start()]+l+x[m.end():])
