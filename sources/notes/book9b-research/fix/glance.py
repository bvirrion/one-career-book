"""Rewrites the pay line of "At a glance" of the careers of half 9B from figdata/out/<slug>_usd.csv and data/pay/<slug>.csv."""
from eng import *
import sys; sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book9fb'); import mat
NM=dict(N); NM.update(nl='the Netherlands',us='the US',uk='the UK')
def write(s):
    p=R+f'parts/book9/careers/{s}.tex'; t=open(p,encoding='utf8').read(); usd=list(csv.DictReader(open(R+f'figdata/out/{s}_usd.csv')))
    rows={(r['cc'],r['point']):r for r in readpay(s)}; note={}
    for r in rows.values(): note[r['cc']]=note.get(r['cc'],'')+r['note']
    def nm(c,pt):
        n=NM[c]
        if c=='uk' and 'London' in note[c] and not (s=='reinsurance-broker' and pt=='10'): n+=', London'
        if c=='fr' and 'Paris' in note[c]: n+=', Paris'
        return n
    ids=[]
    def end(pt,hi):
        c=[r for r in usd if r['point']==pt]; k='usd_high' if hi else 'usd_low'
        r=(max if hi else min)(c,key=lambda r:int(r[k])); 
        for i in rows[(r['cc'],pt)]['ledger'].split():
            if i not in ids: ids.append(i)
        e=r['kind']=='E'
        return ('about ' if e else '')+f"\\usd{{{r[k]}}}", nm(r['cc'],pt)+(', estimate' if e else '')
    a,b,c,d=end('0',0),end('0',1),end('10',0),end('10',1)
    w={'financial-controller':'in the first years in the post','chief-financial-officer':'in the first years in the post','corporate-tax-manager':'in the first years in the post'}.get(s,'at the start')
    l=f"From {a[0]} a year ({a[1]}) to {b[0]} ({b[1]}) {w}; after ten years from {c[0]} ({c[1]}) to {d[0]} ({d[1]})."
    n,k=re.subn(r'\\glance\{Pay\}\{.*?\}[ \t]*% ledger:[^\n]*',lambda m:'\\glance{Pay}{'+l+'}% ledger: '+', '.join(ids),t,count=1,flags=re.S); assert k==1,s
    open(p,'w',encoding='utf8').write(n); return l
if __name__=='__main__':
    for s in sys.argv[1:] or mat.slugs(): print(s,'|',write(s))
