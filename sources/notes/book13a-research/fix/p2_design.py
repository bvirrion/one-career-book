"""Pay, visual design, crafts, writing and art (run once, 2026-12-24)."""
import sys; sys.path.insert(0,'sources/notes/run-9-14-tools')
from lib13a import *
P=('0','2-3','5','10')
GD=((5729876,6000000),(6000000,8500000),(8000000,10000000),(10000000,10000000))
r10=lambda v:int(round(v/10000)*10000)
def id_gd(job,why='the American ratio of the two jobs would put it above the art director of the same guide and is left out'):
    for p,(a,b) in zip(P,GD):
        est('id',p,a,b,f'pay guide of graphic designers, first band raised to the legal minimum of Jakarta, taken as it is for {job}: {why}','artapay:id-kk-gd minw:id-ump','graphic designers of the guide',per='month',n=12)
    note('id','Pay guide for graphic designers in Indonesia, taken as it is; never below the legal minimum of Jakarta.')
def pct(cc,ids,vals,who,noteT,per='year',n='',year=2025,words=('lowest tenth','lowest quarter','median','highest quarter')):
    for p,v,w in zip(P,vals,words):
        est(cc,p,v,v,f'{w} of {who}, the percentile placed on the years by this book',ids,f'{w} of {"all ages" if cc!="br" else "wages at hiring"}',per=per,n=n,year=year)
    note(cc,noteT)
JOB={'animator':'an animator','visual-effects-artist':'an effects artist','game-artist':'a game artist','game-designer':'a game designer','concept-artist':'a concept artist','3d-modeller':'a 3D modeller','product-designer':'a product designer','automotive-designer':'a car designer','furniture-designer':'a furniture designer','fashion-designer':'a fashion designer','costume-designer':'a costume designer'}
for s,j in JOB.items(): S(s); id_gd(j)
S('textile-designer')
for p,(a,b) in zip(P,GD):
    lo,hi=max(5729876,r10(a*.8267)),max(5729876,r10(b*.8267))
    est('id',p,lo,hi,'pay guide of graphic designers, as for the fashion designer, times 0.83, the ratio of textile to fashion designers in the British guides; never below the legal minimum of Jakarta','artapay:id-kk-gd minw:id-ump textdes:uk-pay' if False else 'artapay:id-kk-gd minw:id-ump','graphic designers of the guide, times 0.83',per='month',n=12)
note('id','Pay guide for graphic designers in Indonesia, as for the fashion designer, times the British ratio of textile to fashion designers; never below the legal minimum of Jakarta.')
S('web-designer')
UX=((5729876,7500000),(7500000,9000000),(9000000,15000000),(16000000,16000000))
for p,(a,b),(c,d) in zip(P,GD,UX):
    est('id',p,r10((a+c)/2) if p!='0' else 5729876,r10((b+d)/2),'halfway between the graphic designer and the UX and UI designer of the same pay guide, whose range in the last cell counts from its lower end','artapay:id-kk-gd artapay:id-kk-ux minw:id-ump','halfway from the graphic designer to the UX designer of the guide',per='month',n=12)
note('id','Pay guide of an HR software firm: halfway between its graphic designer and its UX and UI designer; never below the legal minimum of Jakarta.')
cells('in',['2-3'],low=50000,high=60000,kind='S',ledger='artapay:in-becil-mm',method='',year=2025)
est('in','5',65000,65000,'halfway between the published posts of a graphic designer (50000) and of a creative designer with eight years of experience (80000)','artapay:in-pb-gd artapay:in-pb-cd','halfway between two published posts',per='month',n=12)
note('in','Public pay table, then the contract post of a multimedia designer with web publishing in a ministry, which asks for three years of experience.')
S('ux-and-ui-designer')
for p,v,w in (('0',27,'lowest quarter'),('2-3',30.95,'halfway from the lowest quarter to the median'),('5',34.9,'median'),('10',43.6,'highest quarter')):
    est('nl',p,v,v,f'hourly pay of all ICT occupations, {w}, 40 hours for 52 weeks','deng:nl-cbs-08 bizbpay:place ststfi:nl-bi-week','ICT, '+w,per='hour',n=2080,year=2025)
est('in','2-3',50000,60000,'post of a multimedia designer with web publishing in a ministry, three years of experience, assumed for a UX designer','artapay:in-becil-mm','multimedia designer with web publishing assumed',per='month',n=12)
est('in','5',65000,65000,'halfway between the published posts of a graphic designer (50000) and of a creative designer with eight years of experience (80000)','artapay:in-pb-gd artapay:in-pb-cd','halfway between two published posts',per='month',n=12)
toE('in',['10'],'post of a creative designer with eight years of experience, interface and experience design among the tasks, assumed for a UX designer','creative designer with eight years of experience assumed')
note('in','Public pay table, then contract posts of public bodies: a multimedia designer with web publishing and a creative designer, interface design included.')
S('illustrator')
toE('fr','*','official pay by age of the group of graphic, fashion and decoration designers, which names the illustrator; employed illustrators earned about half as much on average (illust ledger)','pay band of the whole group')
est('in','5',60250,60250,'halfway between the post of an illustrator with three years (50000) and the last cell (70500)','artapay:in-ciil artapay:in-pb-cd artapay:us-lw-fine artapay:us-lw-graph','halfway from the published post to the last cell',per='month',n=12)
S('visual-effects-artist')
pct('br','artapay:br-cg-avt',(1948,2120,2941,5087),'technologists of audiovisual production at hiring, assumed for an effects artist','Wages at hiring in the official job register, technologists of audiovisual production, as for the animator; effects artists have no line of their own there.',per='month',n=13,year=2026)
for s,j in (('game-designer','game designer'),('3d-modeller','3D modeller')):
    S(s); pct('br','artapay:br-cg-mm minw:br-sm',(1621,1621,2289,4125),f'multimedia developers at hiring, assumed for a {j}; the lowest tenth (737, part-time contracts) is raised to the legal minimum',f'Wages at hiring in the official job register, multimedia developers; the {j} has no line of its own there. The first cell is the legal minimum.',per='month',n=13,year=2026,words=('legal minimum in place of the lowest tenth','lowest quarter','median','highest quarter'))
S('furniture-designer'); pct('br','furndes:br-num',(1773,2058,2255,2867),'furniture project designers at hiring','Wages at hiring in the official job register, furniture project designers of all ages.',per='month',n=13,year=2026)
S('art-director')
for p,v,w in (('0',24.5,'lowest quarter'),('2-3',27.95,'halfway from the lowest quarter to the median'),('5',31.4,'median'),('10',39.3,'highest quarter')):
    est('nl',p,v,v,f'hourly pay of authors and artists of all ages, {w}, 40 hours for 52 weeks, assumed for an art director','artapay:nl-021 bizbpay:place ststfi:nl-bi-week',w+' of authors and artists',per='hour',n=2080,year=2025)
note('nl','Official hourly pay of authors and artists, all ages: lowest quarter, median, highest quarter; 40 hours for 52 weeks.')
cells('fr',['10'],low=55500,high=55500); note('fr','Official pay by age of the group of graphic, fashion and decoration designers, whose list of titles names the art director in publishing, press and graphic design: ages 23 to 26, then 27 to 30; then the medians of art directors in game companies outside Paris, five to eight years and over eight years.')
for p,v,w in (('0',8820,'junior, 0.51'),('2-3',12210,'mid level, 0.71'),('5',16340,'senior, 0.95'),('10',23320,'lead, 1.35')):
    est('sa',p,v,v,f'average pay of art jobs in games in the Middle East and North Africa times the share of the level in the whole survey ({w}), assumed for an art director','artapay:sk-mena artapay:sk-w-art','average of the region, '+w.replace(', ',', times '),per='month',n=12)
note('sa','Average pay of art jobs in games in the Middle East and North Africa, spread over the levels as in the whole survey, from junior to lead.')
S('concept-artist'); copyrow('sa','game-artist')
for p,v,w in (('0',8820,'junior, 0.51'),('2-3',12210,'mid level, 0.71'),('5',14280,'halfway from mid level to senior, 0.83'),('10',16340,'senior, 0.95')):
    est('sa',p,v,v,f'average pay of art jobs in games in the Middle East and North Africa times the share of the level in the whole survey ({w})','artapay:sk-mena artapay:sk-w-art','average of the region, '+', times '.join(w.rsplit(', ',1)),per='month',n=12)
S('costume-designer')
for p,v,w in (('0',2070,'lowest tenth'),('2-3',2400,'lowest quarter'),('5',3200,'median'),('10',5000,'highest quarter')):
    est('br',p,v,v,f'wages at hiring of fashion designers, {w}, assumed for a costume designer','artapay:br-cg-fash',w+' at hiring, fashion designers',per='month',n=13)
note('br','Wages at hiring in the official job register, fashion designers, assumed for a costume designer.')
for cc,why in (('in','public pay table and contract posts of designers'),('sa','wage threshold of graphic designers raised with British percentiles, times 1.29, the American ratio of fashion to graphic designers')):
    for r in rows('fashion-designer'):
        if r['cc']==cc:
            inp=' '.join(i for i in r['ledger'].split() if '-est-' not in i); g=lambda v:int(float(v))
            est(cc,r['point'],g(r['low']),g(r['high']),f'the figure of the fashion designer, assumed for a costume designer ({why})',inp,r['method']+('' if 'assumed' in r['method'] or 'halfway' in r['method'] else ', as for a fashion designer'),per='month',n=12,year=r['year'])
note('in','Public pay table and contract posts of designers in public bodies, the figures of the fashion designer.'); note('sa','The official wage threshold of graphic designers, raised with the spread of British graphic designers, times the ratio of fashion to graphic designers in the US.')
for s,j in (('automotive-designer','car designer'),('furniture-designer','furniture designer')):
    S(s)
    for p,v,w in (('0',37000,'in the first two years'),('2-3',42000,'in the third year')):
        est('in',p,v,v,f'post of a product designer at an institute of technology {w}, housing share of 27 per cent left out, assumed for a {j}','artapay:in-iith-dic',f'post of a product designer {w}, housing left out, assumed',per='month',n=12,year=2025)
    note('in','Public posts without allowances: product designer with a master at an institute of technology, then designers with five and with seven years of experience at a national design institute.')
S('packaging-designer'); toE('uk',['0','10'],'pay of a packaging technologist, a neighbouring job, in the state careers service, assumed for a packaging designer','packaging technologist assumed')
S('graphic-designer'); toE('sa',['0'],'the wage from which a Saudi graphic designer counts in the legal staff quota, a threshold and not a published pay, assumed for a beginner','wage threshold of the staff quota assumed')
# crafts
for s,j in (('ceramicist','ceramicist'),('glassblower','glassblower')):
    S(s)
    for p,a,b,w in (('0',2914,2914,'group D, no years'),('2-3',2973,2996,'group D, two to three years'),('5',3263,3263,'group E, five years'),('10',3411,3411,'group E, last step')):
        est('nl',p,a,b,f'agreement of the gold and silver industry, {w}, another craft of the arts, assumed for a {j}','jewell:nl-pay',f'goldsmith, {w}, assumed',per='month',n=12)
    note('nl',f'Agreement of the gold and silver industry, assumed for a {j}; no agreement or statistic of the craft alone was found; holiday pay left out.')
S('luthier')
for p,a,b,w,i,y in (('0',2358.5,2358.5,'learner','piantun:nl-cao0',2026),('2-3',2358.5,2657.28,'learner to skilled worker','piantun:nl-cao0 piantun:nl-cao',2026),('5',2657.28,2657.28,'skilled worker','piantun:nl-cao',2025),('10',2923.01,2923.01,'skilled worker after ten years','piantun:nl-cao10',2025)):
    est('nl',p,a,b,f'agreement for piano tuners and technicians, {w}, assumed for a luthier','' + i,f'piano technician, {w}, assumed',per='month',n=12,year=y)
note('nl','Agreement for piano tuners and technicians, the nearest trade with an agreement, assumed for a luthier; holiday pay left out.')
S('tattoo-artist')
pct('us','tattart:us-1019',(36580,42010,71240,115150),'artists not listed elsewhere','Official group of artists not listed elsewhere, all ages: lowest tenth, lowest quarter, median, highest quarter; no separate figure exists for tattoo artists.')
est('br','10',5750,5750,'wages at hiring of visual artists, highest quarter','artapay:br-cg-art','highest quarter at hiring',per='month',n=13)
# writing and art
S('poet')
pct('us','artapay:us-lw-wri',(44310,58230,76910,101950),'writers and authors on a payroll','Official survey of writers and authors on a payroll, all ages: lowest tenth, lowest quarter, median, highest quarter.')
est('fr','2-3',24000,25999,'pay band of trainers in adult education aged 23 to 26, for a poet who leads writing workshops','langtea:fr-insee','pay band of trainers of adults aged 23 to 26',year=2023)
est('fr','5',26000,27999,'pay band of trainers in adult education aged 27 to 30, for a poet who leads writing workshops','langtea:fr-insee','pay band of trainers of adults aged 27 to 30',year=2023)
S('fashion-model')
est('us','10',99320,99320,'highest quarter of models on a payroll, all ages, the percentile placed on the years by this book','artapay:us-lw-mod','highest quarter of all ages',year=2025)
note('us','Official survey of models on a payroll, all ages: lowest tenth, lowest quarter, median, highest quarter.')
est('br','0',1621,1621,'legal minimum, above the lowest tenth of visual artists at hiring times 0.87','minw:br-sm artapay:br-cg-art artapay:us-lw-fine artapay:us-lw-mod','legal minimum of 2026',per='month',n=13)
S('gallery-manager')
pct('us','gallman:us-lw',(40470,48870,63420,83080),'employed curators, assumed for a gallery manager','Official survey of curators on a payroll, all ages: lowest tenth, lowest quarter, median, highest quarter.')
S('art-dealer')
est('us','5',67960,67960,'median of employed appraisers of all ages, placed on the years by this book','artdea:us-lw','median of appraisers',year=2025); note('us','Official survey of employed appraisers of art, antiques and other goods, all ages: lowest tenth, lowest quarter, median, highest quarter.')
for p,(a,b) in list(zip(P,GD))[:2]:
    est('id',p,r10(a*1.08),r10(b*1.08),'pay guide of graphic designers, first band raised to the legal minimum of Jakarta, times 1.08, the British ratio of shopkeepers to graphic designers','artapay:id-kk-gd minw:id-ump artapay:uk-2142 artdea:uk-7131','graphic designers of the guide, times 1.08',per='month',n=12)
note('id','Pay guide for graphic designers in Indonesia, times the ratio of shopkeepers to graphic designers in the UK; never below the legal minimum of Jakarta.')
done()
