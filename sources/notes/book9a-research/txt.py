# text of a saved html page: python3 -I txt.py file
import re,sys,html
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>',' ',t)
t=re.sub(r'(?i)</t[dh]>',' | ',t)
t=re.sub(r'(?i)<(br|/p|/div|/li|/tr|/h\d|/dd|/dt)[^>]*>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t))
print('\n'.join(l for l in (re.sub(r'\s+',' ',x).strip() for x in t.split('\n')) if l))
