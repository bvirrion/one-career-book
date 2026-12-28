import sys
slug,prefix,title=sys.argv[1:4]; so=[];ro=[]
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip(): continue
    f=[x.strip() for x in l.split('|')]
    if f[0]=='S': so.append(f'| {f[1]} | {f[2]} | {f[3]} |')
    elif f[0]=='R': 
        assert len(f)==6,(len(f),l); ro.append(f'| {prefix}:{f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | 2026-12-23 |')
    else: raise SystemExit('bad '+l)
so.append('| B10-SHARED | Rows of the shared ledgers named in the claim | the URLs are in those ledgers |')
open(f'/home/bvirrion/repositories/one-course/one-career-book/sources/ledger/{slug}.md','w').write(f'# Ledger: {title} (Book 10, half A)\n\nShared rows: `study-10a-pay.md` (bizapay), `study-10a-routes.md` (bizart), `study-minimum-wage.md`, `study-us-bls-9-14.md`.\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n'+'\n'.join(so)+'\n\n## Rows\n\n| id | claim | value | unit | source | accessed |\n|---|---|---|---|---|---|\n'+'\n'.join(ro)+'\n')
