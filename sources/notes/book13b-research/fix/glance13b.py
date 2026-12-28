"""Pay line of the glance box, half 13B, one form with the names of single employers. glance13b.py [slug...]"""
import csv,re,sys
src=open('sources/notes/run-9-14-tools/glance13.py').read().split('for f in sorted(')[0]; exec(src)
import re
S=[s for g in('image-and-screen','stage-and-music') for s in re.findall(r'careers/([a-z0-9-]+)',open(f'parts/book13/groups/{g}.tex').read())]
NM={('photographer','nl'):'the Netherlands, all artistic specialists',('drone-camera-operator','nl'):'the Netherlands, all artistic specialists',('music-producer','nl'):'the Netherlands, all artistic specialists',('composer','nl'):'the Netherlands, all authors and artists',
 ('film-and-video-editor','in'):'India, an assistant',('sound-designer','in'):'India, an assistant',('sound-engineer','in'):'India, an assistant',('live-sound-engineer','in'):'India, an assistant',('lighting-technician','in'):'India, an assistant',('stage-manager','in'):'India, an assistant',('music-producer','in'):'India, an assistant',('makeup-artist','in'):'India, 84 assignments',('radio-and-tv-presenter','in'):'India, 84 assignments',('dj','in'):'India, a compere',
 ('singer','us'):'the US, an army band',('musician','us'):'the US, an army band',('opera-singer','us'):'the US, an army band',('orchestral-musician','us'):'the US, one orchestra',
 ('conductor','es'):'Spain, a municipal band',('conductor','in'):'India, a band master',('composer','in'):'India, a band master',('photographer','in'):'India, basic pay',
 ('actor','us'):'the US, 52 weeks',('stage-manager','us'):'the US, 52 weeks',('talent-agent','in'):'India, sellers of airtime',('artist-manager','in'):'India, sellers of airtime',('concert-promoter','in'):'India, sellers of airtime'}
NM10={('dj','in'):'India, an anchor'}
EXTRA['stage-manager']=' Many contracts cover one production or season.'
EXTRA['conductor']=' Few conductors have a full-time post.'
for s in (sys.argv[1:] or S):
    f=f'parts/book13/careers/{s}.tex'
    u=[r for r in csv.DictReader(open(f'figdata/out/{s}_usd.csv')) if r['usd_low']]
    led={(r['cc'],r['point']):r['ledger'].split() for r in csv.DictReader(open(f'data/pay/{s}.csv'))}; ids=[]
    def am(r,k):
        v=round(float(r[k]))
        if r['kind']!='E': return '\\usd{%d}'%v
        d=10**max(len(str(v))-3,0); return 'about \\usd{%d}'%(round(v/d)*d)
    def ext(p):
        q=[r for r in u if r['point']==p]; a=min(q,key=lambda r:float(r['usd_low'])); b=max(q,key=lambda r:float(r['usd_high']))
        for r in(a,b):
            for i in led[r['cc'],p][:3]:
                if i not in ids: ids.append(i)
        n=lambda r:(NM10.get((s,r['cc'])) if p=='10' else None) or NM.get((s,r['cc']),N[r['cc']])
        return am(a,'usd_low'),n(a),am(b,'usd_high'),n(b)
    a=ext('0'); b=ext('10'); pre=PRE.get(s,''); w='from' if pre else 'From'
    l=f"\\glance{{Pay}}{{{pre}{w} {a[0]} a year ({a[1]}) to {a[2]} ({a[3]}) {START.get(s,'at the start')}; after ten years from {b[0]} ({b[1]}) to {b[2]} ({b[3]}).{EXTRA.get(s,'')}}}% ledger: {', '.join(ids)}"
    x=open(f).read(); m=re.search(r'^\\glance\{Pay\}.*$',x,re.M); open(f,'w').write(x[:m.start()]+l+x[m.end():])
