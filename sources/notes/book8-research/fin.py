from mkch import chapter
from h import CN
W=['No','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen','Twenty']
def fin(d,c,u):
    f=lambda a:r"\usd{%d}"%round(float(a))
    g=lambda p,i:sorted(((float(u[a,q][i]),a) for a,q in u if q==p))
    n=sum(r[7]=='E' for r in c.P); k=W[n] if n<21 else str(n)
    d['meas']=d['meas'].replace('NCELLS cells',k+(' cell' if n==1 else ' cells')).replace(' cell (\\textsf{E}) are estimates, the method of each',' cell (\\textsf{E}) is an estimate, its method')
    lo0,hi0=g('0',0)[0],g('0',1)[-1]; lo1,hi1=g('10',0)[0],g('10',1)[-1]
    G=d['glance'][3]; led={}
    for (x,p) in ((lo0,'0'),(hi0,'0'),(lo1,'10'),(hi1,'10')):
        for r in c.P:
            if r[0]==x[1] and r[1]==p:
                for i in r[9].split():
                    if not i.startswith('occth'): led[i]=1
    d['glance'][3]=('Pay',G[1].replace('GLANCE0',f"{f(lo0[0])} a year ({CN[lo0[1]]}) to {f(hi0[0])} ({CN[hi0[1]]}) at the start").replace('GLANCE10',f"{f(lo1[0])} to {f(hi1[0])}"),', '.join(led))
    print(d['glance'][3]); chapter(d)
