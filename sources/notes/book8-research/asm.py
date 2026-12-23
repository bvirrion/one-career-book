"""asm.py slug body : new chapter = body with @@HEAD@@ @@ROUTE@@ @@MAP@@ @@PAY@@ taken from the present .tex"""
import sys,re
slug,body=sys.argv[1:3]
f=f'/home/bvirrion/repositories/one-course/one-career-book/parts/book8/careers/{slug}.tex'
o=open(f,encoding='utf8').read(); b=open(body,encoding='utf8').read()
figs=re.findall(r'\\begin\{omfigure\}.*?\\end\{omfigure\}',o,re.S)
head=o[:o.index('\\begin{ataglance}')]
pay=re.search(r'\\begin\{figure\}\[!htb\]\n\\begin\{datedfloat\}\{2026\}\n\\input\{figdata.*?\\end\{figure\}',o,re.S)[0]
for k,v in (('HEAD',head),('ROUTE',figs[0]),('MAP',figs[-1]),('PAY',pay)): b=b.replace(f'@@{k}@@',v.rstrip('\n'))
assert '@@' not in b
open(f,'w',encoding='utf8').write(b)
