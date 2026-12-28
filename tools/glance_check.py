#!/usr/bin/env python3
"""Compare the pay line of "At a glance" with the pay table.

usage: glance_check.py [-q] <book>[a|b] ... | all
WRONG  "from X (country) to Y (country)" does not give the lowest and highest cell of the table
~      a line of another form differs from the lowest or highest cell: it may be right, look at it
?      the line could not be read (no amount in US dollars); look at it
"""
import re, sys, glob, os
C = {'France': 'fr', 'Netherlands': 'nl', 'Spain': 'es', 'Portugal': 'pt', 'Brazil': 'br', 'India': 'in',
     'Indonesia': 'id', 'Saudi Arabia': 'sa', 'United States': 'us', 'United Kingdom': 'uk'}
ALIAS = [('Netherlands|Dutch', 'nl'), ('France|French', 'fr'), ('Spain|Spanish', 'es'), ('Portugal|Portuguese', 'pt'),
         ('Brazil', 'br'), ('Indonesia', 'id'), (r'India\b|Indian\b', 'in'), ('Saudi', 'sa'),
         (r'United States|\bUS\b|America|\bUSA\b|Alaska|California', 'us'),
         (r'United Kingdom|\bUK\b|Britain|British|England|Scotland', 'uk')]
MUL = {'k': 1e3, 'M': 1e6, '': 1}


def cell(s):
    v = [float(a.replace(',', '')) * MUL[b] for a, b in re.findall(r'\\num\{([\d.,]+)\}([kM]?)', s)]
    return (min(v), max(v)) if v else None


def table(slug):
    p = 'figdata/out/%s_pay.tex' % slug
    if not os.path.exists(p):
        return None
    t, cur = {}, None
    for l in open(p):
        name = l.split('&')[0].strip()
        if name in C:
            cur = C[name]
        if '&' in l and (name == 'United States' or 'in USD' in name):
            t[cur] = [cell(x) for x in l.split(' & ')[1:]]
    return t


def country(s):
    best = None
    for rx, k in ALIAS:
        m = re.search(rx, s)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), k)
    return best and best[1]


def check(f):
    slug = os.path.basename(f)[:-4]
    t = table(slug)
    m = re.search(r'\\glance\{Pay\}\{(.*?)\}\s*%\s*ledger', open(f).read(), re.S)
    if not t or not m:
        return [('?', slug, 'no table or no pay line')]
    line = re.sub(r'\s+', ' ', m[1])
    out, read = [], 0
    parts, col = re.split(r'(?=[;.] )|(?=, (?:and )?(?:ten|after ten|at 10|after 10))', line), 0
    for p in parts:
        amounts = list(re.finditer(r'\\usd\{([\d.,]+)\}(?:\s*(?:--|to)\s*\\usd\{([\d.,]+)\}(?=[^\\]*\\usd))?', p))
        if re.search(r'\b(?:ten|10)\b[^\\]*years|years on', p):
            col = 3
        elif re.search(r'at entry|Entry|at the start|start', p):
            col = 0
        amounts = [(float(a[1].replace(',', '')), p[a.end():n]) for a, n in
                   zip(amounts, [b.start() for b in amounts[1:]] + [len(p)])]
        cells = {k: v[col] for k, v in t.items() if len(v) > col and v[col]}
        if not cells or not amounts:
            continue
        ends = len(amounts) == 2 and re.search(r'\b[Ff]rom\b|[Ee]ntry', p) and all(country(a) for _, a in amounts) and re.search(r'\bto\s*$', amounts[0][1])
        n0 = len(out)
        for i, (x, after) in enumerate(amounts):
            read += 1
            k = country(after)
            low = i == 0 and len(amounts) > 1 and not re.search(r'up to\s*$', p)
            own = [c for c, (lo, hi) in cells.items() if lo * .97 <= x <= hi * 1.03]
            if k and k not in own and k in cells:
                out.append(('WRONG', slug, '%s years %s: %s named, table has %s' % (int(x), '0 10'.split()[col == 3], k, cells[k])))
            elif not own:
                out.append(('WRONG', slug, '%d at %s years is in no cell' % (x, '0 10'.split()[col == 3])))
            if low:
                w = [(c, v) for c, v in cells.items() if v[1] < x * .97]
                if w:
                    out.append(('WRONG', slug, '%d at %s years is not the lowest: %s' % (x, '0 10'.split()[col == 3], w)))
            elif i == len(amounts) - 1:
                w = [(c, v) for c, v in cells.items() if v[0] > x * 1.03]
                if w:
                    out.append(('WRONG', slug, '%d at %s years is not the highest: %s' % (x, '0 10'.split()[col == 3], w)))
        if not ends:
            out[n0:] = [('~',) + x[1:] for x in out[n0:]]
    return out or ([] if read else [('?', slug, line[:160])])


args = [a for a in sys.argv[1:] if a != '-q']
if args == ['all']:
    args = [str(i) for i in range(1, 15)]
bad = 0
for a in args:
    n = a.rstrip('ab')
    fs = sorted(glob.glob('parts/book%s/careers/*.tex' % n))
    if a != n:
        g = [l.split('\t')[1] for l in open('sources/halves.tsv') if l.startswith(a + '\t')]
        s = set(re.findall(r'^\\input\{parts/book\d+/careers/([^}]+)', ''.join(open('parts/book%s/groups/%s.tex' % (n, x)).read() for x in g), re.M))
        fs = [f for f in fs if os.path.basename(f)[:-4] in s]
    r = [x for f in fs for x in check(f)]
    w = {x[1] for x in r if x[0] == 'WRONG'}
    bad += len(w)
    print('book %s: %d profiles, %d with a wrong line, %d not read' % (a, len(fs), len(w), sum(x[0] == '?' for x in r)))
    if '-q' not in sys.argv:
        for x in r:
            print('  %-5s %-34s %s' % x)
sys.exit(bool(bad))
