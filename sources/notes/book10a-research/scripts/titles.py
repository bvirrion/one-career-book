import re,glob,os
S='/tmp/claude-1000/s/970553487341/scratchpad/book10a/src/'
pr=open('sources/BOOK10A_PROGRESS.md').read()
def sc(t):
    w=t.split(' '); return ' '.join(x if (x.isupper() and len(x)>1) or i==0 else x[0].lower()+x[1:] for i,x in enumerate(w))
for slug in re.findall(r'^\| \d+ \| [^|]+\| ([a-z-]+) \| [a-z]+ \| done',pr,re.M):
    p=f'parts/book10/careers/{slug}.tex'; s=open(p).read()
    t=re.search(r'\\chapter\{(.*?)\}',s)[1]; n=sc(t); s=s.replace('\\chapter{'+t+'}','\\chapter{'+n+'}'); s=s.replace('% Profile: '+t,'% Profile: '+n); open(p,'w').write(s)
    q=f'parts/book10/people/{slug}.tex'; s=open(q).read()
    def f(m): return m[1]+(m[2] if re.match(r'[A-Z]{2}',m[2]) else m[2][0].lower()+m[2][1:])+'}'
    s2=re.sub(r'(\\omBigFiveChart\{)([^}]*)\}',f,s); s2=re.sub(r'(\\omReasoningChart\{)([^}]*)\}',f,s2); s2=re.sub(r'(\\omReasoningChart\{[^}]*\}\{)([^}]*)\}',f,s2); open(q,'w').write(s2)
    if os.path.exists(S+slug+'.txt'):
        s=open(S+slug+'.txt').read(); s=re.sub(r'(?m)^title=(.*)$',lambda m:'title='+sc(m[1]),s); s=re.sub(r'(?m)^(plural=)(.*)$',lambda m:f((m[0]+'}',m[1],m[2]))[:-1] if 0 else m[1]+(m[2] if re.match(r'[A-Z]{2}',m[2]) else m[2][0].lower()+m[2][1:]),s); open(S+slug+'.txt','w').write(s)
    print(n,'|',re.findall(r'Chart\{([^}]*)\}',s2))
