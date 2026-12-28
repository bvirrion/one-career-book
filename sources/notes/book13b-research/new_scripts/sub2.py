# blocks: <<<OLD>>>NEW<<<END>>>
import sys,re
p=sys.argv[1]; s=open(p).read()
for a,b in re.findall(r'<<<(.*?)>>>(.*?)<<<END>>>',sys.stdin.read(),re.S):
    n=s.count(a)
    if n!=1: print(n,'x',a[:70])
    s=s.replace(a,b)
open(p,'w').write(s)
