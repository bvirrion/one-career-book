import re,sys
f=sys.argv[1]; b,a=int(sys.argv[2]),int(sys.argv[3]); n=int(sys.argv[4])
t=re.sub(r'\s+',' ',open(f+'/t.txt').read())
for k in sys.argv[5:]:
    last=-9999
    c=0
    for m in re.finditer(k,t,re.I):
        if m.start()-last<a: continue
        last=m.start(); c+=1
        if c>n: break
        print(f'[{k}]',t[max(0,m.start()-b):m.end()+a]); print()
