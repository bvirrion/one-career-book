import re,csv,subprocess,collections
R='sources/BOOK8_PROGRESS.md'; L=open(R).read().split('\n')
P=dict(zip(range(47,61),'metr clisc ocea soils gisa carto envc ehoff wasto natco seis remse susc watrm'.split()))
pages=__import__('json').load(open('/tmp/claude-1000/s/466890632937/scratchpad/book8/st7/pages.json')) if __import__('os').path.exists('/tmp/claude-1000/s/466890632937/scratchpad/book8/st7/pages.json') else {}
for i,l in enumerate(L):
    m=re.match(r'\| (\d+) \| ([^|]+) \| ([a-z-]+) \|',l)
    if m and int(m[1]) in P:
        n=int(m[1]);s=m[3];p=P[n]
        rows=len(re.findall(rf'^\| {p}:',open(f'sources/ledger/{s}.md').read(),re.M))
        k=collections.Counter(r['cc'] for r in csv.DictReader(open(f'data/pay/{s}.csv')) if r['kind']=='E')
        o='fr nl es pt br in id sa us uk'.split()
        L[i]=f"| {n} | {m[2]} | {s} | `{p}` | done | {pages.get(s,8)} | {rows} | {sum(k.values())} ("+', '.join(f'{c} {k[c]}' for c in o if k[c])+") |"
open(R,'w').write('\n'.join(L))
