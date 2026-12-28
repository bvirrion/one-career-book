import re,sys
def show(s,rx,w=110):
    out=[]
    for src,p in (('',f'parts/book9/careers/{s}.tex'),('P:',f'parts/book9/people/{s}.tex')):
        try: t=open(p,encoding='utf8').read()
        except OSError: continue
        t=re.sub(r'(?<!\\)% ledger.*','',t);sec='';t=re.sub(r'\n(?!\s*(\n|\\section|\\begin|\\end))',' ',t)
        for l in t.split('\n'):
            m=re.match(r'\s*\\section\{([^}]*)',l)
            if m: sec=m[1]
            for m in re.finditer(rx,l): out.append(f"  {src}{sec[:12]}| …{re.sub(r' +',' ',l[max(0,m.start()-w):m.end()+w])}…")
    print('##',s,rx);print('\n'.join(out))
for a in sys.argv[1:]:
    s,rx=a.split('=',1);show(s,rx)
