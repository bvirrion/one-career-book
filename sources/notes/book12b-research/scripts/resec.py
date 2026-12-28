# resec.py <slug>: work/<slug>.txt + new/<slug>.txt -> work/<slug>.txt (old one kept once as work/<slug>.old)
# the new file holds sections "S x" with T/P/B lines (replace all T/P/B of that section), and any of @cap, @prompt, @img, G <label>, M (replace the same line)
import sys,re,os
s=sys.argv[1]; W='/tmp/claude-1000/s/970553487341/scratchpad/book12b/'
S="psychologist counselling-psychologist educational-psychologist occupational-psychologist neuropsychologist psychotherapist counsellor addiction-counsellor clinical-psychologist forensic-psychologist health-psychologist sports-psychologist".split()
p=W+f'work/{s}.txt'; old=open(p,encoding='utf8').read()
if not os.path.exists(W+f'work/{s}.old'): open(W+f'work/{s}.old','w',encoding='utf8').write(old)
new={}; tops=[]; cur=None
for l in open(W+f'new/{s}.txt',encoding='utf8').read().split('\n'):
    if not l.strip(): continue
    if l.startswith('S '): cur=l[2:].strip(); new[cur]=[]
    elif l[0] in '@GMDRC' and l[:2] in ('@c','@p','@i','G ','M ','DC','R ','C '): tops.append(l)
    else: new[cur].append(l)
out=[]; sec=None; names=set(new)
def key(l):
    if l[0]=='@': return l.split()[0]
    if l[:2]=='M ' or l[:3]=='DC ': return l.split()[0]
    return ' | '.join(l.split(' | ')[:1])
T={key(l):l for l in tops}
for l in old.split('\n'):
    if l.startswith('S '):
        sec=l[2:].strip(); out.append(l); out+=new.get(sec,[]); continue
    if sec in names and l[:2] in ('T ','P ','B '): continue
    if l.strip() and (l[0]=='@' or l[:2] in ('G ','M ','R ','C ') or l[:3]=='DC '):
        l=T.pop(key(l),l)
    m=re.match(r'X ([^|]+) \| - \|(.*)',l)
    if m and m[1].strip().lower().replace(' ','-') in S: l=f"X {m[1].strip()} | {m[1].strip().lower().replace(' ','-')} |{m[2]}"
    out.append(l)
if T: print('UNPLACED',list(T))
open(p,'w',encoding='utf8').write('\n'.join(out))
