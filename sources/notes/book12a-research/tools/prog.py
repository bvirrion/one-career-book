#!/usr/bin/env python3
"""prog.py <slug> [<next text>]: fill the PROGRESS row of a finished career."""
import sys,re,csv,subprocess,collections
slug=sys.argv[1]; p='sources/BOOK12A_PROGRESS.md'
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f'build/book12a/ch/one_career_book_12_{slug}.pdf'],capture_output=True,text=True).stdout)[1])-4
s=open(p,encoding='utf-8').read()
m=re.search(r'\| (\d+) \| ([^|]+) \| '+slug+r' \| (\w+) \|.*',s); pre=m[3]
rows=sum(l.startswith(f'| {pre}:') for l in open(f'sources/ledger/{slug}.md',encoding='utf-8'))
e=collections.OrderedDict()
for r in csv.DictReader(open(f'data/pay/{slug}.csv',encoding='utf-8')):
    if r['kind']=='E': e[r['cc']]=e.get(r['cc'],0)+1
s=s.replace(m[0],f"| {m[1]} | {m[2]} | {slug} | {pre} | done, looked at | {n} | {rows} | {sum(e.values())}: {', '.join(f'{k} {v}' for k,v in e.items())} |")
if len(sys.argv)>2: s=re.sub(r'\*\*Next:\*\*.*','**Next:** '+sys.argv[2],s,count=1)
open(p,'w',encoding='utf-8').write(s); print(re.search(r'\| \d+ \| [^|]+ \| '+slug+' .*',s)[0])
