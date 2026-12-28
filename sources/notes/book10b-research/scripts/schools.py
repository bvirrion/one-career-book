import re
S=open('sources/notes/book10b-research/scripts/slugs.txt').read().split()
K={'Lisb 168.6':r'168\.6','137 pl':r'\b137\b','UC3M bus':r'11\.566|11\.6\b','UC3M econ':r'11\.508','UI man':r'2,782','UI comm':r'\b460\b|niaga','HEC':r'\b415\b','SKEMA':'SKEMA','emlyon':'emlyon','Kozh':'Kozhikode','Ahm':'Ahmedabad','136 cr':r'136 credit','sem5':r'semester 5|five semesters','LSE':r'2,885|\b217\b','TSE':'4,491','Fermat':'Fermat','Carcouet':'Carcou','Bron':r'\bBron\b','St-Naz':'Saint-Nazaire','Chev':'Chevilly','Cannes':'Cannes','ComEc':'Commercial Economics','HvA24':'24 a week','apprent14':r'14,?000'}
for k,r in K.items():
    o=[]
    for s in S:
        n=[i+1 for i,l in enumerate(open('parts/book10/careers/%s.tex'%s).read().split('\n')) if re.search(r,l.split('% ledger')[0])]
        if n: o.append('%s:%s'%(s,','.join(map(str,n))))
    print(k,len(o),' '.join(o))
