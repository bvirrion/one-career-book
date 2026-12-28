# rows.py slug prefix [src]: own rows without estimates + shared rows cited; then old G/D/E/L/C lines unless 'x'
import sys,re,glob
S='/tmp/claude-1000/s/970553487341/scratchpad/book12a/'; s,p=sys.argv[1:3]
R={}
for f in glob.glob('sources/ledger/*.md')+['sources/data_ledger.md']:
    for l in open(f,encoding='utf8'):
        m=re.match(r'\|\s*([a-z][A-Za-z0-9]*:[^\s|]+)\s*\|(.*)',l)
        if m: c=[x.strip() for x in m[2].split('|')]; R[m[1]]=(c[0],c[1] if len(c)>1 else '')
try: t=open(S+'src_old/'+s+'.src').read()
except: t=open('parts/book12/careers/'+s+'.tex').read()
own=[k for k in R if k.startswith(p+':') and '-est-' not in k]
cited=[k for k in dict.fromkeys(re.findall(r'[a-z][A-Za-z0-9]*:[A-Za-z0-9-]+',t)) if k in R and not k.startswith(p+':')]
for k in own+cited:
    q,v=R[k]; print(k,'|',q[:700],'|' if v in('list','text','rule') or len(v)>60 else '| '+v)
if len(sys.argv)<4:
    print('----')
    for l in t.split('\n'):
        if l[:2] in('G ','D ','E ','L ','C ','M ','R ','T '): print(l[:420])
