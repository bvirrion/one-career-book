"""Paragraphs, items and table lines of a chapter that cite given ids. usage: uses.py slug regex"""
import re,sys
s,rx=sys.argv[1],sys.argv[2]
L=open(f'parts/book9/careers/{s}.tex',encoding='utf8').read().split('\n')
i=0
# blocks: split at blank lines, table lines and items separately
buf=[];st=0
def out(st,b):
    t='\n'.join(b)
    if re.search(rx,t): print(f'--{s}:{st}\n{t}')
for n,l in enumerate(L,1):
    if not l.strip(): out(st,buf);buf=[];continue
    if re.search(r'\\\\ *%|\\\\%|^\\item|^\\paragraph|^\\glance|^\\dayrow',l) or l.startswith('%'):
        if l.startswith('% ledger') : buf=buf or [];
        out(st,buf) if buf and not l.startswith('%') else None
        if not l.startswith('%'): buf=[]
    if not buf: st=n
    buf.append(l[:900])
out(st,buf)
