"""onet.py <txt> : compact O*NET page: titles, tasks, work context, education, related"""
import sys,re
L=[l.strip() for l in open(sys.argv[1],encoding='utf8')]
i=next(k for k,l in enumerate(L) if l.startswith('Sample of reported')); print('DEF',L[i-1][:500]); print('TITLES',L[i+1][:600])
a=next(k for k,l in enumerate(L) if l.startswith('Tasks Save')); b=next(k for k,l in enumerate(L) if l.startswith('Work Activities Save'))
for l in L[a+3:b]:
    if len(l)>25 and not l.startswith(('Find occ','10 of','Importance')): print('-',l)
try: c=next(k for k,l in enumerate(L) if l.startswith('Work Context Save'))
except StopIteration: sys.exit()
d=next((k for k in range(c,len(L)) if L[k].startswith(('Experience Req','Job Zone','back to top'))),len(L))
cur='';vals=[]
def fl():
    if cur: print('*',cur,'|',' '.join(vals))
p=None
for l in L[c+1:d]:
    if '—' in l: fl(); cur=l.split(' —')[0]; vals=[]; p=None
    elif re.match(r'^\d+%$',l): p=l
    elif l=='responded:': pass
    elif p and len(l)<70 and not l.startswith('Related'): vals.append(p+' '+l+';'); p=None
fl()
e=next((k for k,l in enumerate(L) if l.startswith('Education Save') or l.startswith('How much education')),None)
if e: print('EDU',' '.join(L[e:e+40])[:700])
j=next((k for k in range(d,len(L)) if L[k].startswith('Job Zone')),d); print('ZONE',' '.join(L[j:j+14])[:900])
