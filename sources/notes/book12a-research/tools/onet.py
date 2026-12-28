import sys,re
t=open(sys.argv[1],encoding='utf8').read()
i=t.find('Tasks'); L=[x.strip() for x in t.split('\n')]
# tasks: lines ending with '.' between 'displayed' and 'Find occupations related to multiple tasks'
try:
    a=next(k for k,x in enumerate(L) if 'displayed' in x); b=next(k for k,x in enumerate(L) if x.startswith('Find occupations related to multiple tasks'))
    print('TASKS:',' / '.join(x for x in L[a:b] if len(x)>25 and 'displayed' not in x))
except StopIteration: pass
s=' '.join(L)
for name in ['Duration of Typical Work Week','Work Schedules','Freedom to Make Decisions','Time Pressure','Deal With External','Conflict Situations','Dealing With Unpleasant','Spend Time Sitting','Spend Time Standing','Spend Time Walking','Work With or Contribute','Public Speaking','Level of Competition','Electronic Mail|E-Mail','Importance of Being Exact','Exposed to Disease','Physical Proximity','Outdoors, Exposed','Spend Time Making Repetitive','Consequence of Error','Telephone','Sounds, Noise','Face-to-Face','Contact With Others','Health and Safety of Other']:
    m=re.search('('+name+r')[^—]*— (.*?)Related occupations',s)
    if m: print(name.split('|')[0]+':','; '.join(f'{p}% {q.strip()}' for p,q in re.findall(r'(\d+)%\s+responded:\s+(.*?)(?=\s+\d+%|$)',m[2])))
m=re.search(r'How much education does a new hire.*?responded?:?(.{0,600})',s)
m=re.search(r'Respondents said:(.{0,400})',s)
if m: print('EDU:',m[1])
