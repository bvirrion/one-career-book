import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in('script','style','svg','noscript','nav','footer'): s.k+=1
        if t in('p','div','li','tr','h1','h2','h3','h4','br','section','dt','dd'): s.o.append('\n')
        if t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style','svg','noscript','nav','footer') and s.k: s.k-=1
    def handle_data(s,d):
        if not s.k: s.o.append(d)
b=open(sys.argv[1],'rb').read()
try: t=b.decode('utf-8')
except: t=b.decode('latin-1')
p=P(); p.feed(t); x=''.join(p.o); x=re.sub(r'[ \t\xa0]+',' ',x); print('\n'.join(l.strip() for l in x.split('\n') if l.strip()))
