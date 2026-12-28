import re,csv,glob,sys,importlib.util
sys.path.insert(0,'w'); R='/home/bvirrion/repositories/one-course/one-career-book'
N={'fr':'France','nl':'Netherlands','es':'Spain','pt':'Portugal','br':'Brazil','in':'India','id':'Indonesia','sa':'Saudi Arabia','us':'United States','uk':'United Kingdom'}
for p in sorted(glob.glob('w/*.py')):
    s=p[2:-3]; sp=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    t=open(f'w/{s}.txt').read(); g=re.search(r'(?m)^!pay.*$',t).group(0)
    used=re.findall(r'\{\{([a-z]{2})(0|10)[a-z]?\}\}',g)
    U={(r['cc'],r['point']):(float(r['usd_low']),float(r['usd_high'])) for r in csv.DictReader(open(f'{R}/figdata/out/{s}_usd.csv'))}
    ids=[]; res=[]; ok=True
    for y,i in(('0',0),('10',3)):
        c=[k for k in m.PAY if m.PAY[k][5][i][0]!='E' and not re.search(r'\b(fr-mp|in-mp|in-page|br-mp|es-lhh)',m.PAY[k][5][i][3])]; 
        if len(c)<2: ok=False; continue
        mid=lambda k:sum(U[(k,y)])/2
        lo,hi=min(c,key=mid),max(c,key=mid); res+= [lo,hi]
        for k in(lo,hi):
            for x in m.PAY[k][5][i][3].split():
                if x not in ids: ids.append(x)
    if not ok: print('SKIP',s,g); continue
    f=lambda k,y:'{{%s%s%s}}'%(k,y,'r' if len(set(U[(k,y)]))>1 and round(U[(k,y)][0])!=round(U[(k,y)][1]) else '')
    a,b,c,d=res
    j='(United States)'
    start='In the first senior post from' if 'senior post' in g else 'From'
    mid2='; ten years later, from ' if 'senior post' in g else ' at the start; ten years on, from '
    tail=', before allowances abroad.' if 'allowances abroad' in g else '.'
    n=f"!pay {start} {f(a,'0')} a year ({N[a]}) to {f(b,'0')} ({N[b]}){mid2}{f(c,'10')} ({N[c]}) to {f(d,'10')} ({N[d]}){tail} §{','.join(ids)}"
    if any(m.PAY[c][5][0 if y=='0' else 3][0]=='E' for c,y in used) or [(a,'0'),(b,'0'),(c,'10'),(d,'10')]!=used:
        if len(sys.argv)>1: open(f'w/{s}.txt','w').write(t.replace(g,n))
        print(s,'\n   OLD',g[:170],'\n   NEW',n)
