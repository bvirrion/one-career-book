import sys,re
L=[l.strip() for l in open(sys.argv[1]) if l.strip()]
i=max(k for k,l in enumerate(L) if l=='Occupation-Specific Information') if 'Occupation-Specific Information' in L else 0
out=[];mode=None
for l in L[i:]:
    if l.startswith('Work Context') : mode='C'
    if l in('Job Zone','Technology Skills','Software Skills','Work Activities','Detailed Work Activities'): mode='C' if False else None
    if l=='Tasks': mode='T';continue
    if l=='Education': mode='E'
    if l in('Abilities','Interests'): mode=None
    if mode=='T' and len(l)>40: out.append('T '+l[:190])
    if mode=='C' and (len(l)<170): out.append('C '+l)
    if mode=='E' and len(l)<120: out.append('E '+l)
print('\n'.join(out[:int(sys.argv[2]) if len(sys.argv)>2 else 70]))
