"""prof.py <specfile>: builds the chapter .tex, people file, prompt file from a compact spec, after mk's ledger and CSV exist.
Lines: '@key value'; 'G label | text | ids'; 'P head | text | ids'; 'T text | ids' (plain paragraph); 'B head | text | ids' (bullet in conditions);
'S name' starts a section (job, day, routes, select, pay, cond, leads, related); routes: 'R country | route | length | entry | ids';
select: 'C country | school | places | ids'; diagram: 'N id x y text' / 'E a>b' / 'DC caption | ids'; leads: 'L t0;t1;t2;t3 | b0;b1;b2;b3 | from | ids'
'M text' measure; related: 'X name | ref or (Book n) or - | text'.  {fr:0} = USD figure of the pay table, {fr:10h} = high end."""
import sys,re,csv,os
R='/home/bvirrion/repositories/one-course/one-career-book/'
K={};sec=None;D={k:[] for k in 'glance job day routes select pay cond leads related'.split()}
G=[];RT=[];CT=[];N=[];Ed=[];DC=None;L=None;M=[]
P='psycho'
for ln in open(sys.argv[1]).read().split('\n'):
    if not ln.strip() or ln.startswith('#'): continue
    if ln[0]=='@': k,v=ln[1:].split(' ',1);K[k]=v;continue
    t,v=ln.split(' ',1); f=[x.strip() for x in v.split(' | ')]
    if t=='S': sec=v.strip()
    elif t=='G': G.append(f)
    elif t in('P','T','B','X'): D[sec].append((t,f))
    elif t=='R': RT.append(f)
    elif t=='C': CT.append(f)
    elif t=='N': a=v.split(' ',3);N.append(a)
    elif t=='E': Ed.append(v.strip())
    elif t=='DC': DC=f
    elif t=='L': L=f
    elif t=='M': M.append(v)
    else: print('??',ln[:80])
s=K['slug'];pre=K['pre']
usd={}
for r in csv.DictReader(open(R+f'figdata/out/{s}_usd.csv')): usd[r['cc'],r['point']]=(r['usd_low'],r['usd_high'])
rows=list(csv.DictReader(open(R+f'data/pay/{s}.csv')))
def ids(x): return '% ledger: '+', '.join((i if ':' in i else pre+':'+i) for i in x.replace(',',' ').split())
def tx(x):
    def u(m):
        p={'0':'0','2':'2-3','5':'5','10':'10'}[m[2]]; return '\\usd{'+usd[m[1],p][1 if m[3] else 0]+'}'
    x=re.sub(r'\{([a-z]{2}):(0|2|5|10)(h?)\}',u,x)
    x=re.sub(r'(?<![\\~])\s?%',r'~\\%',x)
    x=re.sub(r'_([^_]+)_',r'\\loc{\1}',x)
    return x
o=[]
o.append(f"% Profile: {K['title'].lower()} (Book 12, half B, no. {K['no']}, written {K.get('date','2026-12-23')}, stint {K.get('stint','2')}). Facts: sources/ledger/{s}.md ({pre});\n% shared rows from {K['shared']}.\n% Codes (not printed): {K['codes']}.")
o.append(f"\\chapter{{{K['title']}}}\\label{{ch:{s}}}")
o.append(f"\\omimg{{book12/ai/{s}-{K['img']}.jpg}}{{0.72\\linewidth}}{{{tx(K['cap'])}}}\n")
o.append('\\begin{ataglance}');o+=[f'\\glance{{{a}}}{{{tx(b)}}}{ids(c)}' for a,b,c in G];o.append('\\end{ataglance}\n')
def paras(k):
    for t,f in D[k]:
        if t=='P': o.append(f'\\paragraph{{{f[0]}.}} {tx(f[1])} {ids(f[2])}\n')
        elif t=='T': o.append(f'{tx(f[0])} {ids(f[1])}\n')
        else: print('bad',k,f)
o.append('\\section{The job}');paras('job')
o.append(f'\\input{{parts/book12/people/{s}}} % Who does this job: best-guess charts (user 2026-12-11)\n')
o.append('\\section{A working day}');paras('day')
o.append('\\section{Routes in}');paras('routes')
o.append('''\\begin{omfigure}
\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,
    text width=2.9cm, minimum height=1.0cm}, >=Stealth]''')
pos={}
for i,x,y,t in N: pos[i]=(float(x),float(y));o.append(f'\\node[box] ({i}) at ({x},{y}) {{{tx(t)}}};')
for e in Ed:
    a,b=e.split('>');(xa,ya),(xb,yb)=pos[a],pos[b]
    if xa<xb: q='east','west'
    elif ya>yb: q='south','north'
    else: q='north','south'
    o.append(f'\\draw[->, omCard] ({a}.{q[0]}) -- ({b}.{q[1]});')
o.append(f'\\end{{tikzpicture}}{ids(DC[1])}\n\\par\\smallskip{{\\small {tx(DC[0])}}}\n\\end{{omfigure}}\n')
def tab(spec,head,rs):
    o.append('\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{'+spec+'}\n\\toprule\n'+head+' \\\\\n\\midrule')
    for r in rs: o.append(' & '.join(tx(c) for c in r[:-1])+' \\\\'+ids(r[-1]))
    o.append('\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n')
assert len(RT)==10 and len(CT)==10,(len(RT),len(CT))
tab('@{}l>{\\raggedright\\arraybackslash}X'+K.get('lencol','c')+'>{\\raggedright\\arraybackslash}p{4.4cm}@{}','Country & Usual route (local name) & Length & Entry',RT)
if 'barrier1' in K: o.append('\\FloatBarrier')
o.append('\\section{How selective it is, and where to study}');paras('select')
tab('@{}l>{\\raggedright\\arraybackslash}p{5.6cm}>{\\raggedright\\arraybackslash}X@{}',"Country & "+K.get('schoolhead','School or competition')+" & Places and selectivity",CT)
if 'barrier2' in K: o.append('\\FloatBarrier')
allid=[]
for r in rows:
    for i in r['ledger'].split():
        if i not in allid: allid.append(i)
nE=sum(r['kind']=='E' for r in rows)
o.append('\\section{Pay by experience}\n\\begin{measure}\n'+tx(' '.join(M))+((f' {nE} cells (\\textsf{{E}}) are estimates.' if nE>1 else ' One cell (\\textsf{E}) is an estimate.') if nE else '')+' % ledger: '+', '.join(allid+[(i if ':' in i else pre+':'+i) for i in K.get('measureids','').split()])+'\n\\end{measure}\n')
o.append(f'\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{s}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}\n')
o.append(f"\\paychart{{{s}}}{{Pay of {K['one']} at entry and after 2--3, 5 and 10 years, in thousands of international dollars a\nyear, converted at purchasing-power parity.}}\n");paras('pay')
o.append('\\section{Working conditions}\n\\begin{itemize}');o+=[f'\\item \\textbf{{{f[0]}.}} {tx(f[1])} {ids(f[2])}' for t,f in D['cond']];o.append('\\end{itemize}\n')
top=L[0].split(';');low=L[1].split(';');fr=int(L[2])
o.append('''\\section{Where it leads}
\\begin{omfigure}
\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,
    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]''')
X=['0.0','4.2','8.4','12.6']
for i,t in enumerate(top): o.append(f'\\node[role] (t{i}) at ({X[i]},0) {{{tx(t.strip())}}};')
for i,t in enumerate(low): o.append(f'\\node[lat] (b{i}) at ({X[i]},-2.5) {{{tx(t.strip())}}};')
o.append(' '.join(f'\\draw[->, omCard] (t{i}.east) -- (t{i+1}.west);' for i in range(len(top)-1)))
o.append(f'\\draw[omCard, dashed] (t{fr}.south) -- ({X[fr]},-1.4); \\draw[omCard, dashed] (0,-1.4) -- ({X[len(low)-1]},-1.4);')
o.append('\\foreach \\n in {'+','.join(f'b{i}' for i in range(len(low)))+'} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}')
o.append(f'\\end{{tikzpicture}}{ids(L[3])}\n\\par\\smallskip{{\\small Common moves. Dashed: neighbouring fields.}}\n\\end{{omfigure}}\n');paras('leads')
o.append('\\section{Related careers}\n\\begin{itemize}[nosep]')
for t,f in D['related']:
    ref='' if f[1]=='-' else (' '+f[1] if f[1][0]=='(' else f' (\\cref{{ch:{f[1]}}})')
    o.append(f'\\item \\textbf{{{f[0]}}}{ref}: {tx(f[2])}')
o.append(f'\\end{{itemize}}\n\\label{{ch:{s}:end}}\n')
open(R+f'parts/book12/careers/{s}.tex','w').write('\n'.join(o))
b=K['big5'].split();pl=K['plural'];m=K['reason'].split()
def tri(v): v=int(v);return f'{max(v-20,3)}/{min(v+18,96)}/{v}'
open(R+f'parts/book12/people/{s}.tex','w').write(f'''% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {K['why']}
\\section{{Who does this job}}

\\omBigFiveChart{{{pl}}}{{{', '.join(map(tri,b))}}}

\\omReasoningChart{{{pl}}}{{{pl}}}{{{m[0]}}}{{{m[1]}}}{{{m[2]}}}{{{m[3]}}}
''')
open(R+f'images/book12/ai/batch_{s}.txt','w').write(f"{s}-{K['img']} | 3:2\n{K['prompt']} Landscape format, realistic photograph style, ordinary natural faces, not any real person.\nNo readable text, no screen, no logo or brand.\n")
g=R+f"parts/book12/groups/{K['group']}.tex";t=open(g).read();l=f'\\input{{parts/book12/careers/{s}}}'
if l not in t: open(g,'w').write(re.sub(r'^%\\part',r'\\part',t,flags=re.M).rstrip('\n')+'\n'+l+'\n')
