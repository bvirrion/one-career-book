"""All ledger addresses of the series against robots.txt, one request per host: robots_all.py <shard> <shards> <out dir>."""
import glob, re, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
sys.path.insert(0, 'tools')
from robots_ok import AGENTS, rules
k, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
use = {}
for f in glob.glob('sources/ledger/*.md'):
    for u in re.findall(r'https?://[^\s|)>]+', open(f, encoding='utf8').read()):
        use.setdefault(u.rstrip('.,;'), set()).add(f.split('/')[-1][:-3])
roots = sorted({'%s://%s' % urlsplit(u)[:2] for u in use})[k::n]
with ThreadPoolExecutor(32) as e:
    seen = dict(zip(roots, e.map(rules, roots)))
with open(f'{out}/r{k}.txt', 'w') as o:
    for u in sorted(use):
        s = urlsplit(u); r = seen.get('%s://%s' % (s.scheme, s.netloc))
        if r is None: continue
        p, why = r
        if p is None: print('UNKNOWN', u, why, ','.join(sorted(use[u])), sep='\t', file=o)
        elif p != 'none':
            bad = [a for a in AGENTS if not p.can_fetch(a, u)]
            if bad: print('CLOSED', u, ' '.join(bad), ','.join(sorted(use[u])), sep='\t', file=o)
