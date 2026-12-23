"""subs.py slug file : whitespace-tolerant replacements in a chapter; blocks 'old\n=>\nnew' separated by a line '---'."""
import sys,re
R='/home/bvirrion/repositories/one-course/one-career-book/parts/book8/careers/'
f=R+sys.argv[1]+'.tex'; t=open(f).read()
for b in open(sys.argv[2]).read().strip().split('\n---\n'):
    o,n=b.split('\n=>\n') if '\n=>\n' in b else (b.replace('\n=>',''),'')
    pat=r'\s+'.join(re.escape(w) for w in o.split()); m=re.findall(pat,t)
    if len(m)!=1: print('NOT ONCE',len(m),o[:70]); continue
    t=re.sub(pat,lambda _:n.strip(),t)
open(f,'w').write(t)
