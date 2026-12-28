"""Ruling of 2026-12-23, 19:20: medians not published by experience and placed at 5 years by us are E, not O. Own careers of half 10B only."""
import csv,re,io
C='sales-representative account-manager business-development-manager sales-manager e-commerce-manager retail-buyer fashion-merchandiser franchise-owner inside-sales-representative key-account-manager pre-sales-consultant medical-sales-representative'.split()
for s in C:
    p=f'data/pay/{s}.csv'; rows=list(csv.reader(open(p,encoding='utf8'))); lp=f'sources/ledger/{s}.md'; led=open(lp,encoding='utf8').read().rstrip('\n')
    pre=re.search(r'prefix `(\w+)`',led)[1]; add=[]
    for r in rows[1:]:
        if r[7]=='O' and 'place-own' in r[9]:
            r[7]='E'; r[11]='official national median, placed at 5 years'; eid=f'{pre}:{r[0]}-est-{r[1]}'
            if eid+' ' in led: print('exists',eid); continue
            src=next(x for x in r[9].split() if x.startswith('bizbpay:') and 'place' not in x)
            row=[l for l in open('sources/ledger/study-10b-pay.md',encoding='utf8') if l.startswith('| '+src+' |')][0].split('|')
            add.append(f"| {eid} | Estimate, {r[0].upper()}, {r[1]} years: official national median, placed at 5 years; from {r[9]} | {r[2]} | per {r[4]} | {row[5].strip()} | 2026-12-23 |")
            r[9]=eid+' '+r[9]
    f=io.StringIO(); csv.writer(f,lineterminator='\n').writerows(rows); open(p,'w',encoding='utf8').write(f.getvalue())
    if add: open(lp,'w',encoding='utf8').write(led+'\n'+'\n'.join(add)+'\n')
    print(s,len(add))
