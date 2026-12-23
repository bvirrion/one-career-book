import re,sys
# usage: addpay.py file  (file: lines "S|KEY|name|url" and "R|id|quantity|value|unit|KEY")
P='sources/ledger/study-industrial-pay.md'; pre='indpay'; pk='IP-'
if len(sys.argv)>2: P,pre,pk=sys.argv[2:5]
t=open(P).read().split('\n')
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if not l.strip(): continue
    f=l.split('|')
    if f[0]=='S':
        assert not any(x.startswith(f'| {f[1]} |') for x in t),f[1]
        i=max(k for k,x in enumerate(t) if x.startswith('| '+pk)); t.insert(i+1,f'| {f[1]} | {f[2]} | {f[3]} |')
    else:
        assert len(f)==6,l; assert not any(x.startswith(f'| {pre}:{f[1]} |') for x in t),f[1]
        i=max(k for k,x in enumerate(t) if x.startswith(f'| {pre}:')); t.insert(i+1,f'| {pre}:{f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | 2026-12-22 |')
open(P,'w').write('\n'.join(t))
