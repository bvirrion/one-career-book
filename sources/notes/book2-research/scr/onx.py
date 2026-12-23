#!/usr/bin/env python3
"""onx.py soc [n]  compact O*NET page (saved as dl/o_<soc>.00.txt): core tasks and work-context answers"""
import re,sys
D='/tmp/claude-1000/s/466890632937/scratchpad/book2/dl/'
soc=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 14
t=re.sub(r'\s+',' ',open(f'{D}o_{soc}.00.txt').read()); i=t.find('Tasks Save'); j=t.find('Occupational Requirements Work Activities Save',i)
for x in re.findall(r'(?:Core|Supplemental|New) \| (.*?)(?= Related occupations| \d+ \||$)',t[i:j])[:n]: print('-',x[:190])
i=t.find('Work Context Save'); s=t[i:]; out=[]
for a,q,b in re.findall(r'([A-Z][^—]{5,150}?) — (How[^?]*|What[^?]*)\? (.*?)(?= Related occupations)',s):
    r=re.findall(r'(\d+)% \d+% responded: ([A-Za-z ,\-0-9]+?)(?= \d+%|$)',b)
    if r: out.append(f"{a.split('Related occupations ')[-1][-45:]}: "+'; '.join(f"{p} {w[:22]}" for p,w in r[:1]))
print(' | '.join(out))
