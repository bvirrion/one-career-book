# payc.py slug < spec (as pay.py): replaces the countries named, keeps the others
import sys,csv
slug=sys.argv[1]; p=f'/home/bvirrion/repositories/one-course/one-career-book/data/pay/{slug}.csv'
P=['0','2-3','5','10']; rows=list(csv.reader(open(p,encoding='utf8'))); h,rows=rows[0],rows[1:]; new={}
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    f=[x.strip() for x in l.split(';;')]
    cc,per,py,yr,ba,k,v,ids,note,me=f+['']*(10-len(f))
    def four(x,s='|'):
        y=x.split(s); return y*4 if len(y)==1 else y
    ks,vs,ms=four(k,','),v.split('|'),four(me); pr=four(per,'/'); pys=four(py,'/'); ys=four(yr,'/'); bas=four(ba,'/')
    assert len(ks)==len(vs)==len(ms)==4,l
    new[cc]=[]
    for i in range(4):
        lo,hi=(vs[i].split('-')+[vs[i]])[:2]
        if ks[i]=='E': assert ms[i],l
        new[cc].append([cc,P[i],lo,hi,pr[i],pys[i] if pr[i]!='year' else '',ys[i],ks[i],bas[i],ids,note if i==0 else '',ms[i] if ks[i]=='E' else ''])
out=[];done=set()
for r in rows:
    if r[0] in new:
        if r[0] not in done: out+=new[r[0]]; done.add(r[0])
    else: out.append(r)
assert set(new)==done
w=csv.writer(open(p,'w',encoding='utf8'),lineterminator='\n'); w.writerow(h); w.writerows(out)
