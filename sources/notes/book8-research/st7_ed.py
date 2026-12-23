import sys
def ed(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
