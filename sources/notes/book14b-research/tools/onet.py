import sys,re
t=[l.strip() for l in open(sys.argv[1])]; t=[l for l in t if l and l not in('|','Related occupations')]
def sec(a,b):
    i=[k for k,l in enumerate(t) if l.startswith(a+' Save Table')]
    if not i: return []
    i=i[0]; o=[]
    for l in t[i+1:]:
        if 'Save Table' in l: break
        o.append(l)
    return o
print('TASKS'); print(' * '.join(l for l in sec('Tasks','') if not re.fullmatch(r'\d+|\| (Core|Supplemental)( \|)?|Core|\|.*\|.*|\| .*',l))[:4500])
print('CONTEXT'); 
q=None
for l in sec('Work Context',''):
    if '—' in l: q=l.split('—')[0].strip(); f=0; print('\n'+q,end=': ')
    elif re.match(r'\|?\s*\d+',l) or '%' in l or q: print(l.replace('responded',''),end=' ')
x=' '.join(t)
for k in ('Median wages','Employment (','Projected growth','Top industries'):
    m=x.find(k); print('\n'+k, x[m:m+300] if m>0 else '')
