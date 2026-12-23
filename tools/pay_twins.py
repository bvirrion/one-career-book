#!/usr/bin/env python3
"""List pairs of careers of one book whose pay tables agree in many countries.

usage: python3 tools/pay_twins.py [--min 7] 2 3 8
A pair is printed when the four pay points (low, high, period) are identical in at least --min of the ten countries.
"""
import argparse, collections, csv, glob, itertools, os

ap = argparse.ArgumentParser()
ap.add_argument('--min', type=int, default=7)
ap.add_argument('books', nargs='+')
a = ap.parse_args()
for b in a.books:
    tables = {}
    for tex in sorted(glob.glob(f'parts/book{b}/careers/*.tex')):
        slug = os.path.basename(tex)[:-4]
        path = f'data/pay/{slug}.csv'
        if not os.path.exists(path):
            continue
        t = collections.defaultdict(list)
        with open(path, newline='') as fh:
            for r in csv.DictReader(l for l in fh if not l.startswith('#')):
                t[r['cc']].append((r['point'], r['low'], r['high'], r['period']))
        tables[slug] = t
    pairs = []
    for x, y in itertools.combinations(tables, 2):
        same = [c for c in tables[x] if tables[x][c] == tables[y].get(c)]
        if len(same) >= a.min:
            pairs.append((len(same), x, y, same))
    print(f'book {b}: {len(tables)} tables, {len(pairs)} pairs alike in {a.min} or more countries')
    for n, x, y, same in sorted(pairs, reverse=True):
        print(f'  {n:2}  {x} / {y}: {" ".join(same)}')
