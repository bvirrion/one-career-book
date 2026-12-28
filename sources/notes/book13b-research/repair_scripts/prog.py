# prog.py slug pages next-line-text : fill the progress row
import csv,sys,re,collections
R='/home/bvirrion/repositories/one-course/one-career-book/'
slug,pages,nxt=sys.argv[1:4]
p=R+'sources/BOOK13B_PROGRESS.md'; t=open(p).read()
m=re.search(r'\| (\d+) \| ([^|]+) \| '+slug+r' \| (\w+) \|.*',t); pre=m.group(3)
n=sum(l.startswith('| '+pre+':') for l in open(R+f'sources/ledger/{slug}.md'))
c=collections.Counter(); k=collections.Counter()
for r in csv.DictReader(open(R+f'data/pay/{slug}.csv')):
    k[r['kind']]+=1
    if r['kind']=='E': c[r['cc']]+=1
e=str(k['E'])+': '+' '.join(f'{a} {b}' for a,b in c.items())
t=t.replace(m.group(0),f"| {m.group(1)} | {m.group(2)} | {slug} | {pre} | done | {pages} | {n} | {e} |")
t=re.sub(r'\*\*Next:\*\*.*','**Next:** '+nxt,t,1); open(p,'w').write(t)
print(m.group(1),slug,n,e,dict(k))
tex=open(R+f'parts/book13/careers/{slug}.tex').read(); x=re.search(r'(\w+) cells\s*\(',tex)
print('cells in text:',x.group(1) if x else None)
