# prog.py slug pages rows ecells : updates the PROGRESS row and the group file
import sys,re
R='/home/bvirrion/repositories/one-course/one-career-book/'
p=R+'sources/BOOK13A_PROGRESS.md'; s=open(p).read(); sl=sys.argv[1]
s=re.sub(r'(\| \d+ \| [^|]+ \| %s \| \w+ \|)[^\n]*'%re.escape(sl),r'\1 done | %s | %s | %s |'%tuple(sys.argv[2:5]),s)
n=re.search(r'\| (\d+) \| [^|]+ \| %s \|'%re.escape(sl),s).group(1)
open(p,'w').write(s)
import glob
gs=['architecture-and-space']*7+['visual-design']*19+['crafts']*8+['writing-and-art']*8
g=R+'parts/book13/groups/%s.tex'%gs[int(n)-1]; t=open(g).read(); t=re.sub(r'^%(\\part)',r'\1',t,flags=re.M)
l='\\input{parts/book13/careers/%s}\n'%sl
if l not in t: t=t.rstrip('\n')+'\n'+l
open(g,'w').write(t)
