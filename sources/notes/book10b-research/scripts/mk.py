#!/usr/bin/env python3
"""mk.py <spec.py> : builds tex, people, prompt, pay CSV and ledger of one career of Book 10B from its spec.
In texts: 55%% stays literal: write 55%; €123, $123, £123 become \\eur{} \\usd{} \\gbp{}; BRL{..} \\brl{..}. Ids: 'x' = own prefix, 'b:' bizbpay, 's:' bizbsch, 'r:' bizbrt.
"""
import sys,re,os
R='/home/bvirrion/repositories/one-course/one-career-book/'; D='2026-12-23'
NAMES=dict(fr='FR',nl='NL',es='ES',pt='PT',br='BR',sa='SA',us='US',uk='UK'); NAMES['in']='IN'; NAMES['id']='ID'
G={}; 
def ids(s):
    out=[]
    for i in s.split():
        i=i.strip(',')
        if ':' not in i: i=G['pre']+':'+i
        else:
            a,b=i.split(':',1); i={'b':'bizbpay','s':'bizbsch','r':'bizbrt'}.get(a,a)+':'+b
        if i not in out: out.append(i)
    return out
def L(s): return '% ledger: '+', '.join(ids(s))
def T(t):
    t=re.sub(r'(?<!\\)€(\d+)',r'\\eur{\1}',t); t=re.sub(r'\$(\d+)',r'\\usd{\1}',t); t=re.sub(r'£(\d+)',r'\\gbp{\1}',t); t=re.sub(r'BRL ?(\d+)',r'\\brl{\1}',t)
    t=re.sub(r'(?<!\\)%',r'\\,\\%',t); t=re.sub(r'(?<!\\)&(?!\\)',r'\\&',t)
    t=re.sub(r'“([^”]*)”',r"``\1''",t); t=t.replace('–','--').replace('’',"'")
    return t
class Spec: pass
def paras(ps):
    o=[]
    for p in ps:
        if len(p)==2: o.append(T(p[0])+' '+L(p[1]))
        else: o.append('\\paragraph{'+T(p[0])+'} '+T(p[1])+' '+L(p[2]))
    return '\n\n'.join(o)
def bul(bs,nosep=True):
    return '\\begin{itemize}'+('[nosep]' if nosep else '')+'\n'+'\n'.join('\\item \\textbf{'+T(a)+'} '+T(b)+' '+L(c) for a,b,c in bs)+'\n\\end{itemize}'
def routes(cols,idl,cap):
    n=len(cols); dx=10.5/(n-1); w=min(2.6,dx-0.75); o=[];e=[]; pos={}
    for c,bx in enumerate(cols):
        ys=[-0.9] if len(bx)==1 else [0,-1.8] if len(bx)==2 else [0.6,-0.9,-2.4]
        for k,(t,y) in enumerate(zip(bx,ys)):
            pos[c,k]=y; o.append(f"\\node[box] (n{c}{k}) at ({c*dx:.2f},{y}) {{{T(t)}}};")
    for c in range(n-1):
        for i in range(len(cols[c])):
            for j in range(len(cols[c+1])):
                if len(cols[c])==len(cols[c+1]) and len(cols[c])>1 and i!=j: continue
                a,b=f'n{c}{i}',f'n{c+1}{j}'
                op='--' if pos[c,i]==pos[c+1,j] else ('|-' if len(cols[c])==1 else '-|')
                e.append(f"\\draw[->, omCard] ({a}) {op} ({b});")
    return ("\\begin{omfigure}\n\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,\n"
     f"    text width={w:.2f}cm, minimum height=1.15cm}}, >=Stealth]\n"+'\n'.join(o)+'\n'+'\n'.join(e)+"\n\\end{tikzpicture}"+L(idl)+"\n\\par\\smallskip{\\small "+T(cap)+"}\n\\end{omfigure}")
def moves(main,lat,idl,cap,src=0):
    """src: index of the box the side moves start from (the career itself)"""
    o=[];m=len(main);dx=4 if m==4 else 12/(m-1); w=2.6
    xs=[k*dx for k in range(m)]
    for k,t in enumerate(main): o.append(f"\\node[role] (m{k}) at ({xs[k]:g},0) {{{T(t)}}};")
    n=len(lat); lx=[k*12/(n-1) for k in range(n)] if n>1 else [0]
    for k,t in enumerate(lat): o.append(f"\\node[lat] (l{k}) at ({lx[k]:g},-2.8) {{{T(t)}}};")
    for k in range(m-1): o.append(f"\\draw[->, omCard] (m{k}) -- (m{k+1});")
    if n:
        X=xs[src]
        o.append(f"\\draw[omCard, dashed] (m{src}.south) -- ({X:g},-1.6);\n\\draw[omCard, dashed] ({min(X,lx[0]):g},-1.6) -- ({max(X,lx[-1]):g},-1.6);")
        for k in range(n): o.append(f"\\draw[->, omCard, dashed] ({lx[k]:g},-1.6) -- (l{k}.north);")
    return ("\\begin{omfigure}\n\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,\n    align=center, text width=2.6cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]\n"
      +'\n'.join(o)+"\n\\end{tikzpicture}"+L(idl)+"\n\\par\\smallskip{\\small "+T(cap)+"}\n\\end{omfigure}")
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); CN['in']='India'
ORD='fr nl es pt br in id sa us uk'.split(); PT=['0','2-3','5','10']
def build(s):
    G['pre']=s['prefix']; slug=s['slug']; pre=s['prefix']
    # shared sources
    shared={}
    for fn in os.listdir(R+'sources/ledger'):
        if fn.startswith('study-10') or fn.startswith('study-minimum') :
            for l in open(R+'sources/ledger/'+fn,encoding='utf8'):
                m=re.match(r'\| ([A-Z0-9][A-Za-z0-9-]+) \| .* \| (http|data/)',l)
                if m: shared.setdefault(m.group(1),l.rstrip('\n'))
    est=[]; csvr=['cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method']; used=set()
    for cc in ORD:
        c=s['pay'][cc]; period,per,yr,basis,led,note,srckey=c['h']; first=True
        for p,cell in zip(PT,c['c']):
            lo,hi,k=cell[:3]; meth=cell[3] if len(cell)>3 else ''; li=ids(cell[4] if len(cell)>4 else led)
            q=lambda x: '"'+x.replace('"',"''")+'"' if ',' in x else x
            fmt=lambda x: ('%g'%x if isinstance(x,float) else str(x))
            if k=='E':
                eid=f'{pre}:{cc}-est-{p}'; assert meth,(cc,p)
                v=fmt(lo) if lo==hi else fmt(lo)+'--'+fmt(hi)
                est.append(f"| {eid} | Estimate, {NAMES[cc]}, {p} years: {meth.replace(chr(92),'')}; from {' '.join(li)} | {v} | per {period} | {cell[5] if len(cell)>5 else srckey} | {D} |"); used.add(cell[5] if len(cell)>5 else srckey)
                li=[eid]+li
            csvr.append(','.join([cc,p,fmt(lo),fmt(hi),period,str(per),str(yr),k,basis,' '.join(li),q(note if first else ''),q(meth if k=='E' else '')])); first=False
    open(R+f'data/pay/{slug}.csv','w',encoding='utf8').write('\n'.join(csvr)+'\n')
    led=[f"# Ledger --- {slug} (prefix `{pre}`), Book 10, written {D}\n",f"Facts printed in `parts/book10/careers/{slug}.tex`. Shared rows: `bizbpay` (study-10b-pay.md), `bizbsch` (study-10b-schools.md), `bizbrt` (study-10b-routes.md) and the ledgers named by their prefix. Pages read on {D}.\n","## Sources\n","| key | source | URL |","|---|---|---|"]
    for k,(t,u) in s['src'].items(): led.append(f'| {k} | {t} | {u} |')
    for r in s['rows']: used.add(r[4])
    for k in sorted(used):
        if k not in s['src']: led.append(shared[k])
    led+=['','## Rows\n','| id | claim | value | unit | source | accessed |','|---|---|---|---|---|---|']
    for r in s['rows']:
        assert len(r)==5,r; led.append(f"| {pre}:{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {D} |")
    led+=est; open(R+f'sources/ledger/{slug}.md','w',encoding='utf8').write('\n'.join(led)+'\n')
    import subprocess,csv as _c
    pr=subprocess.run(['python3','tools/pay_table.py',slug],cwd=R,capture_output=True,text=True); print(pr.stdout[-300:],pr.stderr[-500:])
    U={}
    for r in _c.DictReader(open(R+f'figdata/out/{slug}_usd.csv')): U[r['cc'],r['point']]=(float(r['usd_low']),float(r['usd_high']))
    LED={(r['cc'],r['point']):r['ledger'] for r in _c.DictReader(open(R+f'data/pay/{slug}.csv'))}
    def paysent():
        o=[];li=[]
        for p in('0','10'):
            m={c:sum(U[c,p])/2 for c in ORD if (c,p) in U}; a=min(m,key=m.get); b=max(m,key=m.get); r=lambda c:int(round(m[c]/10.)*10)
            q={'us':'US','uk':'UK'}
            o.append((r(a),q.get(a,CN[a]),r(b),q.get(b,CN[b]))); li+=[LED[a,p],LED[b,p]]
        return f"At entry about ${o[0][0]} a year ({o[0][1]}) to ${o[0][2]} ({o[0][3]}); at 10 years ${o[1][0]} ({o[1][1]}) to ${o[1][2]} ({o[1][3]}).",' '.join(x for l in li for x in l.split())
    s['glance']=[paysent() if g[0]=='PAY' else g for g in s['glance']]
    pp=s['people']; nm=s['plural']
    open(R+f'parts/book10/people/{slug}.tex','w',encoding='utf8').write("% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS\n% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.\n% Reasoning: "+pp[2]+"\n\\section{Who does this job}\n\n\\omBigFiveChart{"+nm+"}{"+pp[0]+"}\n\n\\omReasoningChart{"+nm+"}{"+nm+"}{"+'}{'.join(str(x) for x in pp[1])+"}\n")
    open(R+f'images/book10/ai/batch_{slug}.txt','w',encoding='utf8').write(f"{slug}-{s['img'][0]} | 3:2\n{s['img'][2]} Realistic; ordinary natural faces, not any real person, no readable text, no logo.\n")
    t=[f"% Profile: {slug.replace('-',' ')} (Book 10B, written {D}). Facts: sources/ledger/{slug}.md and the shared rows named there.",f"% Codes (not printed): {s['codes']}.",f"\\chapter{{{sc(s['title'])}}}\\label{{ch:{slug}}}",f"\\omimg{{book10/ai/{slug}-{s['img'][0]}.jpg}}{{0.82\\linewidth}}{{{s['img'][1]}}}",'','\\begin{ataglance}']
    for n,(x,i) in zip(['The job','Route in','Licence','Pay','Hours','Status'],s['glance']): t.append(f'\\glance{{{n}}}{{{T(x)}}}'+L(i))
    t+=['\\end{ataglance}','','\\section{The job}',paras([s['job0']]),'',bul(s['bullets']),'',paras(s['job']),'',f'\\input{{parts/book10/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)','','\\section{A working day}',paras(s['day']),'','\\section{Routes in}',paras([s['routes0']]),'',routes(*s['rdiag']),'',
     "\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.2cm}@{}}\n\\toprule\nCountry & Usual qualification (local name, English gloss) & Years & Rule or requirement \\\\\n\\midrule"]
    for cc in ORD:
        q,y,r,i=s['table'][cc]; t.append(f"{CN[cc]} & {T(q)} & {y} & {T(r)} \\\\"+L(i))
    t+=['\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}','',paras([('Moving between countries.',)+tuple(s['moving'])]),'','\\section{How selective it is, and where to study}',paras(s['study']),'','\\Needspace*{0.25\\textheight}\n\\section{Pay by experience}\n\\begin{measure}[what the figures measure]\n'+T(s['measure'][0])+'\n'+L(s['measure'][1])+'\n\\end{measure}','',
     f"\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{slug}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}",'',f"\\paychart{{{slug}}}{{Pay of {s['chart']} at entry and after 2--3, 5 and 10 years, thousands of international dollars a year at purchasing-power parity.}}",'',paras(s['paytext']),'','\\Needspace*{0.2\\textheight}\n\\section{Working conditions}',bul(s['cond'],False),'',paras(s['condp']),'','\\section{Where it leads}',paras([s['leads0']]),'',moves(*s['mdiag']),'',paras(s['leads']),'','\\section{Related careers}','\\begin{itemize}[nosep]']
    for a,b in s['related'][0]: t.append('\\item \\textbf{'+sc(a.split('|')[0]).replace('It business','IT business').replace('It project','IT project').replace('Ngo ','NGO ')+'}'+(' (\\cref{ch:'+a.split('|')[1]+'}):' if '|' in a else ':')+' '+T(b))
    t+=['\\end{itemize}'+L(s['related'][1]),f'\\label{{ch:{slug}:end}}']
    open(R+f'parts/book10/careers/{slug}.tex','w',encoding='utf8').write('\n'.join(t)+'\n')
    # ids exist?
    print(slug,'written; est rows',len(est))

# ---- pay helpers: read the shared ledger, give cells
def _row(k):
    for l in open(R+'sources/ledger/study-10b-pay.md',encoding='utf8'):
        if l.startswith('| bizbpay:'+k+' |'): return [x.strip() for x in l.split('|')[3].split(';')]
    raise KeyError(k)
def n(x): x=x.strip(); return float(x) if '.' in x else int(x)
def us(k,note,own=False):
    v=[n(x) for x in _row('us-onw-'+k)]; o=' b:place-own' if own else ''
    return dict(h=('year','',2025,'base',f'b:us-onw-{k} b:place{o}',note,'US-ONW'),c=[(v[0],v[0],'E','national wages, lowest tenth'),(v[1],v[1],'E','national wages, lowest quarter'),(v[2],v[2],'E','national wages, median'),(v[3],v[3],'E','national wages, highest quarter')])
def uk(k,note,own=False):
    r=_row('uk-ashe-'+k); v=[None if '--' in x else n(x) for x in r]; o=' b:place-own' if own else ''; m='ASHE SOC '+k+', full-time, '
    a=(v[0],'lowest tenth') if v[0] and v[0]>=24780 else (max(v[1],24780),'lowest fifth') if v[1] and v[1]>=24780 else (v[2],'lowest quarter')
    return dict(h=('year','',2025,'base',f'b:uk-ashe-{k} b:place{o}',note,'ONS-ASHE-T14'),c=[(a[0],a[0],'E',m+a[1]),(v[2],v[2],'E',m+'lowest quarter'),(v[3],v[3],'E',m+'median'),(v[4],v[4],'E',m+'highest quarter') if v[4] else None])
def nl(k,note,own=False,c10=None):
    v=[n(x) for x in _row('nl-'+k)]; h=round((v[0]+v[1])/2,1); m='CBS '+k+', '; e=', 40 x 52 hours'
    return dict(h=('hour',2080,2025,'base',f'b:nl-{k} b:place ststfi:nl-bi-week'+(' b:place-own' if own else ''),note+'; no holiday allowance added.','CBS-86355'),c=[(v[0],v[0],'E',m+'lowest quarter'+e),(h,h,'E',m+'halfway from the lowest quarter to the median'+e),(v[1],v[1],'E',m+'median'+e),(v[2],v[2],'E',m+'highest quarter'+e)])
def pt(k,note,floor=0):
    a,b,c,d=[n(x) for x in _row('pt-ad-'+k)]; r=lambda x:int(round(x/100.)*100); f=lambda lo,hi,q:r(lo+(hi-lo)*q)
    def cell(q,m):
        x,y=sorted((f(c,d,q),f(a,b,q))); return (max(x,floor),max(y,floor),'E','Adecco guide, '+m)
    return dict(h=('year','',2026,'base',f'b:pt-ad-{k} b:place-pt',note,'PT-ADECCO26'),c=[cell(0,'least, Porto and Lisbon'),cell(1/3,'a third of the way from least to most'),cell(.5,'halfway from least to most'),cell(1,'most, Porto and Lisbon')])
def br(k,note,own=False):
    v=[n(x) for x in _row('br-cg-'+k)]
    return dict(h=('month',13,2026,'base',f'b:br-cg-{k} b:place'+(' b:place-own' if own else ''),note,'BR-CAGED'),c=[(v[0],v[0],'E','wages at hiring, lowest tenth'),(v[1],v[1],'E','wages at hiring, lowest quarter'),(v[2],v[2],'E','wages at hiring, median'),(v[3],v[3],'E','wages at hiring, highest quarter')])
def vg(k,note):
    a,b,c=[n(x) for x in _row('br-vg-'+k)]
    return dict(h=('month',13,2026,'base',f'b:br-vg-{k} b:place-vagas',note,'BR-VAGAS'),c=[(a,a,'E','job board, starting out'),((a+b)//2,(a+b)//2,'E','job board, halfway from starting out to the median'),(b,b,'E','job board, median'),(c,c,'E','job board, experienced')])
def sc(x):
    w=x.split(' '); return ' '.join([w[0][0]+w[0][1:].lower()]+[y.lower() for y in w[1:]])
ZT={'fa':(10000,15000,22000,'b:sa-zen-fa'),'itpm':(15000,22000,35000,'b:sa-zen-itpm'),'da':(10000,15000,22000,'b:sa-zen-da'),'pro':(15000,22000,33000,'b:sa-zen-proc'),'rep':(6000,9000,15000,'b:sa-zen-sal'),'mid':(10500,15500,25000,'b:sa-zen-sal b:sa-zen-sm b:sa-mid'),'buy':(7900,11500,17300,'b:sa-zen-proc b:sa-ratio-buy'),'lc':(6000,9000,14000,'b:sa-zen-lc'),'wh':(7800,11700,18200,'b:sa-zen-lc b:sa-ratio-wh'),'ops':(15000,22000,35000,'b:sa-zen-ops'),'scm':(14000,20000,30000,'b:sa-zen-scm')}
def zen(k,note,own=False):
    a,b,c,i=ZT[k]; m='ZenHR guide, '
    return dict(h=('month',12,2025,'base',i+' b:place-sa',note,'SA-ZENHR'),c=[(int(round(a*.9/50)*50),)*2+('E',m+'minimum less a tenth'),(a,a,'E',m+'minimum'),(a,c,'G') if own else (b,b,'E',m+'median'),(c,c,'E',m+'maximum')])
def ind(k,note,own=True):
    v=[[int(y)*100000 for y in x.split('-')] for x in _row('in-mp-'+k)]
    return dict(h=('year','',2025,'base',f'b:in-mp-{k}',note,'IN-MP25'),c=[(int(v[0][0]*.8),v[0][0],'E','Michael Page guide, least for 3 to 5 years, less a fifth and as it stands'),(v[0][0],v[0][1],'E','Michael Page guide, step of 3 to 5 years'),(v[1][0],v[1][1],'G'),(v[2][0],v[2][1],'G')])
def cwc(k,note):
    v=[int(x) for x in _row('in-cwc-'+k)]; b={'am':'40,000','je':'29,000'}[k]
    return dict(h=('month',12,2026,'base',f'b:in-cwc b:in-cwc-{k}',note,'IN-CWC26'),c=[(v[0],v[0],'S')]+[(x,x,'E',f'first step of the scale ({b}) with the dearness allowance, 3 percent more a year, {y} years') for x,y in zip(v[1:],(2,5,10))])
def indlow(k,note,top=True):
    v=[int(x.split('-')[0])*100000 for x in _row('in-mp-'+k)]; m='Michael Page guide, least for '
    return dict(h=('year','',2025,'base',f'b:in-mp-{k}',note,'IN-MP25'),c=[(int(v[0]*.8),)*2+('E',m+'3 to 5 years, less a fifth')]+[(v[i],v[i],'E',m+y) for i,y in enumerate(['3 to 5 years','5 to 10 years','10 to 15 years'][:3 if top else 2])]+([] if top else [(v[1],v[2],'E','Michael Page guide, from the least for 5 to 10 years to the least for 10 to 15 years; the later steps belong to managers')]))
def idn(k,note,own=True,years='0-2 3-5 5+'):
    v=[[int(float(y)*1e6) for y in x.split('-')] for x in _row('id-kk-'+k)][:3]; f=5729876; o=[]
    for i,st in ((0,0),(1,1),(2,1),(3,2)):
        lo,hi=v[st]
        if lo<f: o.append((f,max(hi,f),'E','KantorKu guide, step raised to the minimum wage of Jakarta'))
        else: o.append((lo,hi,'G') if own else (lo,hi,'E','guide figure of the nearest title'))
    return dict(h=('month',12,2026,'base',f'b:id-kk-{k} minw:id-ump',note,'ID-KK'),c=o)
def tln(k,note,extra=''):
    v=[float(x) for x in _row('nl-tln-'+k)]
    return dict(h=('month',12,2026,'base',f'b:nl-tln-{k} b:place-tln {extra}'.strip(),note+'; no holiday allowance added.','NL-TLN26'),c=[(v[0],v[0],'A'),(v[2],v[3],'A'),(v[5],v[5],'A'),(v[-1],v[-1],'A')])
def apat(note):
    a,b,c=[n(x) for x in _row('pt-apat-op')]
    return dict(h=('month',14,2026,'base','b:pt-apat-op b:pt-apat-def',note,'PT-APAT26'),c=[(a,a,'A'),(b,b,'A'),(c,c,'A'),(c,c,'A')])
def em(k,note):
    v=[tuple(int(y) for y in x.split('-')) for x in _row('br-em-'+k)[:3]]
    return dict(h=('month',13,2026,'base',f'b:br-em-{k} b:place-em',note,'BR-EMPREGOS'),c=[v[0]+('G',),v[1]+('G',),v[1]+('G',),v[2]+('G',)])
def esdir(note='Official averages of directors and managers of all kinds by age, 2022: ages 25 to 34, then 35 to 44.'):
    return dict(h=('year','',2022,'base','b:es-dir-age b:es-dir-place',note,'INE-EES-AGE'),c=[(41647,41647,'O'),(41647,41647,'O'),(57607,57607,'O'),(57607,57607,'O')])
def afc(b,note,own,top=None):
    v={'5':(32073,34592,39043),'6':(39959,42170,48117),'7':(49387,51932,56515),'8a':(57528,60417,64750)}
    c=[(x,x,'S') for x in v[b]]+[(v[b][2],)*2+('S',)]
    if top: c[3]=(v[top][0],)*2+('S',)
    return dict(h=('year','',2026,'base','bizapay:uk-afc '+('bizapay:uk-afc-8 ' if '8' in b+(top or '') else '')+own,note,'UK-NHSAFC26'),c=c)
def inse(k,ages,note):
    """ages: list of 4 column numbers in the shared row fr-<k> (0: 19-22, 1: 23-26, 2: 27-30, 3: 31-34, 4: 35-38)"""
    v=_row('fr-'+k); o=[]
    for a in ages:
        x=v[a]
        if 'more' in x: o.append((50000,50000,'O','lower end of the open band of 50,000 and more'))
        else:
            lo,hi=[int(y) for y in x.split('--')]; o.append((lo,hi,'O'))
    return dict(h=('year','',2023,'base',f'b:fr-{k} bizapay:place-insee',note,'INSEE-BTS2023'),c=o)
def esage(g,note):
    """g: prof, tec, adm (INE pay by age of a major group)"""
    v=[int(round(float(x))) for x in _row(f'es-{g}-age')]
    return dict(h=('year','',2022,'base',f'b:es-{g}-age b:es-age-place',note,'INE-EES-AGE'),c=[(v[0],v[0],'O')]*3+[(v[1],v[1],'O')])
def ukage(k,note):
    v=[int(round(float(x))) for x in _row(f'uk-age-{k}')]
    return dict(h=('year','',2025,'base',f'b:uk-age-{k} b:uk-age-place',note,'ONS-ASHE-T20'),c=[(v[0],v[0],'O')]*3+[(v[1],v[1],'O')])
def gem(k,note,own=''):
    v=[int(x) for x in _row(f'nl-gem-{k}')]
    return dict(h=('month',12,2026,'base',f'b:nl-gem-{k} '+own,note,'NL-GEM26'),c=[(x,x,'S') for x in v[:4]])
def cwce(k,note):
    '''state warehousing company as the nearest scale: every cell an estimate'''
    d=cwc(k,note); b={'am':'40,000','je':'29,000'}[k]; v=d['c'][0][0]
    d['c'][0]=(v,v,'E',f'neighbouring post of a state company, first step of the scale ({b}) with the dearness allowance'); return d
def cons(groups,note):
    '''Spain, consultancy agreement, area 4: list of 4 groups out of A B1 B2 C1 C2 C3 D1 D2 D3 E1 E2'''
    v=dict(zip('A B1 B2 C1 C2 C3 D1 D2 D3 E1 E2'.split(),[float(x) for x in _row('es-cons4')]))
    return dict(h=('year','',2026,'base','b:es-cons4',note,'ES-CONS25'),c=[(v[g],v[g],'A') for g in groups])
if __name__=='__main__':
    ns=dict(cons=cons,us=us,uk=uk,nl=nl,pt=pt,br=br,vg=vg,zen=zen,indlow=indlow,cwc=cwc,cwce=cwce,ind=ind,idn=idn,tln=tln,apat=apat,em=em,esdir=esdir,afc=afc,inse=inse,esage=esage,ukage=ukage,gem=gem); exec(open(sys.argv[1],encoding='utf8').read(),ns); build(ns['S'])
