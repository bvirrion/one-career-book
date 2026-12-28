import sys,zipfile,re,html
z=zipfile.ZipFile(sys.argv[1]);x=z.read('word/document.xml').decode('utf8')
x=re.sub(r'</w:p>','\n',x);print(html.unescape(re.sub(r'<[^>]+>','',x)))
