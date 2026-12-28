import sys,re
L=[l.strip(' |\t') for l in open(sys.argv[1]).read().split('\n')]; L=[l for l in L if l]
def show(a,b,n):
    i=next((k for k in range(len(L)) if re.search(a,L[k],re.I)),-1)
    if i<0: print('none',a); return
    e=next((k for k in range(i+1,len(L)) if re.search(b,L[k],re.I)),i+n); print('>>',' / '.join(L[i:min(e,i+n)])[:1700])
print(next((l for l in L if 'RNCP' in l),''))
show(r"^Secteurs? d.activit",r"^Code\(s\) ROME|^Références jurid",30)
show(r"^Type d.emplois",r"^Code\(s\) ROME",30)
show(r"prérequis à l.entrée",r"^Voies|^Validité",14)
show(r"métier visé à 2 ans",r"^Liste des org|^Lien internet",40)
