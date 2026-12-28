# v.py <dir> [minlen] [maxchars] [linecap] : long lines only, without menus and repeats
import sys
d=sys.argv[1];m=int(sys.argv[2]) if len(sys.argv)>2 else 60;M=int(sys.argv[3]) if len(sys.argv)>3 else 5000;C=int(sys.argv[4]) if len(sys.argv)>4 else 450
seen=set();n=0
print('=====',d)
for l in open(d+'/t.txt',encoding='utf-8',errors='replace'):
    l=' '.join(l.split())
    if len(l)<m or l in seen: continue
    seen.add(l);l=l[:C];n+=len(l)
    if n>M: print('...');break
    print(l)
