def load(s):
    global t,p; p=f"parts/book2/careers/{s}.tex"; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def before(a,b): rep(a,b+a)
def line(start,new):
    global t
    L=t.split("\n"); k=[i for i,l in enumerate(L) if l.startswith(start)]
    assert len(k)==1,(start,len(k)); L[k[0]]=new; t="\n".join(L)
def save(): open(p,"w").write(t)
