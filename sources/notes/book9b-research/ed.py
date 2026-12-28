"""ed.py <slug>: applies replacements read on stdin to chap/<slug>.txt; blocks 'old => new', one per line."""
import sys
p=f'/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book9b-research/chap/{sys.argv[1]}.txt'; t=open(p).read()
for l in sys.stdin.read().split('\n'):
    if ' => ' not in l: continue
    a,b=l.split(' => ',1)
    if t.count(a)!=1: print('NOT ONCE',t.count(a),a); continue
    t=t.replace(a,b)
open(p,'w').write(t)
