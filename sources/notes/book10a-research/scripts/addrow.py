"""addrow.py <ledger> < lines: 'S | key | source | url' or 'R | id | claim | value | unit | source' (full id)."""
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf8').read(); so=[];ro=[]
for l in sys.stdin:
    if not l.strip(): continue
    f=[x.strip() for x in l.rstrip('\n').split('|')]
    if f[0]=='S':
        if f'| {f[1]} |' in s: print('have',f[1]); continue
        so.append(f'| {f[1]} | {f[2]} | {f[3]} |')
    else:
        assert f[0]=='R' and len(f)==6,(len(f),l)
        if f'| {f[1]} |' in s: print('have',f[1]); continue
        ro.append(f'| {f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | 2026-12-23 |')
if so: i=s.index('\n\n## Rows'); s=s[:i]+'\n'+'\n'.join(so)+s[i:]
s=s.rstrip('\n')+'\n'+''.join(x+'\n' for x in ro); open(p,'w',encoding='utf8').write(s); print(len(so),len(ro))
