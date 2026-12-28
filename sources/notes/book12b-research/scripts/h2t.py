import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg'): s.k+=1
        if t in('p','li','h1','h2','h3','h4','tr','div','br','dt','dd','section'): s.o.append('\n')
        if t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg') and s.k: s.k-=1
    def handle_data(s,d):
        if not s.k: s.o.append(d)
b=open(sys.argv[1],'rb').read()
try: t=b.decode('utf-8')
except: t=b.decode('latin-1')
p=P(); p.feed(t)
print('\n'.join(l for l in (re.sub(r'\s+',' ',x).strip() for x in ''.join(p.o).split('\n')) if l))
