import sys,re,html
s=open(sys.argv[1],errors='replace').read()
s=re.sub(r'(?is)<(script|style|svg|noscript)[^>]*>.*?</\1>',' ',s)
s=re.sub(r'(?i)</t[dh]>',' | ',s); s=re.sub(r'(?i)<(br|/p|/tr|/li|/h\d|/div)[^>]*>','\n',s)
s=html.unescape(re.sub(r'<[^>]+>',' ',s)); s=re.sub(r'[ \t\xa0\r]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
print(s)
