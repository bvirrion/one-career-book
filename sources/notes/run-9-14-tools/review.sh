#!/bin/bash
# review.sh <half> <seed> [first page]: gates, colour, twins, size, sampled facts, page sheet
S=/tmp/claude-1000/s/970553487341/scratchpad; h=$1; n=${h%[ab]}; l=${h: -1}
date; tail -1 sources/usage_watch.log | cut -c1-34; ls sources/PAUSE 2>/dev/null
tools/gates.sh book$h --log; python3 tools/colour_check.py -q $h; python3 tools/pay_twins.py $n | head -8; python3 tools/profile_size.py $n | grep -i thin
python3 sources/notes/run-9-14-tools/style.py | grep -E "words|^$h"
python3 - $h $2 <<'P'
import random,re,glob,sys
h=sys.argv[1]; n=h[:-1]; random.seed(int(sys.argv[2])); rows={}
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f):
        r=re.match(r'\|\s*([a-z][A-Za-z0-9]*:[^\s|]+)\s*\|(.*)',l)
        if r: rows[r[1]]=r[2]
fs=[]
for l in open('sources/halves.tsv'):
    c=l.split('\t')
    if c[0]==h: fs+=re.findall(r'^\\input\{(parts/book\d+/careers/[^}]+)\}',open('parts/book%s/groups/%s.tex'%(n,c[1])).read(),re.M)
L=[]
for s in fs:
    for l in open(s+'.tex'):
        m=re.search(r'% ledger: (.*)$',l)
        if m and l.startswith('\\paragraph') and re.search(r'\d',l.split('% ledger')[0]): L.append((s.split('/')[-1],l.split('% ledger')[0].strip(),m[1]))
for s,t,k in random.sample(L,min(8,len(L))):
    print('##',s,t[:520])
    for x in k.split(',')[:4]: print('    ',x.strip(),'=>',rows.get(x.strip().split(' ')[0],'MISSING')[:330])
P
p=$S/p$h; mkdir -p $p; f=${3:-20}; pdf=build/book$h/one_career_book_${n}_$l.pdf; pdfinfo $pdf | grep Pages
pdftoppm -r 60 -png -f $f -l $((f+17)) $pdf $p/s$f
ffmpeg -loglevel error -y -pattern_type glob -i "$p/s$f-*.png" -vf "tile=6x3:padding=6" -frames:v 1 $p/sheet$f.png; echo $p/sheet$f.png
