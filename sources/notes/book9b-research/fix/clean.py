"""Remove from the 35 own ledgers the estimate rows of ours that no pay file and no chapter cites any more (only <prefix>:<cc>-est* rows)."""
from eng import *
import sys; sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book9fb'); import mat
allt=''.join(open(f,encoding='utf8').read() for f in glob.glob(R+'data/pay/*.csv')+glob.glob(R+'parts/book*/careers/*.tex')+glob.glob(R+'parts/book*/people/*.tex'))
used=set(re.findall(r'[a-z0-9]+:[A-Za-z0-9_.+\-]+',allt)); 
led_all=''.join(open(f,encoding='utf8').read() for f in glob.glob(R+'sources/ledger/*.md'))
n=0
for s in mat.slugs():
    P=pre(s); t=open(lp(s),encoding='utf8').read().split('\n'); out=[]
    for l in t:
        m=re.match(r'\| (%s:[a-z]{2}-est[^ |]*) \|'%P,l)
        if m and m[1] not in used and len(re.findall(re.escape(m[1])+r'(?![\w-])',led_all))==1: n+=1; continue
        out.append(l)
    open(lp(s),'w',encoding='utf8').write('\n'.join(out))
print('removed',n)
