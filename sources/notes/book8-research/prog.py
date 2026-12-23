"""prog.py : refresh the finished rows of sources/BOOK8_PROGRESS.md (pages, own rows, E cells by country) from the files."""
import re,csv,subprocess,collections
R='/home/bvirrion/repositories/one-course/one-career-book/'; B='/tmp/claude-1000/s/466890632937/scratchpad/book8/sh/'
sl=re.findall(r'careers/([a-z-]+)\}',open(R+'parts/book8/book.tex').read()); f=R+'sources/BOOK8_PROGRESS.md'; t=open(f).read()
for s in sl:
    led=open(R+f'sources/ledger/{s}.md').read(); p=re.search(r'prefix `(\w+)`',led)[1]
    rows=len(re.findall(r'^\| '+p+':',led,re.M)); c=collections.Counter(r['cc'] for r in csv.DictReader(open(R+f'data/pay/{s}.csv')) if r['kind']=='E')
    o=subprocess.run([B+'pages.sh',s],capture_output=True,text=True).stdout; a,b=map(int,re.search(r'pages (\d+)-(\d+)',o).groups())
    order=[k for k in 'fr nl es pt br in id sa us uk'.split() if c[k]]
    new=f"done | {b-a+1} | {rows} | {sum(c.values())} ({', '.join(f'{k} {c[k]}' for k in order)}) |"
    t,n=re.subn(r'^(\| \d+ \| [^|]*\| '+s+r' \|)[^\n]*$',lambda m:f'{m[1]} `{p}` | {new}',t,flags=re.M); assert n==1,s
open(f,'w').write(t); print(len(sl),'careers')
