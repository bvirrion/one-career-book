"""Second try, few at a time, for the hosts robots_all.py could not reach: robots_retry.py <dir of r?.txt> <out file>."""
import glob, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlsplit
sys.path.insert(0, 'tools')
from robots_ok import AGENTS, rules
rows = [l.rstrip('\n').split('\t') for f in glob.glob(sys.argv[1] + '/r?.txt') for l in open(f) if l.startswith('UNKNOWN')]
rows = [r for r in rows if r[2].startswith('unreachable')]
root = lambda u: '%s://%s' % urlsplit(u)[:2]
by = {}
for r in rows: by.setdefault(root(r[1]), []).append(r)
with open(sys.argv[2], 'w') as o, ThreadPoolExecutor(12) as e:
    todo = {e.submit(rules, h): h for h in sorted(by)}
    for d in as_completed(todo):
        p, why = d.result()
        for _, u, _, c in by[todo[d]]:
            if p is None: s, w = 'UNKNOWN', why
            else:
                bad = [] if p == 'none' else [a for a in AGENTS if not p.can_fetch(a, u)]
                s, w = ('CLOSED', ' '.join(bad)) if bad else ('OPEN', '')
            print(s, u, w, c, sep='\t', file=o, flush=True)
