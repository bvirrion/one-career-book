import sys,subprocess,re
pdf,pg=sys.argv[1:3]; cols=[float(x) for x in sys.argv[3:]]
o=subprocess.run(['pdftotext','-bbox','-f',pg,'-l',pg,pdf,'-'],capture_output=True,text=True).stdout
w=[((float(a)+float(c))/2,(float(b)+float(d))/2,t) for a,b,c,d,t in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<',o)]
val=[(y,''.join(t for x,yy,t in sorted(w) if 184<x<210 and abs(yy-y)<3)) for x,y,t in w if 184<x<206 and re.search(r'\d',t)]
for c in cols:
    s=sorted([(t,y) for x,y,t in w if abs(x-c)<4 and re.match(r'^\d[ABC]$',t)])
    print(c,[(t,min(val,key=lambda v:abs(v[0]-y))[1]) for t,y in s])
