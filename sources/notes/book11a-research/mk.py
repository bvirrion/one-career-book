"""mk.py <spec> : writes the five files of a career of half 11A from a compact spec (repo root). See specs/*.txt.
Lines: KEY fields split by '|'. '5 %' becomes 5~\\%. After a career is polished by hand, edit the .tex, do not rerun."""
import re,sys,glob
F=dict(META=None); L=open(sys.argv[1],encoding='utf8').read().split('\n')
def T(s): return re.sub(r'(\d) %',r'\1~\\%',s.strip())
sec=None; S=dict(job=[],day=[],routes=[],moving=[],select=[],pay=[],leads=[]); G=[];RT=[];SC=[];C=[];REL=[];SRC=[];ROW=[];CSV=[];D={};M={}
csv=False
for l in L:
    if csv: 
        if l.strip(): CSV.append(l)
        continue
    if not l.strip() or l.startswith('#'): continue
    k,_,r=l.partition(' '); f=[x.strip() for x in r.split('|')]
    if k=='CSV': csv=True
    elif k=='SEC': sec=f[0]
    elif k=='P': S[sec].append((T(f[0]),T(f[1]),f[2]))
    elif k=='I': S[sec].append(('',T(f[0]),f[1]))
    elif k=='GL': G.append((f[0],T(f[1]),f[2]))
    elif k=='ROUTE': RT.append([T(x) for x in f])
    elif k=='SCH': SC.append([T(x) for x in f])
    elif k=='COND': C.append((f[0],T(f[1]),f[2]))
    elif k=='REL': REL.append(f)
    elif k=='S': SRC.append(f)
    elif k=='R': ROW.append(f)
    elif k in('D1','D2'): D[k]=f
    else: M[k]=f
slug,title,no,pre=M['META'][:4]; dt=M.get('DATE',['2026-12-23'])[0]
def led(i): return '%% ledger: %s'%i
def par(x): return ('\\paragraph{%s} '%(x[0] if x[0][-1] in '.?!:' else x[0]+'.') if x[0] else '')+x[1]+' '+led(x[2])+'\n'
BOX=r"""\begin{omfigure}
\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize, align=center,
    text width=2.9cm, minimum height=1.05cm}, lat/.style={box, fill=white, dashed}, >=Stealth]
"""
X=[0,4.2,8.4,12.6]
def nl(s): return s.replace('/','\\\\ ')
def d1(f):
    top=f[0].split(';'); bot=f[1].split(';'); arr=f[2].split(','); o=BOX; pos={}
    for i,t in enumerate(top):
        n='abcd'[i]; pos[n]=(i,0); o+='\\node[box] (%s) at (%s,0) {%s};\n'%(n,X[i],nl(t.strip()))
    for j,t in enumerate(bot):
        t,c=t.split('@'); n='efgh'[j]; pos[n]=(int(c),1); o+='\\node[lat] (%s) at (%s,-2.4) {%s};\n'%(n,X[int(c)],nl(t.strip()))
    for a in arr:
        ds='~>' in a; u,v=[z.strip() for z in a.split('~>' if ds else '>')]; st='->, omCard'+(', dashed' if ds else '')
        (xu,yu),(xv,yv)=pos[u],pos[v]
        if yu==yv and abs(xu-xv)>1 and yu==0: p='(%s.south) -- ++(0,-0.45) -| (%s.south)'%(u,v)
        elif yu==yv: p='(%s.east) -- (%s.west)'%(u,v) if xu<xv else '(%s.west) -- (%s.east)'%(u,v)
        elif xu==xv: p='(%s.%s) -- (%s.%s)'%(u,'south' if yu<yv else 'north',v,'north' if yu<yv else 'south')
        elif yu<yv: p='(%s.south) |- (%s.%s)'%(u,v,'west' if xu<xv else 'east')
        else: p='(%s.%s) -- (%s.%s)'%(u,'north east' if xu<xv else 'north west',v,'south west' if xu<xv else 'south east')
        o+='\\draw[%s] %s;\n'%(st,p)
    return o+'\\end{tikzpicture}%s\n\\par\\smallskip{\\small %s}\n\\end{omfigure}\n'%(led(f[4]),T(f[3]))
def d2(f):
    top=f[0].split(';'); bot=f[1].split(';'); src=f[2].strip(); o=BOX
    for i,t in enumerate(top): o+='\\node[box] (%s) at (%s,0) {%s};\n'%('abcd'[i],X[i],nl(t.strip()))
    for i,t in enumerate(bot): o+='\\node[lat] (%s) at (%s,-2.5) {%s};\n'%('efgh'[i],X[i],nl(t.strip()))
    for i in range(len(top)-1): o+='\\draw[->, omCard] (%s.east) -- (%s.west);\n'%('abcd'[i],'abcd'[i+1])
    x=X['abcd'.index(src)]
    o+='\\draw[omCard, dashed] (%s.south) -- (%s,-1.4); \\draw[omCard, dashed] (0,-1.4) -- (%s,-1.4);\n'%(src,x,max(x,X[len(bot)-1]))
    o+='\\foreach \\n in {%s} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}\n'%','.join('efgh'[:len(bot)])
    return o+'\\end{tikzpicture}%s\n\\par\\smallskip{\\small %s}\n\\end{omfigure}\n'%(led(f[4]),T(f[3]))
def tab(cols,head,rows):
    o='\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}%s@{}}\n\\toprule\n%s \\\\\n\\midrule\n'%(cols,head)
    for r in rows: o+=' & '.join(r[:-1])+' \\\\'+led(r[-1])+'\n'
    return o+'\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n'
R='>{\\raggedright\\arraybackslash}'
t='%% Profile: %s (Book 11, no. %s, written %s, half 11A). Facts: sources/ledger/%s.md; shared rows: %s.\n%% Codes (not printed): %s\n'%(title.lower(),no,dt,slug,M['SHARED'][0],M['CODES'][0])
t+='\\chapter{%s}\\label{ch:%s}\n\\omimg{book11/ai/%s.jpg}{0.72\\linewidth}{%s}\n\n\\begin{ataglance}\n'%(title,slug,M['IMG'][0],M['IMG'][1])
for a,b,i in G: t+='\\glance{%s}{%s}%s\n'%(a,b,led(i))
t+='\\end{ataglance}\n\n\\section{The job}\n'+'\n'.join(par(x) for x in S['job'])
t+='\n\\input{parts/book11/people/%s} %% Who does this job: best-guess charts\n\n\\section{A working day}\n'%slug+'\n'.join(par(x) for x in S['day'])
t+='\n\\section{Routes in}\n'+'\n'.join(par(x) for x in S['routes'])+'\n'+d1(D['D1'])+'\n'
t+=tab('l%sX%sp{2.9cm}%sp{4.3cm}'%(R,R,R),'Country & Usual route (local name) & Length & Entry',RT)+'\n'+'\n'.join(par(x) for x in S['moving'])
t+='\n\\section{How selective it is, and where to study}\n'+'\n'.join(par(x) for x in S['select'])+'\n'+tab('l%sp{5.8cm}%sX'%(R,R),'Country & School or competition & Places and selectivity',SC)
t+='\n\\section{Pay by experience}\n\\begin{measure}\n%s %s\n\\end{measure}\n\n\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n\\input{figdata/out/%s_pay.tex}\n\\end{datedfloat}\n\\end{figure}\n\n'%(T(M['MEASURE'][0]),led(M['MEASURE'][1]),slug)
t+='\\paychart{%s}{Pay of %s at entry and after 2--3, 5 and 10 years, in thousands of international dollars a year, converted at purchasing-power parity.}\n\n'%(slug,M['ART'][0])+'\n'.join(par(x) for x in S['pay'])
t+='\n\\section{Working conditions}\n\\begin{itemize}\n'+''.join('\\item \\textbf{%s} %s %s\n'%(a,b,led(i)) for a,b,i in C)+'\\end{itemize}\n'
t+='\n\\section{Where it leads}\n'+d2(D['D2'])+'\n'+'\n'.join(par(x) for x in S['leads'])
t+='\n\\section{Related careers}\n\\begin{itemize}[nosep]\n'+''.join('\\item \\textbf{%s}%s: %s\n'%(r[0],(' '+r[1]) if r[1] else '',r[2]) for r in REL)+'\\end{itemize}\n\\label{ch:%s:end}\n'%slug
open('parts/book11/careers/%s.tex'%slug,'w',encoding='utf8').write(t)
g,b,rs=M['PEOPLE']
open('parts/book11/people/%s.tex'%slug,'w').write('%% Best guesses, not measured (ruling 12): typical people in this job, on the scale of the anchors in CONTRIBUTING.\n\\section{Who does this job}\n\\omBigFiveChart{%s}{%s}\n\\omReasoningChart{%s}{%s}%s\n'%(g,b,g,g,''.join('{%s}'%x for x in rs.split())))
open('images/book11/ai/batch_%s.txt'%slug,'w').write('%s | 3:2\n%s Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no logo, no screen content.\n'%(M['IMG'][0],M['PROMPT'][0]))
allsrc={}
for p in ['sources/data_ledger.md']+sorted(glob.glob('sources/ledger/*.md'),key=lambda p:'study-11a' in p):
    for x in open(p,encoding='utf8'):
        m=re.match(r'\| ([A-Z0-9][A-Z0-9-]+) \|',x)
        if m: allsrc[m.group(1)]=x.rstrip('\n')
own={s[0] for s in SRC}; need=[]
shared=open('sources/data_ledger.md',encoding='utf8').read()
for r in ROW:
    for k in r[4].split(';'):
        k=k.strip()
        if k not in own and '| %s |'%k not in shared and k not in need: need.append(k)
o='# Ledger --- %s (Book 11, no. %s; prefix `%s`), written %s\n\nShared rows used: %s and the others cited in the profile.\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n'%(title.lower(),no,pre,dt,', '.join('`%s`'%x.strip() for x in M['SHARED'][0].split(',')))
o+=''.join('| %s |\n'%' | '.join(s) for s in SRC)
for k in need:
    if k in allsrc: o+=allsrc[k]+'\n'
    else: print('NO SOURCE',k)
o+='\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n'+''.join('| %s:%s | %s |\n'%(pre,r[0],' | '.join(r[1:5]+[dt])) for r in ROW)
open('sources/ledger/%s.md'%slug,'w',encoding='utf8').write(o)
open('data/pay/%s.csv'%slug,'w',encoding='utf8').write('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method\n'+'\n'.join(CSV)+'\n')
ids=set(re.findall(r'\b%s:[A-Za-z0-9_.-]+'%pre,t+'\n'.join(CSV))); have={'%s:%s'%(pre,r[0]) for r in ROW}
print('unknown',ids-have,'unused',have-ids)
