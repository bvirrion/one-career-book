import sys,html.parser,re
class P(html.parser.HTMLParser):
    def __init__(s):
        super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg'): s.k+=1
        elif t in('p','div','li','tr','br','h1','h2','h3','h4','h5','table','section','dt','dd','option'): s.o.append('\n')
        elif t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg'): s.k=max(0,s.k-1)
    def handle_data(s,d):
        if not s.k: s.o.append(d)
b=open(sys.argv[1],'rb').read()
try: t=b.decode('utf-8')
except: t=b.decode('latin-1')
p=P(); p.feed(t); x=''.join(p.o)
x=re.sub(r'[ \t\r\xa0]+',' ',x); x=re.sub(r'\n\s*\n+','\n',x); print(x)
