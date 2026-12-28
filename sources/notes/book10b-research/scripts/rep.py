"""rep.py <file> < pairs : lines 'OLD' '=>' 'NEW' '--' ; each OLD must occur exactly once"""
import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
for blk in sys.stdin.read().split('\n--\n'):
    if not blk.strip(): continue
    a,b=blk.strip('\n').split('\n=>\n') if '\n=>\n' in blk else (blk.strip('\n').replace('\n=>',''),'')
    c=s.count(a)
    if c!=1: print('!!',c,a[:80]); continue
    s=s.replace(a,b)
open(p,'w',encoding='utf8').write(s)
