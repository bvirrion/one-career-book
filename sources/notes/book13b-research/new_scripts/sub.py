"""sub.py texfile : stdin blocks '<<<\nold\n===\nnew\n>>>' ; each old must occur once"""
import sys,re
f=sys.argv[1]; t=open(f).read()
for a,b in re.findall(r'<<<\n(.*?)\n===\n(.*?)\n?>>>',sys.stdin.read(),re.S):
    n=t.count(a); 
    if n!=1: print('NOT APPLIED',n,a[:80]); continue
    t=t.replace(a,b); print('ok',b[:60].replace('\n',' '))
open(f,'w').write(t)
