import sys,subprocess,re
from collections import defaultdict
pdf=sys.argv[1]; pg=sys.argv[2]
o=subprocess.run(['pdftotext','-bbox','-f',pg,'-l',pg,pdf,'-'],capture_output=True,text=True).stdout
w=[(float(a),float(b),float(c),float(d),t) for a,b,c,d,t in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<',o)]
am=[x for x in w if re.match(r'^[\d.,€-]+$',x[4])]
for x in sorted(am): print('%.0f %.0f-%.0f %s'%(x[0],x[1],x[3],x[4]),end=' | ')
print()
rows=defaultdict(list)
for x in w: rows[round((x[1]+x[3])/2/4)].append((round((x[0]+x[2])/2),x[4]))
for k in sorted(rows):
    s=' '.join('%s@%d'%(t,a) for a,t in sorted(rows[k]))
    if re.search('grafis|cenog|visuais|plataf|multim|Técn|ilumin',s): print(s)
