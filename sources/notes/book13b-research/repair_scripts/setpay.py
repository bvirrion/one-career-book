"""setpay.py slug cc period per_year year kinds note 'v|v|v|v' 'ledger ids[;4 lists]' ['method;..x4']  (v = 1 value or a~b)"""
import sys,csv,re,subprocess
from career import R
s,cc,per,py,yr,kinds,note,vals,led=sys.argv[1:10]; meth=(sys.argv[10].split(';') if len(sys.argv)>10 else [''])
f=R+f'data/pay/{s}.csv'; L=list(csv.reader(open(f))); h,rows=L[0],L[1:]
led=led.split(';'); led=led*4 if len(led)==1 else led; meth=meth*4 if len(meth)==1 else meth; kinds=kinds*4 if len(kinds)==1 else kinds
new=[]
for i,(p,v) in enumerate(zip(('0','2-3','5','10'),vals.split('|'))):
    a,b=(v.split('~')+[v])[:2]; new.append([cc,p,a,b,per,py,yr,kinds[i],'base',led[i],note if i==0 else '',meth[i] if kinds[i]=='E' else ''])
k=[i for i,r in enumerate(rows) if r and r[0]==cc]; old=set(' '.join(rows[i][9] for i in k).split())
rows=[r for i,r in enumerate(rows) if i<k[0]]+new+[r for i,r in enumerate(rows) if i>k[-1]]
with open(f,'w',newline='') as o: w=csv.writer(o,lineterminator='\n'); w.writerow(h); w.writerows(rows)
print('no longer in pay:',sorted(old-set(' '.join(r[9] for r in rows if r).split())))
print(subprocess.run(['python3','tools/pay_table.py',s],cwd=R,capture_output=True,text=True).stdout[-300:])
