import sys,re
S='/tmp/claude-1000/s/970553487341/scratchpad/book12a/'; s=sys.argv[1]
old=open(S+'src_old/'+s+'.src').read().split('\n'); out=[]
for l in open(S+'new/'+s+'.txt').read().split('\n'):
    if l.startswith('@'):
        k=l[1]; g=l[3:].strip()
        m=[x for x in old if x.startswith(k+' ') and (not g or x.startswith(k+' '+g))]
        assert m,l; out+=m
    elif l.strip(): out.append(l)
open(S+'src/'+s+'.src','w').write('\n'.join(out)+'\n')
