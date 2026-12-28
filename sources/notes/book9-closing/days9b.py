"""Half B: hours of the day without the topic word ("8.30."). Done once."""
import re,glob
for p in glob.glob('parts/book9/careers/*.tex'):
    t=open(p,encoding='utf8').read();a=t.index('\\section{A working day}');b=t.index('\\section{Routes',a)
    d=re.sub(r'\\paragraph\{(\d\d?\.\d\d):[^}]*\}',r'\\paragraph{\1.}',t[a:b])
    if d!=t[a:b]: open(p,'w',encoding='utf8').write(t[:a]+d+t[b:])
