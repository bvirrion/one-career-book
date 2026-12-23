"""ed2.py slug <<< 'old ||| new' lines: exact one-time replacements in src/<slug>.txt"""
import sys
p=f"sources/notes/book2-research/src/{sys.argv[1]}.txt"; s=open(p).read()
for l in sys.stdin.read().split("\n"):
    if "|||" not in l: continue
    a,b=l.split("|||"); a=a.strip(" "); b=b.strip(" ").replace("<NL>","\n")
    if s.count(a)!=1: print("!!",s.count(a),a[:90]); continue
    s=s.replace(a,b)
open(p,"w").write(s)
