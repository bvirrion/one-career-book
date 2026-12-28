"""tex.py <file>: expands the compact text of a career into parts/book13/careers/<slug>.tex and its people and image files."""
import sys,re,csv,textwrap
R='/home/bvirrion/repositories/one-course/one-career-book/'
CC=['fr','nl','es','pt','br','in','id','sa','us','uk']
CN=['France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom']
pre=None
def ids(s):
    # "text ## uk-a, artapay:x" ; a bare id gets the career's prefix
    t,_,i=s.partition(' ## ')
    i=[x.strip() for x in i.split(',') if x.strip()]
    return t.strip(), ', '.join(x if ':' in x else pre+':'+x for x in i)
def par(s,head=''):
    t,i=ids(s); assert i,'no ledger: '+t[:60]
    w='\n'.join(textwrap.wrap((r'\paragraph{%s} '%head if head else '')+t,128,break_long_words=False,break_on_hyphens=False))
    return w+' % ledger: '+i+'\n'
POS=dict(a=(0,0),b=(4.2,1.2),c=(4.2,-1.2),d=(8.4,1.2),e=(8.4,-1.2),f=(12.6,1.2),g=(12.6,-1.2))
def edge(e):
    o='omCard, dashed' if e.endswith('-') else 'omCard'; x,y=e[0],e[1]; (x1,y1),(x2,y2)=POS[x],POS[y]
    if x1==x2: A,B=('south','north') if y1>y2 else ('north','south')
    else: A,B='east','west'
    return r'\draw[->, %s] (%s.%s) -- (%s.%s);'%(o,x,A,y,B)
def main(f):
    global pre
    out=[];L=open(f).read().split('\n');meta={};sec=None;bul=None;tab=None
    def close():
        nonlocal bul,tab
        if bul: out.append('\\end{itemize}\n'); 
        bul=None
    G=['The job','Route in','Licence','Pay','Hours','Status'];g=0;i=0
    while i<len(L):
        l=L[i].rstrip(); i+=1
        if not l: continue
        k,_,r=l.partition(' ')
        if k=='META':
            slug,pre,no,title,what,codes=[x.strip() for x in r.split('|')]; meta.update(slug=slug,title=title)
            out.append('%% Profile: %s (Book 13, no. %s, written 2026-12-23, half A, stint 1). Facts: sources/ledger/%s.md (%s);\n%% shared rows from study-13a-pay.md (artapay), study-13a-schools.md (artasch), study-us-bls-9-14.md (bls) and the study-*.md ledgers.\n%% Codes (not printed): %s.\n\\chapter{%s}\\label{ch:%s}'%(title.lower(),no,slug,pre,codes,title,slug)); meta['img']=slug+'-'+what
        elif k=='CAP': out.append(r'\omimg{book13/ai/%s.jpg}{0.72\linewidth}{%s}'%(meta['img'],r)+'\n\n\\begin{ataglance}')
        elif k=='G':
            t,d=ids(r); out.append(r'\glance{%s}{%s}%% ledger: %s'%(G[g],t,d)); g+=1
            if g==6: out.append('\\end{ataglance}\n')
        elif k=='S':
            close()
            out.append('\\section{%s}'%r)
        elif k=='I': out.append(par(r))
        elif k=='P': h,_,t=r.partition(' :: '); out.append(par(t,h.strip()+('' if h.strip()[-1] in '.?!' else '.')))
        elif k=='PEOPLE': out.append('\\input{parts/book13/people/%s} %% Who does this job: best-guess charts (user 2026-12-11)\n'%slug)
        elif k=='ROUTE':
            r,d=ids(r); nodes,edges,cap=[x.strip() for x in r.split(' :: ')]
            s='\\begin{omfigure}\n\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,\n    text width=2.9cm, minimum height=1.0cm}, >=Stealth]\n'
            for n,t in zip('abcdefg',nodes.split(';')):
                if t.strip(): s+='\\node[box] (%s) at (%g,%g) {%s};\n'%(n,*POS[n],t.strip().replace('/','\\\\ '))
            s+=' '.join(edge(e) for e in edges.split())+'\n\\end{tikzpicture}%% ledger: %s\n\\par\\smallskip{\\small %s}\n\\end{omfigure}\n'%(d,cap); out.append(s)
        elif k in('TR','TS'):
            rows=[]
            for c in CN:
                t,d=ids(L[i]); i+=1; assert t.startswith(c[:4]) , (c,t); assert d,t
                cells=[x.strip() for x in t.split('|')]; cells[0]=c; rows.append(' & '.join(cells)+' \\\\% ledger: '+d); assert len(cells)==(4 if k=='TR' else 3),t
            hd=('l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.4cm}','Country & Usual route (local name) & Length & Entry') if k=='TR' else ('l>{\\raggedright\\arraybackslash}p{5.6cm}>{\\raggedright\\arraybackslash}X','Country & '+(r or 'School or exam')+' & Places and selectivity')
            out.append('\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}%s@{}}\n\\toprule\n%s \\\\\n\\midrule\n%s\n\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n'%(hd[0],hd[1],'\n'.join(rows)))
        elif k=='M':
            rr=list(csv.DictReader(open(R+'data/pay/%s.csv'%slug))); led=[]
            for x in rr:
                for y in x['ledger'].split():
                    if y not in led: led.append(y)
            ne=sum(x['kind']=='E' for x in rr); r=r.replace('#E',str(ne))
            out.append('\\begin{measure}\n'+'\n'.join(textwrap.wrap(r,128,break_long_words=False,break_on_hyphens=False))+' % ledger: '+', '.join(led)+'\n\\end{measure}\n\n\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n\\input{figdata/out/%s_pay.tex}\n\\end{datedfloat}\n\\end{figure}\n\n\\paychart{%s}{Pay of %s at entry and after 2--3, 5 and 10 years, in thousands of international dollars a\nyear, converted at purchasing-power parity.}\n'%(slug,slug,('an ' if title[0] in 'AEIOU' and title[:2]!='UX' else 'a ')+(title[0].lower() if title[:2] not in('UX','3D') else title[0])+title[1:]))
        elif k=='B':
            if not bul: out.append('\\begin{itemize}'); bul=1
            h,_,t=r.partition(' :: '); t,d=ids(t); assert d,t
            out.append('\n'.join(textwrap.wrap('\\item \\textbf{%s} %s'%(h+('' if h[-1] in '?!' else '.'),t),128,break_long_words=False,break_on_hyphens=False))+' % ledger: '+d)
        elif k=='MAP':
            r,d=ids(r); top,bot,cap=[x.strip() for x in r.split(' :: ')]; T=top.split(';');Bn=bot.split(';')
            s='\\begin{omfigure}\n\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,\n    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]\n'
            for j,t in enumerate(T): s+='\\node[role] (t%d) at (%g,0) {%s};\n'%(j,4.2*j,t.strip().replace('/','\\\\ '))
            for j,t in enumerate(Bn): s+='\\node[lat] (b%d) at (%g,-2.5) {%s};\n'%(j,4.2*j,t.strip().replace('/','\\\\ '))
            s+=' '.join('\\draw[->, omCard] (t%d.east) -- (t%d.west);'%(j,j+1) for j in range(len(T)-1))+'\n\\draw[omCard, dashed] (t1.south) -- (4.2,-1.4); \\draw[omCard, dashed] (0,-1.4) -- (%g,-1.4);\n\\foreach \\n in {%s} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}\n\\end{tikzpicture}%% ledger: %s\n\\par\\smallskip{\\small %s}\n\\end{omfigure}\n'%(4.2*(len(Bn)-1),','.join('b%d'%j for j in range(len(Bn))),d,cap); out.append(s)
        elif k=='REL':
            if bul!='rel': close(); out.append('\\section{Related careers}\n\\begin{itemize}[nosep]'); bul='rel'
            n,w,t=[x.strip() for x in r.split('|')]
            ref='' if not w else ' (Book %s)'%w if w.isdigit() else ' %%REF:%s%%'%w
            out.append('\\item \\textbf{%s}%s: %s'%(n,ref,t))
        elif k=='BIG5':
            tr=[int(x) for x in r.split('|')[1].split()]; m=[x.strip() for x in r.split('|')]
            sp=', '.join('%d/%d/%d'%(max(0,x-(19+(x%3))),min(100,x+18-(x%4)+1),x) for x in tr)
            open(R+'parts/book13/people/%s.tex'%slug,'w').write('%% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS\n%% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.\n%% Reasoning: %s\n\\section{Who does this job}\n\n\\omBigFiveChart{%s}{%s}\n\n\\omReasoningChart{%s}{%s}{%s}{%s}{%s}{%s}\n'%(m[3],m[0],sp,m[0],m[0],*m[2].split()))
        elif k=='IMG':
            open(R+'images/book13/ai/batch_%s.txt'%slug,'w').write(meta['img']+' | 3:2\n'+'\n'.join(textwrap.wrap(r+' Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no numbers on screens, no logo or brand, no recognisable artwork.',170))+'\n')
        else: raise SystemExit('? '+l)
    close(); out.append('\\label{ch:%s:end}'%slug)
    t='\n'.join(out)
    U=set(re.findall(r'\d+',open(R+'figdata/out/%s_usd.csv'%slug).read()))
    import glob
    LG=''.join(open(g).read() for g in [R+'sources/ledger/%s.md'%slug]+glob.glob(R+'sources/ledger/study-*.md')).replace(',','')
    for n in re.findall(r'\\usd\{(\d+)\}',t):
        if n not in U and n not in LG: print('USD not in table or ledger:',n)
    for n in re.findall(r'\\(?:eur|gbp|brl|sar|inr|idr)\{(\d+)\}',t):
        if n not in LG: print('amount not in a ledger as such:',n)
    # references: \cref to careers already written, nothing otherwise
    import os
    MINE=re.findall(r'^\| \d+ \| [^|]+ \| ([a-z0-9-]+) \|',open(R+'sources/BOOK13A_PROGRESS.md').read(),re.M)
    t=re.sub(r' %REF:([a-z0-9-]+)%',lambda m: ' (\\cref{ch:%s})'%m.group(1) if m.group(1) in MINE and os.path.exists(R+'parts/book13/careers/%s.tex'%m.group(1)) else '',t)
    open(R+'parts/book13/careers/%s.tex'%slug,'w').write(t+'\n')
main(sys.argv[1])
