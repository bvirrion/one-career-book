from ed import *
import sys
def M(f,d):
    p=R+f'sources/notes/book9-step3-findings-{f}.md'; L=open(p,encoding='utf8').read().split('\n')
    for n,(w,why) in d.items():
        l=L[n-1]
        if not l.startswith('OPEN'): print('skip',f,n,l[:50]); continue
        L[n-1]=f'{w} ({why})'+l[4:]
    open(p,'w',encoding='utf8').write('\n'.join(L))
def P(f,d):
    p=R+f'sources/notes/book9-step3-findings-{f}.md'; L=open(p,encoding='utf8').read().split('\n')
    for n,why in d.items():
        if '9B done' in L[n-1]: continue
        L[n-1]+=f' | 9B done: {why}'
    open(p,'w',encoding='utf8').write('\n'.join(L))
