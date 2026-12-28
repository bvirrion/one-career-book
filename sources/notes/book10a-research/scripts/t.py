import sys,re,html
def txt(p):
    t=open(p,encoding='utf8',errors='replace').read()
    t=re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>',' ',t)
    t=re.sub(r'(?i)<(br|/p|/div|/li|/h\d|/tr|/section|/dd|/dt)[^>]*>','\n',t)
    t=re.sub(r'(?i)</t[dh]>',' | ',t)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t)
    t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t.strip()
if __name__=='__main__': print(txt(sys.argv[1]))
