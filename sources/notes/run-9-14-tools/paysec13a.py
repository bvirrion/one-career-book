"""Text of the pay section (without box), school table, licence and route glance lines of chapters. paysec13a.py <slug...> [school]"""
import sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from half13a import R
for s in [a for a in sys.argv[1:] if a!='school']:
    t=open(f'{R}/parts/book13/careers/{s}.tex').read(); print('#####',s)
    i=t.index('\\begin{measure}'); a=t.rindex('\\section{',0,i); m=re.search(r'\\section\{',t[i:]); b=i+m.start() if m else len(t)
    x=t[a:b]; x=re.sub(r'\\begin\{measure\}.*?\\end\{measure\}','[BOX]',x,flags=re.S)
    x=re.sub(r'\s*% ledger:.*','',x); x='\n'.join(l for l in x.split('\n') if l.strip() and not re.match(r'\\(begin|end|input|FloatBarrier|label|centering|caption)',l)); print(x)
    if 'school' in sys.argv:
        i=t.index('Country & School'); print('\nSCHOOLS'); print(t[i:t.index('\\bottomrule',i)]); 
