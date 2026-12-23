import re,sys
# usage: ctx.py <name>  -> compact work context, tasks, education, employers from dl/<name>.txt
L=[l.strip() for l in open(f'dl/{sys.argv[1]}.txt') if l.strip()]
out={};q=None;p=None
for i,l in enumerate(L):
    m=re.match(r'^(.{5,90}?) — ',l)
    if m: q=m[1]; out.setdefault(q,[]); p=None; continue
    if re.fullmatch(r'\d+%',l): p=l; continue
    if l=='responded:' : continue
    if q and p and L[i-1]=='responded:': out[q].append(p+' '+l); p=None
for k,v in out.items():
    if v: print(k,':',' / '.join(v)[:230])
