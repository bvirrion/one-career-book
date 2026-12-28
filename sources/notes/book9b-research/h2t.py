import sys,re,html
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t=re.sub(r'(?is)<(script|style|noscript|svg|head)\b.*?</\1>',' ',t)
t=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div|/dt|/dd|/section)[^>]*>','\n',t); t=re.sub(r'(?i)</t[dh]>',' | ',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'[ \t\xa0]+',' ',t); print(re.sub(r'(\s*\n\s*)+','\n',t).strip())
