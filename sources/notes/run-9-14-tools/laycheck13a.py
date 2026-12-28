import re,subprocess
P=subprocess.run(['pdftotext','-layout','build/book13a/one_career_book_13_a.pdf','-'],capture_output=True,text=True).stdout.split('\f'); print(len(P)-1,'pages')
for i,p in enumerate(P,1):
    b=[l for l in p.split('\n') if l.strip()]
    if re.search('How it is measured',p) and not re.search(r'are\s+estimates|is\s+an\s+estimate',p): print('split box',i,b[0].strip()[:60])
    if len(b)<14 and i>25: print('short',i,len(b),' / '.join(x.strip()[:40] for x in b[:3]))
