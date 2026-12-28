#!/usr/bin/env python3
"""prog.py slug [status words]: PROGRESS row, group \\input, Next line."""
import sys,re,csv,os
R='/home/bvirrion/repositories/one-course/one-career-book/'; s=sys.argv[1]
rows=list(csv.DictReader(open(R+f'data/pay/{s}.csv'))); e={}
for r in rows:
    if r['kind']=='E': e[r['cc']]=e.get(r['cc'],0)+1
led=open(R+f'sources/ledger/{s}.md').read(); p=R+'sources/BOOK14B_PROGRESS.md'; t=open(p).read()
m=re.search(r'^\| (\d+) \| ([^|]+) \| '+re.escape(s)+r' \| (\w+) \|.*$',t,re.M)
import subprocess
ST=3 if int(m[1])>=21 else 2
q=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',R+f'build/book14b/ch/one_career_book_14_{s}.pdf'],capture_output=True,text=True).stdout)[1])
pg=q-4
own=len(re.findall(r'^\| '+m[3]+':',led,re.M))
t=t.replace(m[0],f"| {m[1]} | {m[2]} | {s} | {m[3]} | written, built, pages looked at, 2026-12-23 (stint {ST}) | {pg} | {own} | {sum(e.values())} ({' '.join(f'{k} {v}' for k,v in e.items())}) |")
if int(m[1])>=21: nx=re.search(r'^\| '+str(int(m[1])+1)+r' \| ([^|]+) \|',t,re.M)
if int(m[1])>=21: t=re.sub(r'^\*\*Next:\*\*.*$',f"**Next:** career {int(m[1])+1}, {nx[1] if nx else 'none'}. (Careers 11 on are generated: edit `sources/notes/book14b-research/spec_<slug>.py`, then run `tools/mk.py` there; see the notes.)",t,flags=re.M)
open(p,'w').write(t)
g='aviation' if int(m[1])<=18 else 'sea-and-rail'; f=R+f'parts/book14/groups/{g}.tex'; x=open(f).read(); l=f'\\input{{parts/book14/careers/{s}}}'
x=re.sub(r'^%\s*(\\part\{)',r'\1',x,flags=re.M)
if l not in x: x=x.rstrip('\n')+'\n'+l+'\n'
open(f,'w').write(x); print(own,e)
