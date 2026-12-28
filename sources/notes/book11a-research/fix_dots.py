"""fix_dots.py <slug>... : full stop at the end of paragraph headings (not after . ? ! :). Repo root."""
import re,sys
for s in sys.argv[1:]:
    p='parts/book11/careers/%s.tex'%s; t=open(p,encoding='utf8').read()
    n,c=re.subn(r'\\paragraph\{([^{}]*[^{}.?!:])\}',r'\\paragraph{\1.}',t)
    print(s,c,'left',len(re.findall(r'\\paragraph\{[^\n]*?[^.?!:]\} ',n))); open(p,'w',encoding='utf8').write(n)
