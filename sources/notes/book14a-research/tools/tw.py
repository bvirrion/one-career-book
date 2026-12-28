"""tw.py slug: expand scripts/tx/<slug>.txt into parts/book14/careers/<slug>.tex (compact markup, see any tx file)"""
import sys,re
R='/home/bvirrion/repositories/one-course/one-career-book/'; H='/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book14a-research/tools/'
slug=sys.argv[1]; s={};exec(open(H+f'spec/{slug}.py').read(),s); pfx=s['pfx']; stem=s['prompt'][0]
s.setdefault('title',slug.replace('-',' ').capitalize()); s.setdefault('caption','')
import os
OLD=H+f'old/{slug}.tex'
OT=open(OLD).read() if os.path.exists(OLD) else ''
FL=re.findall(r'\\begin\{omfigure\}.*?\\end\{omfigure\}|\\begin\{figure\}\[!htb\].*?\\end\{figure\}',OT,re.S)
OG=dict(re.findall(r'^\\glance\{(.+?)\}(.*)$',OT,re.M))
def led(t):
    return '% ledger: '+', '.join((x if ':' in x else pfx+':'+x) for x in (y.strip() for y in t.split(',')) if x)
def fin(l,sp=' '):
    return re.sub(r'\s*\[\[(.+?)\]\]\s*$',lambda m:sp+led(m[1]),l)
BOX="box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,\n    text width=2.9cm, minimum height=1.0cm}, >=Stealth"
o=[];L=open(H+f'tx/{slug}.txt').read().split('\n');i=0;gl=False;it=False
o+=[f"% Profile: {s['title'].lower()} (Book 14, half A, no. {s['no']}, written {__import__('datetime').date.today().isoformat()}, stint 2). Facts: sources/ledger/{slug}.md ({pfx}).",
 f"% Shared rows: {s['shared']}",f"% Codes (not printed): {s['codes']}.",f"\\chapter{{{s['title']}}}\\label{{ch:{slug}}}",
 f"\\omimg{{book14/ai/{stem}.jpg}}{{0.72\\linewidth}}{{{s['caption']}}}",'']
J=[];T=False
for x in L:
    if x.startswith('@'):T=x.strip() in('@routes','@schools')
    if J and not T and J[-1][:1] not in '#@' and x.strip() and J[-1].strip() and x[0] not in '@*-#%' and ']]' not in J[-1][-3:]: J[-1]=J[-1].rstrip()+' '+x
    else: J.append(x)
L=J
def seg(a):return a.strip()
def closeit():
    global it
    if it:o.append('\\end{itemize}');it=False
def closegl():
    global gl
    if gl:o.extend(['\\end{ataglance}','']);gl=False
rel=False
while i<len(L):
    l=L[i].rstrip()
    if l.startswith('@glance '):
        if not gl:o.append('\\begin{ataglance}');gl=True
        k,t=l[8:].split('|',1); m=re.search(r'\s*\[\[(.+?)\]\]\s*$',t); 
        o.append(f"\\glance{{{k.strip()}}}{{{t[:m.start()].strip()}}}{led(m[1])}")
    elif l.startswith('## '):
        closegl();closeit(); o.append('\\section{'+l[3:]+'}'); rel=l[3:].startswith('Related')
    elif l.startswith('@oldglance'):
        o.append('\\begin{ataglance}'); gl=True
        n=dict((a.split('|',1)[0].strip(),a) for a in (x[7:] for x in L if x.startswith('@glnew ')))
        for k,v in OG.items():
            if k in n:
                m=re.search(r'\s*\[\[(.+?)\]\]\s*$',n[k]); o.append(f"\\glance{{{k}}}{{{n[k][:m.start()].split('|',1)[1].strip()}}}{led(m[1])}")
            else: o.append(f'\\glance{{{k}}}{v}')
    elif l.startswith('@glnew '): pass
    elif l.startswith('@caption '): o[:]=[x.replace('{0.72\\linewidth}{'+s['caption']+'}','{0.72\\linewidth}{'+l[9:]+'}') if x.startswith('\\omimg') else x for x in o]
    elif l.startswith('@old '): closeit(); closegl(); o+=[FL[int(l[5:])-1],'']
    elif l=='@people': closeit();o+=[f'\\input{{parts/book14/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)','']
    elif l.startswith('- '):
        if not it:o.append('\\begin{itemize}'+('[nosep]' if rel else ''));it=True
        o.append(fin(re.sub(r'^\*(.+?)\*',lambda m:'\\item \\textbf{'+m[1]+'}',l[2:])))
    elif l.startswith('*'):
        closeit();o.append(fin(re.sub(r'^\*(.+?)\*',lambda m:'\\paragraph{'+m[1]+'}',l)))
    elif l.startswith('@flow '):
        a=[seg(x) for x in l[6:].split('|')]; n=a[:-2]; cap,ld=a[-2:]
        o+=['\\begin{omfigure}',f'\\begin{{tikzpicture}}[{BOX}]']
        pos=[(0,0),(4.2,0),(8.4,0),(12.6,0),(12.6,-2),(8.4,-2),(4.2,-2)]
        for k,x in enumerate(n):o.append(f'\\node[box] (n{k}) at ({pos[k][0]},{pos[k][1]}) {{{x}}};')
        for k in range(len(n)-1):
            d=('east','west') if k<3 else (('south','north') if k==3 else ('west','east'))
            o.append(f'\\draw[->, omCard] (n{k}.{d[0]}) -- (n{k+1}.{d[1]});')
        o+=['\\end{tikzpicture}'+led(ld),'\\par\\smallskip{\\small '+cap+'}','\\end{omfigure}']
    elif l.startswith('@fork '):   # two starts | two middles | join | end : a1|a2|b1|b2|c|d|cap|led
        a1,a2,b1,b2,c,d,cap,ld=[seg(x) for x in l[6:].split('|')]
        o+=['\\begin{omfigure}',f'\\begin{{tikzpicture}}[{BOX}]']
        for nme,x,y,t in (('a1',0,1,a1),('a2',0,-1,a2),('b1',4.2,1,b1),('b2',4.2,-1,b2),('c',8.4,0,c),('d',12.6,0,d)):
            o.append(f'\\node[box] ({nme}) at ({x},{y}) {{{t}}};')
        o+=['\\draw[->, omCard] (a1.east) -- (b1.west); \\draw[->, omCard] (a2.east) -- (b2.west);',
            '\\draw[->, omCard] (b1.east) -- (c.north west); \\draw[->, omCard] (b2.east) -- (c.south west); \\draw[->, omCard] (c.east) -- (d.west);',
            '\\end{tikzpicture}'+led(ld),'\\par\\smallskip{\\small '+cap+'}','\\end{omfigure}']
    elif l in('@routes','@schools'):
        rt=l=='@routes'
        o+=['\\begin{figure}[!htb]','\\begin{datedfloat}{2026}','{\\footnotesize\\setlength{\\tabcolsep}{3pt}']
        o.append('\\begin{tabularx}{\\linewidth}{@{}l'+('>{\\raggedright\\arraybackslash}p{4.9cm}>{\\raggedright\\arraybackslash}p{3.3cm}' if rt else '>{\\raggedright\\arraybackslash}p{6.2cm}')+'>{\\raggedright\\arraybackslash}X@{}}')
        o+=['\\toprule','Country & Usual route (local name) & Length & Entry \\\\' if rt else 'Country & School or competition & Places and selectivity \\\\','\\midrule']
        i+=1
        while L[i].strip()!='@end':
            m=re.search(r'\s*\[\[(.+?)\]\]\s*$',L[i]); c=[seg(x) for x in L[i][:m.start()].split('|')]
            assert len(c)==(4 if rt else 3),L[i]
            o.append(' & '.join(c)+' \\\\'+led(m[1])); i+=1
        o+=['\\bottomrule','\\end{tabularx}}','\\end{datedfloat}','\\end{figure}']
    elif l.startswith('@measure '):
        n=sum(1 for v in s['pay'].values() if v[0]!='none' for c in v[1] if c[5]=='E')
        o+=['\\begin{measure}',fin(l[9:].replace('@E',f'{n} cells (\\textsf{{E}}) are estimates.')),'\\end{measure}','',
            '\\begin{figure}[!htb]','\\begin{datedfloat}{2026}',f'\\input{{figdata/out/{slug}_pay.tex}}','\\end{datedfloat}','\\end{figure}','']
    elif l.startswith('@paychart '):
        o.append(f'\\paychart{{{slug}}}{{Pay of {l[10:]} at entry and after 2--3, 5 and 10 years, in thousands of international dollars a year, converted at purchasing-power parity.}}')
    elif l.startswith('@lead '):
        t=[seg(x) for x in l[6:].split('|')]; fr=int(t[8]); cap,ld=t[9],t[10]; X=[0.0,4.2,8.4,12.6]
        o+=['\\begin{omfigure}','\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,','    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]']
        o+=[f'\\node[role] (t{k}) at ({X[k]},0) {{{t[k]}}};' for k in range(4)]+[f'\\node[lat] (b{k}) at ({X[k]},-2.5) {{{t[4+k]}}};' for k in range(4)]
        o+=['\\draw[->, omCard] (t0.east) -- (t1.west); \\draw[->, omCard] (t1.east) -- (t2.west); \\draw[->, omCard] (t2.east) -- (t3.west);',
         f'\\draw[omCard, dashed] (t{fr}.south) -- ({X[fr]},-1.4); \\draw[omCard, dashed] (0,-1.4) -- (12.6,-1.4);',
         '\\foreach \\n in {b0,b1,b2,b3} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}',
         '\\end{tikzpicture}'+led(ld),'\\par\\smallskip{\\small '+cap+'}','\\end{omfigure}']
    else:
        if l and not l.startswith('%'):closeit()
        o.append(fin(l))
    i+=1
closeit(); o.append(f'\\label{{ch:{slug}:end}}')
import csv
U={}
for r in csv.DictReader(open(R+f'figdata/out/{slug}_usd.csv')):
    U[r['cc']+r['point'].split('-')[0]]=r['usd_low']; U[r['cc']+r['point'].split('-')[0]+'h']=r['usd_high']
o=[re.sub(r'@((?:fr|nl|es|pt|br|in|id|sa|us|uk)(?:0|2|5|10)h?)\b',lambda m:U[m[1]],x) for x in o]
t=re.sub(r'\n{3,}','\n\n','\n'.join(o))+'\n'
open(R+f'parts/book14/careers/{slug}.tex','w').write(t)
