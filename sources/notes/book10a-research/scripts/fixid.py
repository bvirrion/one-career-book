import csv,re
M=5729876
adm="KantorKu guide, office administrator, 1--2 years, raised to the minimum wage of Jakarta"
P={
'receptionist':('recept','id-kk-adm',[(M,M,'S',''),(M,6000000,'E',adm),(M,8000000,'E','the same guide, 3--5 years, raised'),(7000000,10000000,'E','the same guide, over 5 years')],'Minimum wage of Jakarta, 2026; then a pay guide for office administrators.'),
'data-entry-clerk':('datacle','id-kk-adm',[(M,M,'S',''),(M,6000000,'E',adm),(M,8000000,'E','the same guide, 3--5 years, raised'),(7000000,10000000,'E','the same guide, over 5 years')],'Minimum wage of Jakarta, 2026; then a pay guide for office administrators.'),
'administrative-assistant':('admiass','id-kk-adm',[(M,M,'S',''),(M,6000000,'E',adm),(M,8000000,'E','the same guide, 3--5 years, raised'),(7000000,10000000,'G','')],'Minimum wage of Jakarta, 2026; then a pay guide for office administrators.'),
'medical-secretary':('medisec','id-kk-sec',[(M,M,'S',''),(M,8000000,'E','KantorKu guide, secretary, 2--5 years, raised to the minimum wage of Jakarta'),(M,8000000,'E','same method'),(8000000,12000000,'G','')],'Minimum wage of Jakarta, 2026; then a pay guide for secretaries of all kinds.'),
'customer-service-representative':('custrep','id-kk-cs',[(M,M,'S',''),(M,6000000,'E','KantorKu guide, junior, raised to the minimum wage of Jakarta'),(M,8000000,'E','the same guide, middle level, raised'),(7000000,10000000,'E','the same guide, senior level')],'Minimum wage of Jakarta, 2026; then a pay guide by level.'),
'executive-assistant':('execass','id-kk-sec',[(M,8000000,'E','KantorKu guide, secretary, 2--5 years, raised to the minimum wage of Jakarta'),(8000000,12000000,'G',''),(8000000,12000000,'G',''),(8000000,12000000,'G','')],'Pay guide of 2026: secretary, then executive secretary with over 5 years of secretarial work.')}
for slug,(pf,kk,cells,note) in P.items():
    f=f'data/pay/{slug}.csv'; rows=list(csv.reader(open(f))); h=rows[0]; ix={k:i for i,k in enumerate(h)}
    n=0
    for r in rows:
        if r and r[0]=='id':
            lo,hi,k,m=cells[n]; r[2]=str(lo); r[3]=str(hi)
            r[ix['kind']]=k; r[-1]=m; r[-2]=note if n==0 else ''; r[-3]=f'{pf}:id-est minw:id-ump bizapay:{kk}'; n+=1
    assert n==4,slug
    csv.writer(open(f,'w',newline=''),lineterminator='\n').writerows(rows)
    l=f'sources/ledger/{slug}.md'; s=open(l).read()
    v='; '.join(f'{a}' if a==b else f'{a}--{b}' for a,b,_,_ in cells)
    new=f'| {pf}:id-est | Estimate, Indonesia: the guide of bizapay:{kk}, placed by years or level, nothing below the minimum wage of Jakarta (minw:id-ump, 5,729,876) | {v} | IDR a month | B10-SHARED | 2026-12-23 |'
    s,c=re.subn(r'\| '+pf+r':id-est \|.*',lambda _:new,s); assert c==1,slug
    open(l,'w').write(s)
def t(slug,a,b):
    p=f'parts/book10/careers/{slug}.tex'; s=open(p).read(); assert a in s,(slug,a); open(p,'w').write(s.replace(a,b,1))
t('receptionist','Indonesia and Saudi Arabia are estimates.','Indonesia follows a pay guide for office administrators, from the minimum wage of Jakarta; Saudi Arabia is an estimate.')
t('data-entry-clerk','Indonesia and Saudi Arabia are estimates.','Indonesia follows a pay guide for office administrators, Saudi Arabia is an estimate.')
t('administrative-assistant','Indonesia the minimum wage of Jakarta.','Indonesia a pay guide of 2026.')
t('medical-secretary','Indonesia the minimum wage of Jakarta.','Indonesia a pay guide for secretaries.')
t('customer-service-representative','Indonesia and Saudi Arabia start from the lowest pay and add yearly steps.','Indonesia follows a pay guide by level, and Saudi Arabia starts from the lowest pay and adds yearly steps.')
t('executive-assistant','Indonesia the minimum wage.','Indonesia a pay guide.')
