import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg'): s.k+=1
        if t in('p','div','li','tr','br','h1','h2','h3','h4','section','dt','dd'): s.o.append('\n')
        if t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg') and s.k: s.k-=1
    def handle_data(s,d):
        if not s.k: s.o.append(d)
b=open(sys.argv[1],'rb').read(); m=re.search(rb'charset=["\']?([\w-]+)',b[:3000])
try: x=b.decode(m[1].decode() if m else 'utf-8')
except Exception: x=b.decode('utf-8','replace') if not m else b.decode('latin-1')
p=P(); p.feed(x); t=''.join(p.o); t=re.sub(r'[ \t\r\xa0]+',' ',t); t=re.sub(r'\n[ \n|]*\n','\n',t); print(t)
