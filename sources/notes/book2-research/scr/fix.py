"""fix.py <slug> <file>: blocks 'old\n=>\nnew' separated by ====; whitespace-insensitive match, must be unique."""
import sys,re
f='/home/bvirrion/repositories/one-course/one-career-book/parts/book2/careers/%s.tex'%sys.argv[1]; s=open(f).read()
for blk in open(sys.argv[2]).read().split('\n====\n'):
    if not blk.strip(): continue
    a,b=(blk+'\n').split('\n=>\n'); a=a.strip(); b=b.strip()
    pat=r'\s+'.join(re.escape(w) for w in a.split())
    m=list(re.finditer(pat,s))
    if len(m)!=1: print('COUNT',len(m),a[:80]); continue
    e=m[0].end()
    # a % comment ends its line: if the new text ends in a comment, what followed goes on a line of its own
    if '%' in re.sub(r'\\%','',b.split('\n')[-1]) and e<len(s) and s[e]!='\n': s=s[:e]+'\n'+s[e:].lstrip(' ')
    s=s[:m[0].start()]+b+s[e:]
open(f,'w').write(s)
for n,l in enumerate(s.split('\n'),1):
    i=l.find('% ledger:')
    if i>=0:
        for x in re.split(r'[,;]\s*',l[i+9:].strip()):
            if x and not re.fullmatch(r'[a-z0-9]+:[a-z0-9-]+',x): print('TEXT INSIDE A COMMENT, line',n,x[:80])
