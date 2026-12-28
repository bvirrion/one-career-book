"""List the table cells of Book 14 that print 'none found' / 'no figure found' (python3 cells14.py [slug...])."""
import re,sys,glob,os,collections
B='parts/book14/careers/'
sl=sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(B+'*.tex'))
tot=collections.Counter()
for s in sl:
    out=[];hdr=None
    for n,l in enumerate(open(B+s+'.tex'),1):
        m=re.match(r'Country & (.*?)\\\\',l)
        if m: hdr=[h.strip() for h in m[1].split('&')];t='R' if 'route' in m[1] else 'S'
        if re.search(r'no(ne| figure| place)? ?(was )?found',l,re.I):
            if '&' in l and hdr:
                row=l.split('\\\\%')[0].split('&'); c=row[0].strip()
                led=l.split('ledger:')[-1].strip() if 'ledger:' in l else ''
                out.append(f'{n}{t} {c}: '+' | '.join(x.strip() for x in row[1:])+'  ['+led+']'); tot[s]+=sum('found' in x for x in row[1:])
            else: out.append(f'{n}T {l.strip()[:260]}')
    if out: print('##',s,tot[s]); print('\n'.join(out))
print(sum(tot.values()))
