import sys
def rp(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print('!!',f,n,a[:70])
        s=s.replace(a,b)
    open(f,'w').write(s)
