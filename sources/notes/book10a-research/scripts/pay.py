# spec lines: cc ; period ; per_year ; year ; basis ; kinds(4,) ; v0|v1|v2|v3 (lo-hi ok) ; ledger ids ; note ; method0|m1|m2|m3
import sys,csv,io
slug=sys.argv[1]; out=[]
P=['0','2-3','5','10']
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    f=[x.strip() for x in l.split(';;')]
    cc,per,py,yr,ba,k,v,ids,note,me=f+['']*(10-len(f))
    ks=k.split(','); ks=ks*4 if len(ks)==1 else ks
    vs=v.split('|'); ms=me.split('|') if me else ['']*4
    if len(ms)==1: ms=ms*4
    for i in range(4):
        lo,hi=(vs[i].split('-')+[vs[i]])[:2]
        out.append([cc,P[i],lo,hi,per,py,yr,ks[i],ba,ids,note if i==0 else '',ms[i] if ks[i]=='E' else ''])
w=csv.writer(open(f'/home/bvirrion/repositories/one-course/one-career-book/data/pay/{slug}.csv','w'),lineterminator='\n')
w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')); w.writerows(out)
