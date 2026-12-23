import re,csv,io
G={5:(35856,38320,39552,42016,44480),8:(42209,45001,46397,49189,51981),11:(49841,53051,54656,57866,61076)}
C={'cook':(11,'cook'),'kitchen-porter':(5,'food service worker 1'),'barber':(8,'barber'),'beautician':(8,'beautician'),'lifeguard':(5,'lifeguard')}
for s,(g,t) in C.items():
    p=f'data/pay/{s}.csv'; L=open(p).read().split('\n'); a,b,c,d,e=G[g]; out=[]
    for l in L:
        if l.startswith('us,'):
            pt=l.split(',')[1]; lo,hi={'0':(a,a),'2-3':(b,c),'5':(d,d),'10':(e,e)}[pt]
            note=f'"New York State, {t}, grade {g} of the state\'s schedule, from April 2026: a public employer, whose pay lies above the national median given in the text."' if pt=='0' else ''
            out.append(f'us,{pt},{lo},{hi},year,,2026,S,base,nyst:scale nyst:grades,{note},')
        else: out.append(l)
    open(p,'w').write('\n'.join(out))
