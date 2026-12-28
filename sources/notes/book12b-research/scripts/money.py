import re,sys
P='/tmp/claude-1000/s/970553487341/scratchpad/book12b/pages/'
rx=re.compile(r'[£€$₹]|R\$|\bRs|INR|Rp ?\d|SAR|ريال|[Ss]chaal|salary|Salary|salaris|years.? (of )?exper|jaar ervaring|rémun|Rémun|brut|remunera|hours|uur per week',re.I)
for n in sys.argv[1].split():
    print('==',n); s=set(); k=0
    for l in open(P+n+'.txt',errors='ignore'):
        for m in rx.finditer(l):
            t=l[max(0,m.start()-110):m.end()+150].strip()
            if t[:60] in s: continue
            s.add(t[:60]); print('  ',t); k+=1; break
        if k>14: break
