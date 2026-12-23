# rr.py: helper; R(path, [(old,new),...]) with uniqueness check
def R(path,pairs):
    s=open(path).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: raise SystemExit(f'{n} x {a!r}')
        s=s.replace(a,b)
    open(path,'w').write(s)
