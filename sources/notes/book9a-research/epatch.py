#!/usr/bin/env python3
"""epatch.py <file.pat>: replaces pay cells, ledger rows and text of an older chapter of half 9A.
Blocks: =slug, =csv (rows cc,point,... replace the row with the same cc,point), =src (| KEY | title | URL |),
=rows (| id | text | value | unit | KEY |), =drop (ledger ids to take out), =text (old >>> new, one per line)."""
import csv, io, re, sys
blocks, cur = {}, None
for line in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    m = re.fullmatch(r'=(slug|csv|src|rows|drop|text)', line)
    if m: cur = m[1]; blocks[cur] = []
    elif cur and line.strip(): blocks[cur].append(line)
slug = blocks['slug'][0].strip()
p = f'data/pay/{slug}.csv'
rows = list(csv.reader(open(p, encoding='utf-8')))
for new in csv.reader(io.StringIO('\n'.join(blocks.get('csv', [])))):
    assert len(new) == len(rows[0]), new
    hit = [i for i, r in enumerate(rows) if r[:2] == new[:2]]
    assert len(hit) == 1, new
    rows[hit[0]] = new
with open(p, 'w', encoding='utf-8', newline='') as f: csv.writer(f, lineterminator='\n').writerows(rows)
p = f'sources/ledger/{slug}.md'
led = open(p, encoding='utf-8').read().split('\n')
gone = {x.strip() for l in blocks.get('drop', []) for x in l.split(',')}
led = [l for l in led if not (l.startswith('| ') and l.split('|')[1].strip() in gone)]
have = {l.split('|')[1].strip() for l in led if l.startswith('| ')}
src = [l for l in blocks.get('src', []) if l.split('|')[1].strip() not in have]
last = max(i for i, l in enumerate(led) if l.startswith('| ') and 'http' in l and ':' not in l.split('|')[1])
led[last+1:last+1] = src
for l in blocks.get('rows', []):
    assert l.count('|') == 6, l
    key = l.split('|')[1].strip(); full = l.rstrip() + ' 2026-12-23 |'
    led = [x for x in led if not (x.startswith('| ') and x.split('|')[1].strip() == key)]
    last = max(i for i, x in enumerate(led) if x.startswith('| '))
    led.insert(last + 1, full)
open(p, 'w', encoding='utf-8').write('\n'.join(led))
p = f'parts/book9/careers/{slug}.tex'
t = open(p, encoding='utf-8').read()
for l in blocks.get('text', []):
    a, b = l.split(' >>> ')
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b.rstrip('\n'))
open(p, 'w', encoding='utf-8').write(t)
k = [r for r in rows[1:] if r[7] == 'E']
from collections import Counter
print(slug, 'E', len(k), dict(Counter(r[0] for r in k)))
