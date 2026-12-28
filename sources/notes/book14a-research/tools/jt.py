"""jt.py <html>: text of the JSON that a page carries in its own attributes (werkenbijdefensie.nl)"""
import sys,re,html
b=html.unescape(open(sys.argv[1],encoding='utf8',errors='replace').read())
b=b.encode().decode('utf8')
o=[]
for m in re.finditer(r'"((?:[^"\\]|\\.){12,})"',b):
    s=m[1]
    try: s=s.encode('latin1','backslashreplace').decode('unicode_escape')
    except Exception: pass
    s=html.unescape(re.sub(r'<[^>]+>',' ',s)); s=re.sub(r'\s+',' ',s).strip()
    if len(s)>25 and ' ' in s and not re.search(r'https?://|[{};]|class=|\.css',s) and s not in o: o.append(s)
print('\n'.join(o))
