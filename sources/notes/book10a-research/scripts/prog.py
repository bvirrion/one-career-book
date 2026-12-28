import re,sys,csv,collections,os
p='sources/BOOK10A_PROGRESS.md'; s=open(p).read()
for slug in sys.argv[1:]:
    own=len(re.findall(r'^\| [a-z]+:',open(f'sources/ledger/{slug}.md').read(),re.M))
    c=collections.Counter(r[0] for r in csv.reader(open(f'data/pay/{slug}.csv')) if len(r)>7 and r[7]=='E')
    e=f"{sum(c.values())} ({' '.join(k+str(c[k]) for k in ['fr','nl','es','pt','br','in','id','sa','us','uk'] if c[k])})"
    n=re.search(r'\((\d+) pages|(\d+) pages',os.popen(f'pdfinfo build/book10a/ch/one_career_book_10_{slug}.pdf | grep Pages').read())
    pages=int(os.popen(f'pdfinfo build/book10a/ch/one_career_book_10_{slug}.pdf 2>/dev/null').read().split('Pages:')[1].split()[0])-4
    s,k=re.subn(rf'(\| \d+ \| [^|]+\| {re.escape(slug)} \| [a-z]+ \|)[^\n]*',lambda m:m.group(1)+f' done, pages looked at | {pages} | {own} | {e} |',s)
    assert k==1,slug
open(p,'w').write(s)
