# ncr.py nc.txt slug... : flagged numbers of number_check with their sentence and the cited rows
import re,sys,glob
R='/home/bvirrion/repositories/one-course/one-career-book/'
rows={}
for f in glob.glob(R+'sources/ledger/*.md'):
    for l in open(f):
        m=re.match(r'\| *([a-z0-9]+:[A-Za-z0-9-]+) *\|(.*)',l)
        if m:
            c=[x.strip() for x in m[2].split('|')]; rows[m[1]]=c
t=open(sys.argv[1]).read().split('\n'); want=set(sys.argv[2:])
i=0; seen=set()
while i<len(t):
    m=re.match(r'([a-z0-9-]+)\.tex:(\d+)\s+(.*)',t[i])
    if m and m[1] in want:
        nums=m[3].split(); body=t[i+1].strip(); ids=re.findall(r'[a-z0-9]+:[A-Za-z0-9-]+',t[i+2])
        plain=re.sub(r'\{,\}','',body)
        out=[s for s in re.split(r'(?<=[.;?]) ',plain) if any(re.search(r'(?<!\d)'+re.escape(n.replace(',',''))+r'(?!\d)',s.replace('{,}','').replace(',','')) for n in nums)]
        print('%s %s [%s] %s'%(m[1][:10],m[2],' '.join(nums),' // '.join(out) or plain[:200]))
        for k in ids:
            c=rows.get(k,['?']); print('   %s = %s'%(k.split(':')[1],' | '.join(c[:2])[:230]))
        i+=3
    else: i+=1
