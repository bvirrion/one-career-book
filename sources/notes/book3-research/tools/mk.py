"""mk.py slug < spec : spec lines  cc|per|py|year|note  then 4 lines  point value[,high] kind ledger-ids | method ; or  cc none ledger"""
import sys,csv
slug=sys.argv[1]; out=open(f'/home/bvirrion/repositories/one-course/one-career-book/data/pay/{slug}.csv','w',newline='')
w=csv.writer(out,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip(): continue
    if l[0]=='@':
        p=l[1:].split('|'); 
        if p[1]=='none': w.writerow([p[0],'none']+['']*7+[p[2],'','']); continue
        cc,per,py,yr,note=p; first=True; continue
    a,_,m=l.partition('|'); f=a.split(); lo,_,hi=f[1].partition(','); 
    w.writerow([cc,f[0],lo,hi or lo,per,py,yr,f[2],'base',' '.join(f[3:]),note if first else '',m.strip()]); first=False
