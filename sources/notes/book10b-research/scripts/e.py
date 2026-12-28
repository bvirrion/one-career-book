"""e.py slug  <<< python list of (old,new[,n]) pairs: exact replacements in the spec"""
import sys
p=f'/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book10b-research/specs/{sys.argv[1]}.py'; s=open(p,encoding='utf8').read()
for a,b in eval(sys.stdin.read()):
    if s.count(a)<1: print('MISSING',a[:80]); continue
    s=s.replace(a,b)
open(p,'w',encoding='utf8').write(s)
