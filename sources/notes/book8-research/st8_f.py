#!/usr/bin/env python3
"""f.py name[,name] regex [before] [after] [max]: context windows (characters) round each match"""
import sys,re
D='/tmp/claude-1000/s/466890632937/scratchpad/book8/dl8/'
names,rx=sys.argv[1].split(','),re.compile(sys.argv[2],re.I); b,a,m=[int(x) for x in (sys.argv[3:]+['60','160','12'][len(sys.argv)-3:])[:3]]
for n in names:
    try: t=re.sub(r'\s+',' ',open(D+n+'.txt',errors='replace').read())
    except OSError: print(n,'missing'); continue
    k=0; last=-1; out=set()
    for x in rx.finditer(t):
        if x.start()<last: continue
        s=t[max(0,x.start()-b):x.end()+a]; last=x.end()+a
        if s in out: continue
        out.add(s); print(f'{n}: …{s}'); k+=1
        if k>=m: break
