import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mat13 import order
a,b=int(sys.argv[1]),int(sys.argv[2])
for s in order[a-1:b]:
    t=open(f'parts/book13/careers/{s}.tex').read(); i=t.index('\\end{measure}'); j=t.index('\\section{Working conditions}')
    x=re.sub(r'\s*% ledger:[^\n]*','',t[i+13:j]); x=re.sub(r'\\paychart\{[^}]*\}\{[^}]*\}','',x); x=re.sub(r'\\input\{[^}]*\}','',x); x=re.sub(r'(?<!\n)\n(?!\n)',' ',x)
    print('##',s); print(re.sub(r'\n+','\n',x).strip())
