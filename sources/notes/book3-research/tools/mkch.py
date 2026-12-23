"""mkch.py <spec> : writes ledger, pay csv, people, prompt, chapter of one career from a compact spec."""
import sys,re,subprocess,csv,os
R='/home/bvirrion/repositories/one-course/one-career-book/'; HERE=os.path.dirname(os.path.abspath(__file__))
D='2026-12-22'
CN={'fr':'France','nl':'Netherlands','es':'Spain','pt':'Portugal','br':'Brazil','in':'India','id':'Indonesia','sa':'Saudi Arabia','us':'United States','uk':'United Kingdom'}
sec={}; cur=None
for l in open(sys.argv[1]).read().split('\n'):
    m=re.match(r'^@@(\w+)\s*(.*)$',l)
    if m: cur=m[1]; sec[cur]=[m[2]] if m[2] else []
    elif cur: sec[cur].append(l)
g=lambda k:'\n'.join(sec.get(k,[])).strip('\n')
slug=g('slug'); title=g('title'); px=g('prefix'); job=g('job_en')   # job_en: article + name, e.g. "a care assistant"
low=re.sub(r'^an? ','',job)
def ids(s): return ', '.join(x if ':' in x else px+':'+x for x in s.replace(',',' ').split())
def esc(t): return t
def para(txt):
    out=[]; items=[]; sep=False
    def flush():
        nonlocal items
        if items: out.append('\\begin{itemize}'+('[nosep]' if nosep else '')+'\n'+'\n'.join(items)+'\n\\end{itemize}'); items=[]
    for l in txt.split('\n'):
        l=l.rstrip()
        if not l: continue
        m=re.match(r'^(.*?)\s*\{\{([^}]*)\}\}$',l); body,led=(m[1],' % ledger: '+ids(m[2])) if m else (l,'')
        if body.startswith('- '):
            b,_,t=body[2:].partition(': '); items.append(f'\\item \\textbf{{{b}{":" if nosep else "."}}} {t}{led}' ); continue
        flush()
        if body.startswith('P '):
            h,_,t=body[2:].partition(' :: '); out.append(f'\\paragraph{{{h}}} {t}{led}')
        else: out.append(body+led)
    flush(); return '\n\n'.join(out)
nosep=True
# ledger
srcs=[l for l in sec.get('sources',[]) if l.strip()]; rows=[l for l in sec.get('rows',[]) if l.strip()]
L=[f'# Ledger --- {slug} (prefix `{px}`), Book 3, written {D}','',f'Facts printed in `parts/book3/careers/{slug}.tex`. Shared rows: {g("shared")}. Pages read on {D}. {g("lednote")}','','## Sources','','| key | source | URL |','|---|---|---|']
L+=['| '+' | '.join(x.strip() for x in l.split('|'))+' |' for l in srcs]
L+=['','## Rows','','| id | claim | value | unit | source | accessed |','|---|---|---|---|---|---|']
for l in rows:
    f=[x.strip() for x in l.split('|')]; assert len(f)==5,(len(f),l); L.append(f'| {px}:{f[0]} | {f[1]} | {f[2]} | {f[3]} | {f[4]} | {D} |')
open(R+f'sources/ledger/{slug}.md','w').write('\n'.join(L)+'\n')
# pay
spec=re.sub(r'(?m)^(\S+ \S+ [OSAGRE]) ([^|\n]*)',lambda m:m[1]+' '+ids(m[2]).replace(',',''),g('pay'))
subprocess.run([sys.executable,HERE+'/mk.py',slug],input=spec,text=True,check=True)
r=subprocess.run([sys.executable,'tools/pay_table.py',slug],cwd=R,text=True,capture_output=True); print((r.stdout+r.stderr).strip()[-600:])
# people
pl=[x for x in g('people').split('\n') if x.strip()]
pn=pl[0]
open(R+f'parts/book3/people/{slug}.tex','w').write(f"""% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {pl[3]}
\\section{{Who does this job}}

\\omBigFiveChart{{{pn}}}{{{pl[1]}}}

\\omReasoningChart{{{pn}}}{{{pn}}}{pl[2]}
""")
im=[x for x in g('img').split('\n') if x.strip()]; stem=im[0]
open(R+f'images/book3/ai/batch_{slug}.txt','w').write(f'{stem} | 3:2\n{im[2]} Realistic; ordinary natural faces, not any real person, no readable text, no logo.\n')
# usd glance
import collections
U=collections.defaultdict(dict)
for r in csv.DictReader(open(R+f'figdata/out/{slug}_usd.csv')): U[r.get('point') or r['point']][r['cc']]=r
kind={}
for r in csv.DictReader(open(R+f'data/pay/{slug}.csv')): kind[(r['cc'],r['point'])]=(r['kind'],(r['ledger'] or '').split())
def rng(pt):
    v=[]
    for cc,r in U[pt].items():
        v.append((float(r['usd_low']),float(r['usd_high']),cc))
    a=min(v); b=max(v,key=lambda x:x[1])
    f=lambda x,cc:f'\\usd{{{int(round(x))}}}',; e=lambda cc:', estimate' if kind[(cc,pt)][0]=='E' else ''
    return a,b,e
if len(U):
    a,b,e=rng('0'); c,d,e2=rng('10')
    T={'nl':'the Netherlands','us':'US','uk':'UK'}
    n=lambda cc:{'nl':'Netherlands','us':'US','uk':'UK'}.get(cc,CN[cc])
    pay=f"Entry from \\usd{{{round(a[0])}}} a year ({n(a[2])}{e(a[2])}) to \\usd{{{round(b[1])}}} ({n(b[2])}{e(b[2])}); at 10 years \\usd{{{round(c[0])}}} ({n(c[2])}{e2(c[2])}) to \\usd{{{round(d[1])}}} ({n(d[2])}{e2(d[2])})."
    li=[]
    for cc,pt in ((a[2],'0'),(b[2],'0'),(c[2],'10'),(d[2],'10')): li+= [x for x in kind[(cc,pt)][1] if x not in li]
    payled=', '.join(li)
# chapter
gl=[]
for l in g('glance').split('\n'):
    m=re.match(r'^(.*?):\s*(.*?)\s*\{\{([^}]*)\}\}$',l)
    if m[1]=='Hours': gl.append(f'\\glance{{Pay}}{{{pay}}}% ledger: {payled}')
    gl.append(f'\\glance{{{m[1]}}}{{{m[2]}}}% ledger: {ids(m[3])}')
O=[f'% Profile: {low} (Book 3, rulings 13-14, written {D}). Facts: sources/ledger/{slug}.md and the shared rows named there.',f'% Codes (not printed): {g("codes")}.',f'\\chapter{{{title}}}\\label{{ch:{slug}}}',f'\\omimg{{book3/ai/{stem}.jpg}}{{0.82\\linewidth}}{{{im[1]}}}','','\\begin{ataglance}']+gl+['\\end{ataglance}','','\\section{The job}']
nosep=True; O.append(para(g('job'))); O+=['',f'\\input{{parts/book3/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)','','\\section{A working day}',para(g('day')),'','\\section{Routes in}',para(g('routes')),'']
f=[x.strip() for x in g('fig').split('\n') if x.strip()]  # start / top / bottom / mid / end / caption / ledger
fig=r"""\begin{omfigure}
\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize, align=center,
    text width=2.35cm, minimum height=1.15cm}, >=Stealth]
\node[box] (b0) at (0,-0.9) {%s};
\node[box] (b1) at (3.4,0) {%s};
\node[box] (b4) at (3.4,-1.8) {%s};
\node[box] (b2) at (6.8,-0.9) {%s};
\node[box] (b3) at (10.2,-0.9) {%s};
\draw[->, omCard] (b0) |- (b1); \draw[->, omCard] (b0) |- (b4);
\draw[->, omCard] (b1) -| (b2); \draw[->, omCard] (b4) -| (b2); \draw[->, omCard] (b2) -- (b3);
\end{tikzpicture}%% ledger: %s
\par\smallskip{\small %s}
\end{omfigure}""" % (*[x.replace('/','\\\\ ') for x in f[:5]],ids(f[6]),f[5])
O+=[fig,'','\\begin{figure}[!htb]','\\begin{datedfloat}{2026}','{\\footnotesize\\setlength{\\tabcolsep}{3pt}','\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.2cm}@{}}','\\toprule','Country & Usual qualification (local name, English gloss) & Years & Rule or requirement \\\\','\\midrule']
tb=[l for l in g('table').split('\n') if l.strip()]; assert len(tb)==10,len(tb)
for l in tb:
    x=[y.strip() for y in l.split('|')]; assert len(x)==5,l
    O.append(f'{CN[x[0]]} & {x[1]} & {x[2]} & {x[3]} \\\\% ledger: {ids(x[4])}')
O+=['\\bottomrule','\\end{tabularx}}','\\end{datedfloat}','\\end{figure}','',para(g('move')),'','\\section{How selective it is, and where to study}',para(g('select')),'','\\Needspace*{0.25\\textheight}','\\section{Pay by experience}','\\begin{measure}[what the figures measure]']
m=re.match(r'^(.*?)\s*\{\{([^}]*)\}\}$',g('measure'),re.S); O+=[m[1],'% ledger: '+ids(m[2]),'\\end{measure}','','\\begin{figure}[!htb]','\\begin{datedfloat}{2026}',f'\\input{{figdata/out/{slug}_pay.tex}}','\\end{datedfloat}','\\end{figure}','',f'\\paychart{{{slug}}}{{Base pay of {g("paywho") or job} at entry and after 2--3, 5 and 10 years, thousands of international dollars a year at purchasing-power parity.}}','',para(g('paytext')),'','\\Needspace*{0.2\\textheight}','\\section{Working conditions}']
nosep=False; O.append(para(g('cond'))); nosep=True
q=[x.strip().replace('/','\\\\ ') for x in g('map').split('\n') if x.strip()]
mp=r"""\begin{omfigure}
\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\footnotesize,
    align=center, text width=2.6cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]
\node[role] (m0) at (0,0) {%s};
\node[role] (m1) at (4,0) {%s};
\node[role] (m2) at (8,0) {%s};
\node[role] (m3) at (12,0) {%s};
\node[lat] (l0) at (0,-2.8) {%s};
\node[lat] (l1) at (4,-2.8) {%s};
\node[lat] (l2) at (8,-2.8) {%s};
\node[lat] (l3) at (12,-2.8) {%s};
\draw[->, omCard] (m0) -- (m1);
\draw[->, omCard] (m1) -- (m2);
\draw[->, omCard] (m2) -- (m3);
\draw[omCard, dashed] (m1.south) -- (4,-1.6);
\draw[omCard, dashed] (0,-1.6) -- (12,-1.6);
\draw[->, omCard, dashed] (0,-1.6) -- (l0.north);
\draw[->, omCard, dashed] (4,-1.6) -- (l1.north);
\draw[->, omCard, dashed] (8,-1.6) -- (l2.north);
\draw[->, omCard, dashed] (12,-1.6) -- (l3.north);
\end{tikzpicture}%% ledger: %s
\par\smallskip{\small The usual moves of %s; dashed: neighbouring work.}
\end{omfigure}""" % (*q[:8],ids(q[8]),job)
O+=['','\\section{Where it leads}',para(g('lead')),'',mp,'',para(g('leadtext')),'','\\section{Related careers}','\\begin{itemize}[nosep]']
rl=[l for l in g('related').split('\n') if l.strip()]
for l in rl[:-1]:
    a_,b_,c_=[x.strip() for x in l.split('|')]
    ok=b_ and b_!='-' and os.path.exists(R+f'parts/book3/careers/{b_}.tex')
    O.append(f'\\item \\textbf{{{a_}}}'+(f' (\\cref{{ch:{b_}}})' if ok else '')+f': {c_}.')
O+=['\\end{itemize}% ledger: '+ids(rl[-1]),f'\\label{{ch:{slug}:end}}']
t='\n'.join(O)+'\n'
open(R+f'parts/book3/careers/{slug}.tex','w').write(t)
# checks
own=set(re.findall(r'^\| ('+px+r':[\w-]+) ',open(R+f'sources/ledger/{slug}.md').read(),re.M))
alll=set(); 
import glob
for p in glob.glob(R+'sources/ledger/*.md'): alll|=set(re.findall(r'^\| ([A-Za-z0-9]+:[\w.-]+) ',open(p).read(),re.M))
used=set(re.findall(r'([A-Za-z][A-Za-z0-9]*:[A-Za-z][\w-]*)',' '.join(re.findall(r'% ledger: (.*)',t))))|{x for r in csv.DictReader(open(R+f'data/pay/{slug}.csv')) for x in (r['ledger'] or '').split()}
print('missing rows:',sorted(used-alll)); print('unused own rows:',sorted(own-used)); print('nodata',t.count('\\nodata'),'pay glance:',pay)
r=subprocess.run([sys.executable,'tools/ai_stubs.py'],cwd=R,text=True,capture_output=True); print(r.stdout.strip()[-90:])
r=subprocess.run([sys.executable,'tools/profile_size.py','3'],cwd=R,text=True,capture_output=True); print([l for l in r.stdout.split('\n') if slug in l or ' THIN' in l and 'profiles' in l])
r=subprocess.run([sys.executable,'tools/check_ledger.py'],cwd=R,text=True,capture_output=True); print([l for l in r.stdout.split('\n') if 'book3' in l or slug in l])
