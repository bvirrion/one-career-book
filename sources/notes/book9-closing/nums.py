"""number_check blocks, compact: number, words round it, the numbers held by the cited rows."""
import re,glob,sys
rows={}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\|\s*([a-z0-9]+:[A-Za-z0-9-]+)\s*\|(.*)',l)
        if m: rows[m[1]]=m[2]
o=open(sys.argv[1],encoding='utf8').read().split('\n');n=0
for j in range(len(o)-2):
    m=re.match(r'(\S+)\.tex:(\d+)  (.*)',o[j])
    if not m: continue
    if re.match(r'\s*\S*\\paragraph\{\d\d?\.\d\d\.\}',o[j+1]): continue
    ids=re.findall(r'[a-z0-9]+:[A-Za-z0-9-]+',o[j+2]); n+=1
    print('%s:%s n=%s | %s'%(m[1].split('/')[-1],m[2],m[3],o[j+1].strip()[:170]))
    for x in ids:
        r=rows.get(x,'MISSING').split('|'); print('   ',x,'|',r[0].strip()[:110],'|',(r[1] if len(r)>1 else '').strip()[:60])
print(n,'blocks')
