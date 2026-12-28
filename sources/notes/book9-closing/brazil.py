"""Brazil: the career map of a job portal (pay stated in CVs, by title: beginner, median, experienced). Done once."""
import sys,csv,re,glob;sys.path.insert(0,'sources/notes/book9-closing')
import relabel as R
M={ # slug: page, title in English, pt title, lo, med, hi
'investment-operations-analyst':('analista-de-middle-office','middle-office analysts','analista de middle office',3400,4300,5400),
'it-auditor':('auditor-de-sistemas','systems auditors','auditor de sistemas',5000,7100,10000),
'external-auditor':('auditor-externo','external auditors','auditor externo',2500,3400,4800),
'internal-auditor':('auditor-interno','internal auditors','auditor interno',3000,4600,6800),
'accounts-clerk':('assistente-contabil','accounting assistants','assistente contábil',1700,2100,2600),
'payroll-administrator':('analista-de-folha-de-pagamento','payroll analysts','analista de folha de pagamento',2600,3200,4300),
'treasury-analyst':('analista-de-tesouraria','treasury analysts','analista de tesouraria',3300,4400,6000),
'management-accountant':('analista-de-controladoria','controlling analysts','analista de controladoria',3200,4500,6000),
'credit-controller':('analista-de-credito-e-cobranca','credit and collection analysts','analista de crédito e cobrança',1900,2900,4200),
'mortgage-underwriter':('analista-de-credito-imobiliario','home-loan analysts','analista de crédito imobiliário',1700,2300,3200),
'relationship-manager':('gerente-pessoa-juridica','bank managers for business customers','gerente pessoa jurídica',4900,5500,6600),
'personal-banker':('gerente-pessoa-fisica','bank managers for private customers','gerente pessoa física',3600,4200,4800),
'financial-planner':('planejador-financeiro','financial planners','planejador financeiro',2200,5800,8900),
'trade-finance-specialist':('analista-de-cambio','foreign-exchange analysts, who handle letters of credit','analista de câmbio',2700,3600,4700),
}
if __name__=='__main__':
  for s,(pg,en,pt,lo,me,hi) in M.items():
    P=R.prefix(s);key='VG-'+P.upper()
    R.src[key]=f'| {key} | VAGAS.com.br (Brazil), Mapa VAGAS de Carreiras, {pt} | https://www.vagas.com.br/mapa-de-carreiras/cargos/{pg} |'
    R.addrow(s,f'{P}:br-map',f'Brazil, {en} ({pt}), pay a month that people stated in their CVs on a career portal: beginner, small town or small firm below {lo:,}; national median {me:,}; experienced or large firm above {hi:,}',f'{lo}; {me}; {hi}','BRL a month',key)
    R.addrow(s,f'{P}:br-map-est',f'Estimate, Brazil, from {P}:br-map: midway between beginner and median after two to three years; the median, which is not given by years, at five',f'{(lo+me)/2:.0f}; {me}','BRL a month',key)
    p=f'data/pay/{s}.csv';T=list(csv.reader(open(p,encoding='utf8')));h=T[0]
    v={'0':(lo,'R',''),'2-3':(round((lo+me)/2),'E','midway between the beginners and the median of the career map'),'5':(me,'E','national median of the career map, which is not given by years'),'10':(hi,'R','')}
    for r in T[1:]:
        if r[0]!='br':continue
        a,k,m=v[r[1]]
        for c,x in dict(low=a,high=a,period='month',per_year=13,year=2026,kind=k,basis='base',ledger=f'{P}:br-map'+(f' {P}:br-map-est' if k=='E' else ''),method=m,note=(f'Pay that {en} stated in their CVs on a job portal: beginner, national median, experienced; 13 payments.' if r[1]=='0' else '')).items(): r[h.index(c)]=str(x)
    csv.writer(open(p,'w',encoding='utf8',newline=''),lineterminator='\n').writerows(T)
    # est rows no longer cited
    allt=''.join(open(f,encoding='utf8').read() for f in glob.glob('data/pay/*.csv'))+''.join(open(f,encoding='utf8').read() for f in glob.glob('sources/ledger/*.md'))
    lp=f'sources/ledger/{s}.md';L=open(lp,encoding='utf8').read().split('\n');tex=open(f'parts/book9/careers/{s}.tex',encoding='utf8').read();gone=[]
    for l in list(L):
        m=re.match(r'\| (%s:br-est[\w-]*) \|'%P,l)
        if m and len(re.findall(re.escape(m[1])+r'(?![\w-])',allt))==1: gone.append(m[1]);L.remove(l)
    open(lp,'w',encoding='utf8').write('\n'.join(L))
    if gone:
        for g in gone: tex=re.sub(r',? ?'+re.escape(g)+r'(?![\w-])',('' if '%s:br-map'%P in tex else f', {P}:br-map, {P}:br-map-est'),tex,1);tex=re.sub(r',? ?'+re.escape(g)+r'(?![\w-])','',tex)
        tex=tex.replace('ledger:,','ledger:'); open(f'parts/book9/careers/{s}.tex','w',encoding='utf8').write(tex)
    print(s,gone)
