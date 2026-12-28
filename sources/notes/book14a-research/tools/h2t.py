import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','svg','noscript'): s.k+=1
        elif t in('p','div','li','tr','h1','h2','h3','h4','br','section','dt','dd'): s.o.append('\n')
        elif t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','svg','noscript') and s.k: s.k-=1
    def handle_data(s,d):
        if not s.k: s.o.append(re.sub(r'\s+',' ',d))
b=open(sys.argv[1],'rb').read()
m=re.search(rb'charset=["\']?([\w-]+)',b[:3000])
try: t=b.decode((m.group(1).decode() if m else 'utf8'),'replace')
except LookupError: t=b.decode('utf8','replace')
p=P(); p.feed(t); x=''.join(p.o); print(re.sub(r'\n\s*\n+','\n',x))
