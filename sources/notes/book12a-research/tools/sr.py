"""sr.py slug  < stdin lines  old ==> new  : exact replacements in the .src (one per line)"""
import sys
S='/tmp/claude-1000/s/970553487341/scratchpad/book12a'; f=f'{S}/src/{sys.argv[1]}.src'; t=open(f).read()
for l in sys.stdin.read().split('\n'):
    if '==>' not in l: continue
    a,b=l.split('==>',1); a=a.strip(); b=b.strip(); n=t.count(a)
    if n!=1: print('COUNT',n,a[:70]); continue
    t=t.replace(a,b)
open(f,'w').write(t)
