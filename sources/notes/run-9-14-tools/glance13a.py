"""Pay line of the glance box in one form for the whole of a book, from figdata/out/<slug>_usd.csv: true lowest and highest cell. usage: glance14.py [slug...]"""
import csv,re,glob,os,sys
N=dict(fr='France',nl='the Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='the US',uk='the UK');N['in']='India'
Y='For a post held all year, '
FE=' Most are freelance and paid by the job.'
PRE={**{s:Y for s in 'photographer camera-operator cinematographer film-and-video-editor film-director film-and-tv-producer radio-and-tv-presenter documentary-maker production-designer sound-designer drone-camera-operator lighting-technician sound-engineer stage-manager makeup-artist actor dancer choreographer circus-artist singer musician opera-singer theatre-director dj live-sound-engineer comic-artist sculptor painter-and-fine-artist fashion-model poet tattoo-artist art-dealer illustrator ceramicist luthier jeweller animator visual-effects-artist costume-designer writer set-designer lighting-designer piano-tuner'.split()},
 'screenwriter':'For a full year of paid work, ','composer':'In salaried posts nearby, ','playwright':'In salaried writing posts, ','music-producer':'In salaried posts nearby, ','artist-manager':'In salaried posts nearby, ','talent-agent':'For an employee, ','concert-promoter':'For an employee, ','conductor':'For posts, or several groups together, '}
EXTRA={'photographer':' Two thirds of American photographers are self-employed.','cinematographer':' Films are paid by the week.','documentary-maker':' Most makers are paid by the film and earn less.','screenwriter':' Most writers are paid by the script and earn less.','talent-agent':' Commission can be added.','artist-manager':' Most managers live on a share of the income of the artist, usually 10 to 20~\\%.','composer':' Most composers live on fees and royalties and earn less.','music-producer':' Most are paid by the day, the hour or the project.','concert-promoter':' Independent promoters keep the profit or bear the loss.','playwright':' Most earn far less from their plays.',
 'actor':' Few actors work all year.','dancer':' Many dancers have gaps between engagements.','singer':' Most singers are paid by the concert and earn less.','musician':' Most musicians are paid by the concert and earn less.','opera-singer':' These are mainly chorus posts.','dj':' Most DJs work part-time and earn less.','circus-artist':' Many are paid by the show and earn less.','theatre-director':' Most directors are freelance.','choreographer':' Most are paid by the production.','makeup-artist':' Most are paid by the day.','production-designer':' Most are freelance.',
 'comic-artist':' Most comic artists earn much less from their comics.','sculptor':' Most sculptors earn much less from their works.','painter-and-fine-artist':' Most painters earn much less from their pictures.','fashion-model':' Most models are paid by the day and earn less.','poet':' Very few poets have such a post.','writer':' Most authors of books earn far less.','illustrator':' Most illustrators are freelance.','tattoo-artist':' Most are self-employed, and their income is not published.','art-dealer':' Most dealers live on the profit of their sales.'}
START={s:'in the first years in the post' for s in 'film-director film-and-tv-producer cinematographer production-designer'.split()}
BIL='international practices in Riyadh, housing included'
# who stands behind an end of the range, when it is not the country's ordinary pay
WHO={('interior-designer','sa'):BIL,('landscape-architect','sa'):BIL,('architect','sa'):BIL,('urban-designer','sa'):BIL,
 ('jeweller','in'):'India, one post at the government mint',('sculptor','in'):'India, one post at the government mint',('ceramicist','in'):'India, a goldsmith of the government mint',
 ('tattoo-artist','in'):'India, legal minimum of Karnataka'}
import json
if os.path.exists('sources/notes/run-9-14-tools/who13a.json'): WHO.update({tuple(k.split('|')):v for k,v in json.load(open('sources/notes/run-9-14-tools/who13a.json')).items()})
for f in sorted(glob.glob('parts/book13/careers/*.tex')):
    s=os.path.basename(f)[:-4]
    if len(sys.argv)>1 and s not in sys.argv[1:]: continue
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
        nm=lambda r: (lambda w: w if w and w.startswith(N[r['cc']][:5]) else (w or N[r['cc']]))(WHO.get((s,r['cc'])))
        return am(a,'usd_low'),nm(a),am(b,'usd_high'),nm(b)
    a=ext('0'); b=ext('10')
    pre=PRE.get(s,''); w='from' if pre else 'From'
    l=f"\\glance{{Pay}}{{{pre}{w} {a[0]} a year ({a[1]}) to {a[2]} ({a[3]}) {START.get(s,'at the start')}; after ten years from {b[0]} ({b[1]}) to {b[2]} ({b[3]}).{EXTRA.get(s,'')}}}% ledger: {', '.join(ids)}"
    x=open(f).read(); m=re.search(r'^\\glance\{Pay\}.*$',x,re.M)
    o=m[0].split('% ledger')[0]; n=l.split('% ledger')[0]
    if o!=n: print(s,'|',re.sub(r'.*?From','',o)[:170],'|',re.sub(r'.*?From','',n)[:170])
    open(f,'w').write(x[:m.start()]+l+x[m.end():])
