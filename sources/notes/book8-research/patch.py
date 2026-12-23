"""patch.py slug ops : edits a chapter in place.  Ops, each on its own line, followed by its text:
@@AFTER anchor   insert the text as new block(s) after the blank-line block that contains the anchor (once in the file)
@@REPL anchor    replace that block        @@ROW n   text = table rows; each replaces the row of the same country in table n (1 routes, 2 schools)
@@SUB            text: 'old' line(s), a line '=>', new line(s) ; exact replacement, must occur once"""
import sys,re
slug,ops=sys.argv[1:3]
f=f'/home/bvirrion/repositories/one-course/one-career-book/parts/book8/careers/{slug}.tex'
t=open(f,encoding='utf8').read()
for p in re.split(r'(?m)^@@(?=AFTER|REPL|ROW|SUB)',open(ops,encoding='utf8').read())[1:]:
    h,_,x=p.partition('\n'); x=x.strip('\n'); op,_,a=h.partition(' ')
    if op=='SUB':
        o,n=x.split('\n=>\n'); assert t.count(o)==1,(t.count(o),o[:80]); t=t.replace(o,n); continue
    if op=='ROW':
        T=[m for m in re.finditer(r'\\begin\{tabularx\}.*?\\end\{tabularx\}',t,re.S)]
        m=T[int(a)-1]; b=m[0]
        for r in x.split('\n'):
            c=r.split(' & ')[0]; b,n=re.subn(r'(?m)^'+re.escape(c)+r' & .*$',lambda _:r,b); assert n==1,c
        t=t[:m.start()]+b+t[m.end():]; continue
    B=t.split('\n\n'); k=[i for i,b in enumerate(B) if a in b]; assert len(k)==1,(len(k),a)
    if op=='AFTER': B.insert(k[0]+1,x)
    else: B[k[0]]=x
    t='\n\n'.join(B)
open(f,'w',encoding='utf8').write(t)
