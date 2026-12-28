# pay line of "At a glance": lowest and highest cell of the whole table (coordinator, 23 Dec 2026)
import re,csv,glob,sys,importlib.util
R='/home/bvirrion/repositories/one-course/one-career-book'
N={'fr':'France','nl':'Netherlands','es':'Spain','pt':'Portugal','br':'Brazil','in':'India','id':'Indonesia','sa':'Saudi Arabia','us':'United States','uk':'United Kingdom'}
HOLD=r'\b(fr-mp|in-mp|in-page|br-mp|es-lhh|fr-mpg|fr-mpa)'
only=sys.argv[2:]
for p in sorted(glob.glob('w/*.py')):
    s=p[2:-3]
    if s=='international-organisation-officer' or only and s not in only: continue
    sp=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    t=open(f'w/{s}.txt').read(); g=re.search(r'(?m)^!pay.*$',t).group(0)
    U={(r['cc'],r['point']):(float(r['usd_low']),float(r['usd_high'])) for r in csv.DictReader(open(f'{R}/figdata/out/{s}_usd.csv'))}
    ids=[];res=[];held=[]
    for y,i in(('0',0),('10',3)):
        c=[k for k in m.PAY if (k,y) in U]
        lo=min(c,key=lambda k:U[(k,y)][0]); hi=max(c,key=lambda k:U[(k,y)][1]); res+=[lo,hi]
        for k in(lo,hi):
            src=m.PAY[k][5][i][3]
            if re.search(HOLD,src): held.append((k,y,src))
            for x in src.split():
                if x not in ids: ids.append(x)
    f=lambda k,y:'{{%s%s%s}}'%(k,y,'r' if round(U[(k,y)][0])!=round(U[(k,y)][1]) else '')
    a,b,c,d=res; sen='senior post' in g
    n=f"!pay {'In the first senior post from' if sen else 'From'} {f(a,'0')} a year ({N[a]}) to {f(b,'0')} ({N[b]}){'; ten years later, from ' if sen else ' at the start; ten years on, from '}{f(c,'10')} ({N[c]}) to {f(d,'10')} ({N[d]}){', before allowances abroad.' if 'allowances abroad' in g else '.'} §{','.join(ids)}"
    if n!=g:
        print(s,'HELD' if held else '',held,'\n  ',n)
        if len(sys.argv)>1 and sys.argv[1]=='w' and not held: open(f'w/{s}.txt','w').write(t.replace(g,n))
