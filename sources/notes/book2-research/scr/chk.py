import re,sys,glob
R='/home/bvirrion/repositories/one-course/one-career-book/'
s=open(R+'parts/book2/careers/%s.tex'%sys.argv[1]).read()
rows={}
for f in glob.glob(R+'sources/ledger/*.md'):
    for l in open(f):
        m=re.match(r'\| ([a-z]+:[^ ]+) \| (.*) \|$',l.strip())
        if m:
            p=m.group(2).split(' | ')
            rows[m.group(1)]=p[0]+' = '+(p[1] if len(p)>1 else '')
s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',s,flags=re.S)
s='\n'.join(l for l in s.split('\n') if not l.startswith('%') or 'ledger' in l)
print(re.sub(r'\n{2,}','\n',s[s.find('\\glance{The job'):]))
ids=[]
for x in re.findall(r'ledger: (.*)',s):
    for i in re.split(r'[,\s]+',x):
        if i and i not in ids: ids.append(i)
print('-----')
seen=set(open('/tmp/seen_b2').read().split()) if len(sys.argv)>2 else set()
for i in ids: print(i,'::',rows.get(i,'MISSING')[:420])
