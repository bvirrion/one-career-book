"""ed.py <spec>: exact single replacements. Blocks:
@slug
<<<
old
===
new
>>>       (old/new may span lines; a line 'DEL prefix' deletes the one line that starts with prefix, with the blank line after it)"""
import re,sys
bad=0
for b in re.split(r'^@(?=[a-z-]+$)',open(sys.argv[1]).read(),flags=re.M)[1:]:
    s,_,x=b.partition('\n'); p='parts/book10/careers/%s.tex'%s; T=open(p).read(); T0=T
    for m in re.finditer(r'^DEL ([^\n]*)$|^<<<\n(.*?)\n===\n(.*?)\n?>>>$',x,re.S|re.M):
        if m[1] is not None and m[2] is None:
            pre=m[1].split('\n')[0]; L=[l for l in T.split('\n') if l.startswith(pre)]
            if len(L)!=1: print('BAD',s,len(L),pre[:70]); bad+=1; continue
            T=T.replace(L[0]+'\n\n','',1) if L[0]+'\n\n' in T else T.replace(L[0]+'\n','',1)
        else:
            if T.count(m[2])!=1: print('BAD',s,T.count(m[2]),m[2][:90]); bad+=1; continue
            T=T.replace(m[2],m[3])
    if T!=T0: open(p,'w').write(T)
    print(s,'done')
