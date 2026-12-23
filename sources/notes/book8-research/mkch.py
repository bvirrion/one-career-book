"""Chapter writer: takes the parts as data, writes parts/book8/careers/<slug>.tex and people/<slug>.tex and the prompt."""
import csv
R='/home/bvirrion/repositories/one-course/one-career-book/'
CC=[('France','fr'),('Netherlands','nl'),('Spain','es'),('Portugal','pt'),('Brazil','br'),('India','in'),('Indonesia','id'),('Saudi Arabia','sa'),('United States','us'),('United Kingdom','uk')]
def usd(slug):
    d={}
    for r in csv.reader(open(R+f'figdata/out/{slug}_usd.csv')):
        if len(r)>=5 and r[0]!='country': d[r[0],r[1]]=(r[2],r[3],r[4])
    return d
def wrap(s,led):
    import textwrap
    return '\n'.join(textwrap.wrap(' '.join(s.split()),118,break_long_words=False,break_on_hyphens=False))+' % ledger: '+led
def led_line(s,led): return ' '.join(s.split())+'% ledger: '+led
def chapter(d):
    s=d['slug']; o=[]
    w=o.append
    w(f"% Profile: {d['title'].lower()} (Book 8, no. {d['no']}, written 2026-12-22, stint 6). Facts: sources/ledger/{s}.md ({d['prefix']});\n% shared rows from study-sciences-pay.md (scipay), study-sciences-schools.md (scist), study-science-degrees.md (scideg).\n% Codes (not printed): {d['codes']}.")
    w(f"\\chapter{{{d['title']}}}\\label{{ch:{s}}}")
    w(f"\\omimg{{book8/ai/{d['img']}.jpg}}{{0.72\\linewidth}}{{{d['cap']}}}\n")
    w("\\begin{ataglance}")
    for k,t,l in d['glance']: w(f"\\glance{{{k}}}{{{' '.join(t.split())}}}% ledger: {l}")
    w("\\end{ataglance}\n")
    def paras(lst):
        for p in lst:
            if len(p)==2: w(wrap(p[0],p[1])+'\n')
            else: w(f"\\paragraph{{{p[0]}}} "+wrap(p[1],p[2])+'\n')
    w("\\section{The job}"); paras(d['job'])
    w(f"\\input{{parts/book8/people/{s}}} % Who does this job: best-guess charts (user 2026-12-11)\n")
    w("\\section{A working day}"); paras(d['day'])
    w("\\section{Routes in}"); paras(d['routes'])
    w("\\begin{omfigure}\n"+d['fig1'].strip()+f"% ledger: {d['fig1led']}\n\\par\\smallskip{{\\small {d['fig1cap']}}}\n\\end{{omfigure}}\n")
    w("\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.4cm}@{}}\n\\toprule\nCountry & Usual route (local name) & Length & Entry \\\\\n\\midrule")
    for n,c in CC:
        a,b,e,l=d['rt'][c]; w(f"{n} & {a} & {b} & {e} \\\\% ledger: {l}")
    w("\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n")
    w("\\section{How selective it is, and where to study}"); paras(d['sel'])
    w("\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}p{5.6cm}>{\\raggedright\\arraybackslash}X@{}}\n\\toprule\nCountry & School or competition & Places and selectivity \\\\\n\\midrule")
    for n,c in CC:
        a,b,l=d['st'][c]; w(f"{n} & {a} & {b} \\\\% ledger: {l}")
    w("\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n")
    w("\\section{Pay by experience}\n\\begin{measure}\n"+wrap(d['meas'],d['measled'])+"\n\\end{measure}\n")
    w(f"\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{s}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}\n")
    w(f"\\paychart{{{s}}}{{Pay of {d['art']} at entry and after 2--3, 5 and 10 years, in thousands of international dollars a\nyear, converted at purchasing-power parity.}}\n")
    paras(d['pay'])
    w("\\section{Working conditions}\n\\begin{itemize}")
    for k,t,l in d['cond']: w(f"\\item \\textbf{{{k}}} "+wrap(t,l))
    w("\\end{itemize}\n\n\\section{Where it leads}\n\\begin{omfigure}\n"+d['fig2'].strip()+f"% ledger: {d['fig2led']}\n\\par\\smallskip{{\\small {d['fig2cap']}}}\n\\end{{omfigure}}\n")
    paras(d['lead'])
    w("\\section{Related careers}\n\\begin{itemize}[nosep]")
    for x in d['rel']: w("\\item "+' '.join(x.split()))
    w(f"\\end{{itemize}}\n\\label{{ch:{s}:end}}")
    open(R+f'parts/book8/careers/{s}.tex','w').write(('\n'.join(o)+'\n').replace('\\textquotesingle{}',"'").replace('\\textquotesingle ',"'"))
    a,b=d['people'],d['reason']
    open(R+f'parts/book8/people/{s}.tex','w').write("% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS\n% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.\n% Reasoning: "+d['why']+f"\n\\section{{Who does this job}}\n\n\\omBigFiveChart{{{d['plural']}}}{{{a}}}\n\n\\omReasoningChart{{{d['plural']}}}{{{d['plural']}}}{{{b[0]}}}{{{b[1]}}}{{{b[2]}}}{{{b[3]}}}\n")
    open(R+f'images/book8/ai/batch_{s}.txt','w').write(f"{d['img']} | 3:2\n{d['prompt'].strip()}\n")
def routes(b,doc=False):  # b: 7 labels: school, up, down, mid-up, job, right-up, right-down; doc=True: job -> right-down -> right-up
    L=b
    s=r"""\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize, align=center,
    text width=2.9cm, minimum height=1.0cm}, >=Stealth]
"""+'\n'.join(f"\\node[box] ({n}) at ({x},{y}) {{{t}}};" for (n,x,y),t in zip([('a',0,0),('b',4.2,1.2),('c',4.2,-1.2),('d',8.4,2.0),('e',8.4,-0.2),('f',12.6,2.0),('g',12.6,-0.2)],L))+r"""
\draw[->, omCard] (a.east) -- (b.west); \draw[->, omCard] (a.east) -- (c.west); \draw[->, omCard] (b.east) -- (d.west);
\draw[->, omCard] (b.east) -- (e.west); \draw[->, omCard] (c.east) -- (e.west); \draw[->, omCard] (d.south) -- (e.north);
\draw[->, omCard] (d.east) -- (f.west); \draw[->, omCard] (f.south) -- (g.north);
\end{tikzpicture}"""
    return s.replace('(d.east) -- (f.west)','(e.east) -- (g.west)').replace('(f.south) -- (g.north)','(g.north) -- (f.south)') if doc else s
def moves(top,bot):
    return r"""\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize,
    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]
"""+'\n'.join(f"\\node[role] (t{i}) at ({4.2*i:.1f},0) {{{t}}};" for i,t in enumerate(top))+'\n'+'\n'.join(f"\\node[lat] (b{i}) at ({4.2*i:.1f},-2.5) {{{t}}};" for i,t in enumerate(bot))+r"""
\draw[->, omCard] (t0.east) -- (t1.west); \draw[->, omCard] (t1.east) -- (t2.west); \draw[->, omCard] (t2.east) -- (t3.west);
\draw[omCard, dashed] (4.2,-0.53) -- (4.2,-1.4); \draw[omCard, dashed] (0,-1.4) -- (12.6,-1.4);
\foreach \n in {b0,b1,b2,b3} {\draw[->, omCard, dashed] (\n.north |- 0,-1.4) -- (\n.north);}
\end{tikzpicture}"""
