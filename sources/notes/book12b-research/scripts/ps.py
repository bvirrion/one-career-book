import sys,re
for n in sys.argv[1:]:
    t=open(f'pages/ps-{n}.txt').read().split('\n')
    def bef(p):
        for i,l in enumerate(t):
            if p in l: return t[i-1]
    pl=[(t[i-1],l) for i,l in enumerate(t) if re.search(r'^places?\b',l)][:2]
    print(n,t[0][18:110],'| places',pl,'| applied',bef('ont postulé à cette'),'| offers',bef('ont pu recevoir'),'| joined',bef("ont choisi d'intégrer"))
