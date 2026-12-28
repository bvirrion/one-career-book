"""Estimate rows that clean() had dropped by mistake: written again from the pay file (value, method, inputs)."""
from fx import *; import glob
allr={}
for f in glob.glob(f'{R}/sources/ledger/*.md'):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\|\s*([\w-]+:[\w.-]+)\s*\|',l)
        if m: allr[m.group(1)]=[a.strip() for a in l.strip().strip('|').split(' | ')]
n=0
for s in 'teaching-assistant early-years-teacher primary-school-teacher teacher special-needs-teacher language-teacher school-counsellor special-educational-needs-coordinator'.split():
    S(s); p_=PRE[s]; keys=set(re.findall(r'^\| ([A-Za-z][\w.-]+) \|',open(f'{R}/sources/ledger/{s}.md',encoding='utf8').read(),re.M))
    for x_ in rows_(s):
        i=x_['ledger'].split()[0]
        if x_['kind']=='E' and i not in allr:
            inp=x_['ledger'].split()[1:]; k=[allr[j][4] for j in inp if j in allr]; k=[a for a in k if a in keys] or k
            v=x_['low'] if x_['low']==x_['high'] else x_['low']+'--'+x_['high']
            meth=x_['method']; 
            led(f"| {i} | Estimate, {CN[x_['cc']]}, {s.replace('-',' ')}, {x_['point'].replace('-','--')} years: {meth} ({', '.join(inp)}) | {v} | {CU[x_['cc']]} a {x_['period']} | {k[0] if k else '?'} | {D} |"); n+=1
            if not k or k[0] not in keys: print('source key?',s,i,k)
print(n)
