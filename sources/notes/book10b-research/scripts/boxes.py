"""boxes.py <file>: replace the measure box. Blocks '@slug [+extra ids]' then the text; {E} = number of estimated cells, {Ew} with 'cells'."""
import re,sys,csv
for b in re.split(r'^@',open(sys.argv[1]).read(),flags=re.M)[1:]:
    h,_,x=b.partition('\n'); h=h.split(); s=h[0]; extra=[i.lstrip('+') for i in h[1:]]
    R=[r for r in csv.DictReader(open('data/pay/%s.csv'%s))]; n=sum(r['kind']=='E' for r in R)
    ids=[]
    for i in extra+[i for r in R for i in r['ledger'].split()]:
        if '-est-' not in i and i not in ids: ids.append(i)
    x='PARA'.join(' '.join(q.split()) for q in x.strip().split('\n\n')).replace('{E} cells',str(n)+' cells')
    M={}
    for r in R:
        if r['kind']=='E': M.setdefault(r['cc'],{})[r['point']]=r['method']
    add=[]
    if 'halfway' in M.get('es',{}).get('5','') and 'step' in M['es']['5']: add.append('The Spanish cell at 5 years lies halfway between two steps of the guide.')
    k=[p for p in M.get('id',{}) if 'minimum wage of Jakarta' in M['id'][p]]
    if k==['0']: add.append('The Indonesian start is raised to the legal minimum in Jakarta.')
    elif k: add.append('The Indonesian figures up to 5 years are raised to the legal minimum in Jakarta.' if '5' in k else 'The first two Indonesian figures are raised to the legal minimum in Jakarta.')
    if any(w in m for c in M.values() for m in c.values() for w in('neighbouring','nearest title','general title','purchasing staff','digital marketing')): add.append('A row that belongs to a neighbouring job counts as an estimate too.')
    if add and '\\textbf{Estimates.}' in x: x+=' '+' '.join(add)
    x=x.replace('PARA','\n\n')
    p='parts/book10/careers/%s.tex'%s; T=open(p).read()
    T,k=re.subn(r'(\\begin\{measure\}[^\n]*\n).*?\\end\{measure\}',lambda m:m[1]+x+'\n% ledger: '+', '.join(ids)+'\n\\end{measure}',T,count=1,flags=re.S); assert k==1,s
    open(p,'w').write(T); print(s,n,len(x))
