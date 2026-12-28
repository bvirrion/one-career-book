import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg'): s.k+=1
        if t in('p','div','li','tr','br','h1','h2','h3','h4','table','section'): s.o.append('\n')
        if t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg') and s.k: s.k-=1
    def handle_data(s,d):
        if not s.k: s.o.append(d)
b=open(sys.argv[1],'rb').read()
m=re.search(rb'charset=["\']?([\w-]+)',b[:3000]); enc=m[1].decode() if m else 'utf8'
try: t=b.decode(enc,'replace')
except LookupError: t=b.decode('utf8','replace')
p=P(); p.feed(t); x=''.join(p.o); x=re.sub(r'[ \t\r]+',' ',x); print(re.sub(r'\n\s*\n+','\n',x))
