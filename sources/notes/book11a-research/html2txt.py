import sys,re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg','nav','footer','form'): s.k+=1
        elif t in('p','div','li','h1','h2','h3','h4','tr','br','section','dt','dd','table'): s.o.append('\n')
        elif t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg','nav','footer','form'): s.k=max(0,s.k-1)
    def handle_data(s,d):
        if not s.k: s.o.append(d)
b=open(sys.argv[1],'rb').read()
m=re.search(rb'charset=["\']?([\w-]+)',b[:3000]); 
try: t=b.decode(m.group(1).decode() if m else 'utf8','replace')
except LookupError: t=b.decode('utf8','replace')
p=P(); p.feed(t); x=''.join(p.o); x=re.sub(r'[ \t\xa0]+',' ',x); x=re.sub(r'\s*\n\s*','\n',x); print(x)
