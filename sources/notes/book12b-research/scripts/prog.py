import sys,re
# prog.py n pages rows "E text" next
P='/home/bvirrion/repositories/one-course/one-career-book/sources/BOOK12B_PROGRESS.md'
n,pg,ro,e,nx=sys.argv[1:6]
t=open(P).read()
t=re.sub(rf'(?m)^(\| {n} \| [^|]+\| [^|]+\| [^|]+\|).*$',lambda m:f'{m[1]} done 2026-12-23 | {pg} | {ro} | {e} |',t)
t=re.sub(r'(?m)^\*\*Next:\*\*.*$',f'**Next:** {nx}',t,1)
open(P,'w').write(t)
