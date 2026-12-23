# ins.py slug: stdin blocks. "@@ <start of a line>" then lines: insert these lines BEFORE that line; "== <start of a line>" then one line: replace it
import sys
p=f"sources/notes/book2-research/src/{sys.argv[1]}.txt"; L=open(p).read().split("\n"); cur=None; B=[]
for l in sys.stdin.read().split("\n"):
    if l.startswith(("@@ ","== ")): cur=[l[:2],l[3:],[]]; B.append(cur)
    elif cur and l.strip(): cur[2].append(l)
for k,a,n in B:
    i=[j for j,x in enumerate(L) if x.startswith(a)]
    if len(i)!=1: print("NOT ONE:",a,len(i)); continue
    L[i[0]:i[0]+(k=="==")]=n
open(p,"w").write("\n".join(L))
