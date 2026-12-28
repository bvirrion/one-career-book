#!/usr/bin/env python3
"""mkled.py <facts file>: compact facts -> ledger, pay CSV, people file, AI prompt.
H slug | prefix | Title | no | shared rows line
S key | title | url          source
R id | quantity | value | unit | key     (id without prefix)
P cc | point | low | high | period | per_year | year | kind | basis | ids (own ids start with ':') | note | method   (E cells: own est id added)
O O C E A N | maths mean sd | verbal mean sd
I stem | prompt"""
import sys,csv,io,os
D='2026-12-23'; S=[];R=[];P=[];slug=''
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip(): continue
    k,f=l[0],[x.strip() for x in l[2:].split(' | ')]
    if k=='H': slug,pre,title,no,sh=f
    elif k=='S': S.append(f"| {f[0]} | {f[1]} | {f[2]} |")
    elif k=='R': assert len(f)==5,l[:90]; R.append(f"| {pre}:{f[0]} | {f[1]} | {f[2]} | {f[3]} | {f[4]} | {D} |")
    elif k=='P':
        f=[x.strip() for x in l[2:].split('|')]; f+=['']*(12-len(f)); ids=[(pre+x if x[0]==':' else x) for x in f[9].split()]
        if f[7]=='E': ids.insert(0,f"{pre}:{f[0]}-est-{f[1]}")
        P.append([f[0],f[1],f[2],f[3] or f[2],f[4],f[5],f[6],f[7],f[8],' '.join(ids),f[10],f[11]])
    elif k=='O': ppl=f
    elif k=='I': open(f'images/book12/ai/batch_{slug}.txt','w',encoding='utf-8').write(f"{slug}-{f[0]} | 3:2\n{f[1]}\nLandscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo or brand.\n")
    else: sys.exit('bad '+l[:60])
name=title[0].lower()+title[1:]
open(f'sources/ledger/{slug}.md','w',encoding='utf-8').write(f"# Ledger --- {name} (prefix `{pre}`), Book 12 half A no. {no}, written {D}\n\nShared rows: {sh}.\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n"+'\n'.join(S)+"\n\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n"+'\n'.join(R)+'\n')
with open(f'data/pay/{slug}.csv','w',encoding='utf-8',newline='') as h:
    w=csv.writer(h,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')); w.writerows(P)
b,r=ppl[2].split(),ppl[3].split(); q=lambda x:f"{max(0,x-18)}/{min(100,x+18)}/{x}"
open(f'parts/book12/people/{slug}.tex','w',encoding='utf-8').write(f"""% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {ppl[4]}
\\section{{Who does this job}}

\\omBigFiveChart{{{ppl[0]}}}{{{', '.join(q(int(x)) for x in b)}}}

\\omReasoningChart{{{ppl[0]}}}{{{ppl[1]}}}{{{r[0]}}}{{{r[1]}}}{{{r[2]}}}{{{r[3]}}}
""")
print(slug,len(S),'sources',len(R),'rows',len(P),'cells',sum(p[7]=='E' for p in P),'E')
