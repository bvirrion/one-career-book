import sys,re
L=[x.strip(' |') for x in open(sys.argv[1]).read().split('\n')]; L=[x for x in L if x]
cur=None;out=[];d={}
for i,x in enumerate(L):
    if ' — ' in x: cur=x.split(' — ')[0]
    if x=='responded:' and re.match(r'^\d+%$',L[i-1]): d.setdefault(cur,[]).append((L[i+1],int(L[i-1][:-1])))
KEEP='Protective|Exact|Hands|Time Pressure|Work Week|Repetitive|Schedules|Noise|Standing|Sitting|Bending|Walking|Contaminants|Hazardous|Burns|Hot or Cold|Cramped|High Places|Indoors|Outdoors|Pace|Automation|Error|Group or Team|Safety of Other|Kneeling|Competition|Climbing|Vehicle|Vibration|Radiation|Lighting|Contact With|Unpleasant|Public in'
for k,v in d.items():
    if re.search(KEEP,k):
        v=sorted(v,key=lambda a:-a[1])[:2]
        print(k[:60]+': '+'; '.join(f'{a[:38]} {b}' for a,b in v))
