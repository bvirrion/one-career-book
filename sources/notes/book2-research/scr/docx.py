import sys,zipfile,re,html
z=zipfile.ZipFile(sys.argv[1]); n=z.namelist()
bad=[x for x in n if x.lower().endswith((".bin",".exe",".dll")) or "vba" in x.lower() or "activex" in x.lower()]
if bad: print("REFUSED",bad); sys.exit(1)
x=z.read("word/document.xml").decode()
x=re.sub(r"</w:p>","\n",x); x=re.sub(r"</w:tc>"," | ",x); print(html.unescape(re.sub(r"<[^>]+>","",x)))
