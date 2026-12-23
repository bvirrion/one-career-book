"""sub.py slug <<< pairs 'old => new' one a line: exact, single replacements in src/<slug>.txt; says what was not found"""
import sys
p=f"/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book2-research/{sys.argv[2] if len(sys.argv)>2 else 'src'}/{sys.argv[1]}.{'py' if len(sys.argv)>2 else 'txt'}"
t=open(p).read()
for l in sys.stdin.read().splitlines():
    if not l.strip(): continue
    a,b=l.split(" => ")
    if t.count(a)!=1: print("COUNT",t.count(a),a[:80]); continue
    t=t.replace(a,b)
open(p,"w").write(t)
