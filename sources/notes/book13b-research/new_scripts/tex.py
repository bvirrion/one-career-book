import re
from career import R
S='/tmp/claude-1000/s/970553487341/scratchpad/book13b/'
CC=['France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom']
def fill(t): return t
def route(cols,edges,cap,led):
    n=len(cols); W=12.6/(n-1); out=[]; names={}
    c='abcdefg'
    for i,col in enumerate(cols):
        m=len(col); sp=1.7 if m<=3 else 1.35
        for j,tx in enumerate(col):
            y=((m-1)/2-j)*sp*(1.3 if m==2 else 1); nm=f'{c[i]}{j}'; names[nm]=1
            out.append(r'\node[box] (%s) at (%.1f,%.2f) {%s};'%(nm,i*W,y,tx))
    if not edges:
        edges=[]
        for i in range(n-1):
            for j in range(len(cols[i])):
                for k in range(len(cols[i+1])): edges.append(f'{c[i]}{j}-{c[i+1]}{k}')
    for e in edges:
        a,b=e.split('-'); out.append(r'\draw[->, omCard] (%s.east) -- (%s.west);'%(a,b))
    return r'''\begin{omfigure}
\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize, align=center,
    text width=2.9cm, minimum height=1.0cm}, >=Stealth]
'''+'\n'.join(out)+r'''
\end{tikzpicture}%% ledger: %s
\par\smallskip{\small %s}
\end{omfigure}
'''%(led,cap)
def mp(top,bot,frm,cap,led):
    o=[]; n=len(top); W=12.6/(n-1)
    for i,x in enumerate(top): o.append(r'\node[role] (t%d) at (%.1f,0) {%s};'%(i,i*W,x))
    m=len(bot); V=12.6/(m-1) if m>1 else 0
    for i,x in enumerate(bot): o.append(r'\node[lat] (b%d) at (%.1f,-2.5) {%s};'%(i,i*V,x))
    o.append(' '.join(r'\draw[->, omCard] (t%d.east) -- (t%d.west);'%(i,i+1) for i in range(n-1)))
    x0=frm*W
    o.append(r'\draw[omCard, dashed] (t%d.south) -- (%.1f,-1.4); \draw[omCard, dashed] (0,-1.4) -- (12.6,-1.4);'%(frm,x0))
    o.append(r'\foreach \n in {%s} {\draw[->, omCard, dashed] (\n.north |- 0,-1.4) -- (\n.north);}'%','.join(f'b{i}' for i in range(m)))
    return r'''\begin{omfigure}
\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize,
    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]
'''+'\n'.join(o)+r'''
\end{tikzpicture}%% ledger: %s
\par\smallskip{\small %s}
\end{omfigure}
'''%(led,cap)
def tab(kind,rows):
    """rows: 10 strings 'a & b & c @ ids' (country added)"""
    assert len(rows)==10,len(rows)
    if kind=='routes': col=r'@{}l>{\raggedright\arraybackslash}Xc>{\raggedright\arraybackslash}p{4.4cm}@{}'; h='Country & Usual route (local name) & Length & Entry'
    else: col=r'@{}l>{\raggedright\arraybackslash}p{5.6cm}>{\raggedright\arraybackslash}X@{}'; h='Country & School or competition & Places and selectivity'
    b=[]
    for c,r in zip(CC,rows):
        a,l=r.rsplit('@',1); b.append(f'{c} & {a.strip()} \\\\% ledger: {l.strip()}')
        assert a.count('&')==(2 if kind=='routes' else 1),r
    return r'''\begin{figure}[!htb]
\begin{datedfloat}{2026}
{\footnotesize\setlength{\tabcolsep}{3pt}
\begin{tabularx}{\linewidth}{%s}
\toprule
%s \\
\midrule
%s
\bottomrule
\end{tabularx}}
\end{datedfloat}
\end{figure}
'''%(col,h,'\n'.join(b))
def led(t):
    # '@ ids' at the end of a line -> ledger comment
    o=[]
    for l in t.split('\n'):
        m=re.match(r'^(.*\S)\s+@\s*([a-z][\w:, .-]+)$',l)
        o.append(m.group(1)+' % ledger: '+m.group(2).strip() if m else l)
    return '\n'.join(o)
def wrap(t,w=150):
    import textwrap; o=[]
    for l in t.split('\n'):
        if len(l)<=w+30 or l.startswith('%'): o.append(l); continue
        b,c=(l.split(' % ledger',1)+[None])[:2] if ' % ledger' in l else (l,None)
        x=textwrap.wrap(b,w,break_long_words=False,break_on_hyphens=False)
        if c is not None: x[-1]+=' % ledger'+c
        o+=x
    return '\n'.join(o)
def para(t):
    """lines 'Head | text @ ids' -> paragraphs; plain lines 'text @ ids'"""
    o=[]
    for l in t.strip('\n').split('\n'):
        l=l.strip()
        if not l: continue
        m=re.match(r'^([^|]{2,60}?)\s\|\s(.*)$',l)
        o.append((r'\paragraph{%s.} %s'%(m.group(1),m.group(2))) if m else l)
    return wrap(led('\n\n'.join(o)))
def items(t):
    o=[]
    for l in t.strip('\n').split('\n'):
        a,b=l.strip().split(' | ',1); o.append(r'\item \textbf{%s.} %s'%(a,b))
    return '\\begin{itemize}\n'+wrap(led('\n'.join(o)))+'\n\\end{itemize}'
def related(t):
    o=[]
    for l in t.strip('\n').split('\n'):
        a,b=l.strip().split(' | ',1)
        m=re.match(r'^(.*?)( \([^)]*\))$',a)
        o.append(r'\item \textbf{%s}%s: %s'%((m.group(1),m.group(2),b) if m else (a,'',b)))
    return '\\begin{itemize}[nosep]\n'+'\n'.join(o)+'\n\\end{itemize}'
def write(slug,title,no,codes,img,imgcap,glance,job,day,routes,rfig,rtab,sel,stab,measure,singular,pay,cond,mapfig,leads,rel):
    ids=open(S+f'ids_{slug}.txt').read()
    pre=open(R+f'sources/ledger/{slug}.md').read(); pre=re.search(r'prefix `(\w+)`',pre).group(1)
    g='\n'.join(r'\glance{%s}{%s}%% ledger: %s'%(a.strip(),b.strip(),c.strip()) for a,b,c in (re.match(r'^(.*?) \| (.*) @ (.*)$',l.strip()).groups() for l in glance.strip().split('\n')))
    ms,mi=measure.rsplit('@',1); mi=mi.strip()
    have=[i.strip() for i in mi.split(',')]; allids=', '.join(have+[i for i in ids.split(', ') if i not in have])
    ms='\n'.join(wrap(x) for x in ms.strip().split('\n'))
    t=rf'''% Profile: {title.lower()} (Book 13, half B, no. {no}, written 2026-12-23, stint 3). Facts: sources/ledger/{slug}.md ({pre});
% shared rows from study-13b-pay.md (artbpay), study-13b-schools.md (artbsch), study-us-bls-9-14.md (bls), study-science-degrees.md (scideg).
% Codes (not printed): {codes}.
\chapter{{{title}}}\label{{ch:{slug}}}
\omimg{{book13/ai/{img}.jpg}}{{0.76\linewidth}}{{{imgcap}}}

\begin{{ataglance}}
{g}
\end{{ataglance}}

\section{{The job}}
{para(job)}

\input{{parts/book13/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)

\section{{A working day}}
{para(day)}

\section{{Routes in}}
{para(routes)}

{rfig}
{rtab}
\section{{How selective it is, and where to study}}
{para(sel)}

{stab}
\section{{Pay by experience}}
\begin{{measure}}
{ms} % ledger: {allids}
\end{{measure}}

\begin{{figure}}[!htb]
\begin{{datedfloat}}{{2026}}
\input{{figdata/out/{slug}_pay.tex}}
\end{{datedfloat}}
\end{{figure}}

\paychart{{{slug}}}{{Pay of {singular} at entry and after 2--3, 5 and 10 years, in thousands of international dollars a
year, converted at purchasing-power parity.}}

{para(pay)}

\section{{Working conditions}}
{items(cond)}

\section{{Where it leads}}
{mapfig}
{para(leads)}

\section{{Related careers}}
{related(rel)}
\label{{ch:{slug}:end}}
'''
    import csv
    U=list(csv.DictReader(open(R+f'figdata/out/{slug}_usd.csv'))); N=dict(zip('fr nl es pt br in id sa us uk'.split(),['France','the Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','the United States','the United Kingdom']))
    e=[x for x in U if x['point']=='0']; d=[x for x in U if x['point']=='10']
    lo=min(e,key=lambda x:float(x['usd_low'])); hi=max(e,key=lambda x:float(x['usd_high'])); te=max(d,key=lambda x:float(x['usd_high']))
    nE=sum(x['kind']=='E' for x in csv.DictReader(open(R+f'data/pay/{slug}.csv')))
    for a,b in (('<<PAY>>',r'from \usd{%s} a year (%s) to \usd{%s} (%s) at the start; ten years on, up to \usd{%s}'%(lo['usd_low'],N[lo['cc']],hi['usd_high'],N[hi['cc']],te['usd_high'])),('<<NN>>',str(nE)),('<<TENCC>>',N[te['cc']])): t=t.replace(a,b)
    assert '<<' not in t, t[t.index('<<'):][:40]
    t=re.sub(r'(\d) \\%',r'\1~\\%',t)
    open(R+f'parts/book13/careers/{slug}.tex','w').write(t)
    # id check
    allrows=set()
    import glob
    for p in glob.glob(R+'sources/ledger/*.md'):
        allrows|=set(re.findall(r'^\| ([a-z0-9]+:[\w.-]+) \|',open(p).read(),re.M))
    miss=set()
    for l in t.split('\n'):
        if '% ledger:' in l:
            for i in l.split('% ledger:',1)[1].split(','):
                i=i.strip()
                if i and i not in allrows: miss.add(i)
    if miss: print('MISSING IDS',sorted(miss))
    used=set(re.findall(pre+r':[\w.-]+',t)); own={i for i in allrows if i.startswith(pre+':')}
    if own-used: print('rows not cited:',sorted(own-used))
def people(slug,plural,why,ocean,m,v,msd=12,vsd=12):
    b=', '.join(f'{lo}/{hi}/{ty}' for lo,hi,ty in ocean)
    open(R+f'parts/book13/people/{slug}.tex','w').write(rf'''% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {why}
\section{{Who does this job}}

\omBigFiveChart{{{plural}}}{{{b}}}

\omReasoningChart{{{plural}}}{{{plural}}}{{{m}}}{{{msd}}}{{{v}}}{{{vsd}}}
''')
def oc(*t): return [(max(3,x-20-(1 if x>60 else 0)),min(97,x+(16 if x>65 else 21)),x) for x in t]
def prompt(slug,name,txt):
    open(R+f'images/book13/ai/batch_{slug}.txt','w').write(f'{name} | 3:2\n{txt.strip()}\nLandscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no screens with content, no logo or brand.\n')
