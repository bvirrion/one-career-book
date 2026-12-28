"""add.py slug : stdin blocks '#section' then lines, appended at the end of that section of text/slug.txt"""
import sys,re
f=f'text/{sys.argv[1]}.txt'; t=open(f).read(); t=t if t.endswith('\n') else t+'\n'
for k,b in re.findall(r'^#(\w+)\n(.*?)(?=^#\w+\n|\Z)',sys.stdin.read(),re.M|re.S):
    m=re.search(rf'^#{k}\n.*?(?=^#\w+\n|\Z)',t,re.M|re.S); t=t[:m.end()]+b.rstrip('\n')+'\n'+t[m.end():]
open(f,'w').write(t)
