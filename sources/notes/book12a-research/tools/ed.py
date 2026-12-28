# ed.py file: replacements read from stdin, blocks "<<<old===new>>>"
import sys,re
p=sys.argv[1]; t=open(p).read()
for a,b in re.findall(r'<<<(.*?)===(.*?)>>>',sys.stdin.read(),flags=re.S):
    if t.count(a)!=1: print('COUNT',t.count(a),a[:70]); continue
    t=t.replace(a,b)
open(p,'w').write(t)
