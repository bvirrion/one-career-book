import re,sys,glob
for f in sorted(glob.glob('../dl/ps2*/page.txt')):
    t=open(f).read(); t=re.sub(r'[\xa0\u202f]',' ',t)
    h=re.search(r'Fiche formation - (.*?) - Parcoursup',t,re.S)
    g=lambda p:(re.search(p,t,re.S) or [None,'?'])[1]
    print(f.split('/')[2],'|',(h.group(1) if h else '?')[:150].replace('\n',' '),'| cand',g(r'([\d ]+)\s*candidats ont postulé'),'| ranked',g(r'a classé\s*([\d ]+)'),'| offers',g(r'([\d ]+)\s*candidats ont pu recevoir'),'| in',g(r'([\d ]+)\s*candidats ont choisi'),'| places',g(r'([\d ]+)\s*places? offertes'))
