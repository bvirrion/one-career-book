import re,sys
t=open(f'dl6/on-{sys.argv[1]}.txt').read(); t=re.sub(r'[ \t]+',' ',t); L=[l.strip() for l in t.split('\n') if l.strip()]
i=[k for k,l in enumerate(L) if l=='Tasks'][-1] if 'Tasks' in L else 0
print('TITLES',[L[k+1] for k,l in enumerate(L) if l.startswith('Sample of reported')][:1])
seen=set()
for k,l in enumerate(L):
    if re.match(r'^\d{2}$',l) and k+2<len(L) and L[k+1]==l and len(L[k+2])>40 and L[k+2] not in seen and len(seen)<22:
        seen.add(L[k+2]); print(l,L[k+2][:200])
W=['Spend Time Standing','Spend Time Walking','Spend Time Bending','Physical Proximity','Exposed to Disease','Duration of Typical','Unpleasant','Aggressive','Freedom to Make','Contact With Others','Time Pressure','Outdoors, Exposed','Health and Safety of Other','Conflict','Consequence of Error','Work Schedules','Level of Compet','Impact of','Work With or Contrib']
for k,l in enumerate(L):
    if ' — ' in l and any(w in l for w in W):
        out=[];m=k+1
        while m<len(L) and L[m]!='Related occupations' and ' — ' not in L[m] and m<k+22:
            if re.match(r'^\d+%$',L[m]) and L[m+1]==L[m]: out.append(L[m]+' '+(L[m+3] if L[m+2].startswith('resp') else L[m+2]))
            m+=1
        print('*',l.split(' — ')[0],out)
for k,l in enumerate(L):
    if l.startswith('Median wages') or l.startswith('Employment (20') or l.startswith('Projected growth (') or l.startswith('Projected job openings ('): print(l,L[k+1])
for k,l in enumerate(L):
    if l=='Education' or 'level of education' in l.lower(): print('EDU',L[k:k+14])
