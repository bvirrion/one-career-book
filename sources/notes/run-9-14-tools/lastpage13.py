"""Pages with little text: lastpage13.py <pdf> [maxlines]  (last pages of chapters with only a few lines)"""
import subprocess,sys,re
t=subprocess.run(['pdftotext','-layout',sys.argv[1],'-'],capture_output=True,text=True).stdout.split('\f')
m=int(sys.argv[2]) if len(sys.argv)>2 else 9
for i,p in enumerate(t,1):
    l=[x for x in p.split('\n') if x.strip()]
    if i>20 and len(l)<=m and not re.search(r'^\s*Part ',p,re.M): print(i,len(l),' | '.join(x.strip()[:60] for x in l[:6]))
