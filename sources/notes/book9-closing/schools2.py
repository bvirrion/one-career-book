import re,glob
n=0
for f in glob.glob('parts/book9/careers/*.tex'):
    t=open(f,encoding='utf8').read();o=t
    t=re.sub(r'(& )(\d+\.\d+ of 14 \(202\d\))(?= \\\\)',r'\1last mark \2',t)
    t=re.sub(r'(& )(\d+) of ([\d,]+) (in (?:the national|its own) test)(?: \((202\d)\))?(?= \\\\)',lambda m:f"{m[1]}{m[2]} admitted of {m[3]} {m[4]}"+(f" ({m[5]})" if m[5] else ''),t)
    t=re.sub(r'& (217 of 2,885|156 of 2,849)(?: applications)? \(2025\)',lambda m:'& '+m[1].replace(' of ',' entered of ')+' applicants (2025)',t)
    t=t.replace('& 24 of 540 applicants (2025)','& 24 entered of 540 applicants (2025)')
    if t!=o: open(f,'w',encoding='utf8').write(t);n+=1
print(n)
