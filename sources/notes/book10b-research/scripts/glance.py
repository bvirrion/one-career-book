import csv,re,sys
N={'fr':'France','nl':'the Netherlands','es':'Spain','pt':'Portugal','br':'Brazil','in':'India','id':'Indonesia','sa':'Saudi Arabia','us':'the US','uk':'the UK'}
SEN='sales-manager warehouse-manager supply-chain-manager operations-manager fleet-manager procurement-manager general-manager programme-manager chief-operating-officer chief-executive-officer nonprofit-manager change-manager'.split()
def line(s):
    U=[r for r in csv.DictReader(open('figdata/out/%s_usd.csv'%s))]
    L={(r['cc'],r['point']):r['ledger'] for r in csv.DictReader(open('data/pay/%s.csv'%s))}
    t=[];ids=[]
    for p in('0','10'):
        a=[r for r in U if r['point']==p]
        lo=min(a,key=lambda r:int(r['usd_low'])); hi=max(a,key=lambda r:int(r['usd_high']))
        ab=lambda r:'about ' if r['kind']=='E' else ''
        t.append((ab(lo),lo['usd_low'],N[lo['cc']],ab(hi),hi['usd_high'],N[hi['cc']]))
        for r in(lo,hi):
            for i in L[(r['cc'],p)].split():
                if i not in ids: ids.append(i)
    st='in the first years in the post' if s in SEN else 'at the start'
    x=r'From %s\usd{%s} a year (%s) to %s\usd{%s} (%s) '%t[0]+st+r'; after ten years from %s\usd{%s} (%s) to %s\usd{%s} (%s).'%t[1]
    return x,', '.join(ids)
if __name__=='__main__':
  for s in (sys.argv[1:] or open('sources/notes/book10b-research/scripts/slugs.txt').read().split()):
    if s in('franchise-owner','entrepreneur'): continue
    p='parts/book10/careers/%s.tex'%s; T=open(p).read(); x,i=line(s)
    T2,n=re.subn(r'\\glance\{Pay\}\{.*?\}% ledger:[^\n]*',lambda m:r'\glance{Pay}{'+x+'}% ledger: '+i,T,flags=re.S); assert n==1,s
    if T2!=T: open(p,'w').write(T2)
    print(s,x)
