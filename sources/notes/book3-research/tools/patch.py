"""patch.py slug patchfile : replaces whole sections (@@name), appends to a section (@@+name), or replaces single paragraphs/lines (@@~name: line 'OLDSTART => NEW')"""
import re,sys,subprocess
p=f'spec/{sys.argv[1]}.txt'; t=open(p).read()
def split(s): return [(m[1],m[2]) for m in re.finditer(r'(?ms)^@@([+~]?\w+)(.*?)(?=^@@|\Z)',s)]
S=split(t); d=dict(S); order=[k for k,_ in S]
for k,b in split(open(sys.argv[2]).read()):
    if k[0]=='+': d[k[1:]]=d[k[1:]].rstrip('\n')+'\n'+b.strip('\n')+'\n'
    elif k[0]=='~':
        L=d[k[1:]].split('\n')
        for l in b.strip('\n').split('\n'):
            if ' => ' not in l: continue
            a,n=l.split(' => ',1); h=[i for i,x in enumerate(L) if x.startswith(a)]
            if len(h)!=1: print('NO/AMBIG',k,a,len(h)); continue
            L[h[0]]=n
        d[k[1:]]='\n'.join(x for x in L)
    else: d[k]=b if b.endswith('\n') else b+'\n'
open(p,'w').write(''.join('@@'+k+d[k] for k in order))
r=subprocess.run([sys.executable,'scripts8/mkch.py',p],text=True,capture_output=True); print(r.stdout[-1500:],r.stderr[-800:])
