"""para.py <slug> <file>: replace whole paragraphs of a chapter. '@@~heading start' + text {{ids}}; '@@=old text' + new line of text replaces an exact phrase; empty text drops the paragraph."""
import sys,re
s,pf=sys.argv[1:3]
p=f'/home/bvirrion/repositories/one-course/one-career-book/parts/book3/careers/{s}.tex'
t=open(p).read()
def fmt(x):
    m=re.search(r'\s*\{\{(.*?)\}\}\s*$',x)
    return x if not m else x[:m.start()]+' % ledger: '+m[1]
for b in re.split(r'(?m)^@@',open(pf).read())[1:]:
    h,_,body=b.partition('\n'); body=body.strip(); k,h=h[0],h[1:]
    if k=='~':
        m=re.search(r'\\paragraph\{'+re.escape(h)+r'.*?(?=\n\s*\n|\n\\(?:paragraph|section|begin|Needspace|input|label))',t,re.S)
        assert m,h
        t=t[:m.start()]+(('\\paragraph{'+body.split(' :: ')[0]+'} '+fmt(body.split(' :: ')[1])) if body else '')+t[m.end():]
    elif k=='=':
        assert t.count(h)==1,(t.count(h),h); t=t.replace(h,body)
t=re.sub(r'\n{3,}','\n\n',t)
open(p,'w').write(t)
