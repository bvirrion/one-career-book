import re,sys
t=open(f'{sys.argv[2] if len(sys.argv)>2 else "dl6"}/on-{sys.argv[1]}.txt').read(); t=re.sub(r'[ \t]+',' ',t); L=[l.strip() for l in t.split('\n') if l.strip()]
print('TITLES',[L[k+1] for k,l in enumerate(L) if l.startswith('Sample of reported')][:1])
seen=[]
for k,l in enumerate(L):
    if re.match(r'^\d{2}$',l) and k+2<len(L) and L[k+1]==l and len(L[k+2])>40 and L[k+2] not in seen: seen.append(L[k+2])
for s in seen[:20]: print('-',s[:170])
SK=('Indoors, Not','E-Mail','Telephone','Letters','Frequency of Dec','Spend Time Keep','Radiation','Whole Body','High Places','Outdoors, Under','Public Speaking','Climbing','Work Group','Cramped','Specialized','Hazardous','Open Vehicle')
out=[]
for k,l in enumerate(L):
    if ' — ' in l and '?' in l:
        o=[];m=k+1
        while m<len(L) and ' — ' not in L[m] and m<k+24:
            if re.match(r'^\d+%$',L[m]) and L[m+1]==L[m]: o.append((int(L[m][:-1]),(L[m+3] if L[m+2].startswith('resp') else L[m+2])[:45]))
            m+=1
        n=l.split(' — ')[0]
        if o and n not in [x[0] for x in out] and not any(n.startswith(s) for s in SK): out.append((n,'; '.join(f'{a} {b}' for a,b in o if a>=10)))
for n,o in out: print('*',n,':',o)
for k,l in enumerate(L):
    if l.startswith(('Median wages','Employment (20','Projected growth (','Projected job openings (')): print(l,L[k+1])
