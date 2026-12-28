"""new.py NN slug: n<NN>.txt -> c<NN>.txt ; pulls tables and maps from old/, fills pay figures from the usd table"""
import sys,re,csv
nn,slug=sys.argv[1:3]; R='/home/bvirrion/repositories/one-course/one-career-book/'
old=open('old/c%s.txt'%nn).read().split('\n') if nn!='01' else []
N=dict(fr='France',nl='the Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='the US',uk='the UK'); N['in']='India'
U={(r['cc'],r['point']):r for r in csv.DictReader(open(R+'figdata/out/%s_usd.csv'%slug))}
C={(r['cc'],r['point']):r for r in csv.DictReader(open(R+'data/pay/%s.csv'%slug))}
def v(cc,pt): r=U[cc,pt]; return round((float(r['usd_low'])+float(r['usd_high']))/2) if 0 else round(float(r['usd_low']))
def h(cc,pt): return round(float(U[cc,pt]['usd_high']))
def led(cc,pt): return ', '.join(C[cc,pt]['ledger'].split())
def block(k,n=0):
    i=[j for j,l in enumerate(old) if l.split(' ')[0]==k][0]
    return old[i:i+1+n]
out=[]
for l in open('n%s.txt'%nn).read().split('\n'):
    m=re.match(r'@(\w+) ?(.*)$',l)
    if not m: out.append(l); continue
    k,rest=m.groups()
    if k in('TR','TS'): out+=block(k,10)
    elif k=='ROUTE' or k=='MAP':
        b=block(k)[0]
        if rest: a,d=b.split(' ## '); p=a.split(' :: '); p[-1]=rest; b=' :: '.join(p)+' ## '+d
        out.append(b)
    elif k=='GPAY':
        s=[]; L=[]
        for pt in('0','10'):
            cs=[c for c,p in U if p==pt]; a=min(cs,key=lambda c:v(c,pt)); b=max(cs,key=lambda c:h(c,pt)); s+=[r'\usd{%d}'%v(a,pt),N[a],r'\usd{%d}'%h(b,pt),N[b]]; L+=[led(a,pt),led(b,pt)]
        t='From %s a year (%s) to %s (%s) at the start; after ten years from %s (%s) to %s (%s).'%tuple(s)
        out.append('G '+t+' ## '+', '.join(dict.fromkeys(', '.join(L).split(', '))))
    else: out+=block(k)
open('c%s.txt'%nn,'w').write('\n'.join(out))
