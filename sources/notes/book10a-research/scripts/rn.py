import sys,re
t=open(sys.argv[1]).read(); n=int(sys.argv[2]) if len(sys.argv)>2 else 500; m=int(sys.argv[3]) if len(sys.argv)>3 else 5000
L=[l.strip(' |') for l in t.split('\n')]; L=[l for l in L if l]
def idx(p,a=0): return next((k for k in range(a,len(L)) if re.search(p,L[k])),-1)
i=idx(r'^Objectifs et contexte'); 
print('TITLE',next((l for l in L if re.search(r'RNCP\s?\d',l)),'')[:200],'|',next((l for l in L[idx('Nomenclature'):][:4] if 'Niveau' in l),''))
e=idx(r'^Base légale',i); print('\n'.join(l[:n] for l in L[i:e])[:m])
s=re.search(r'Taux d.insertion dans le métier visé à 2 ans.*?Lien internet',t,re.S)
if s: print('STATS certifiés; vae; insertion 6m; métier visé 6m; 2 ans:',re.sub(r'[\s|]+',' ',s[0])[55:500])
