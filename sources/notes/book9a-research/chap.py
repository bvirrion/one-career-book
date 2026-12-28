"""Write a chapter, its people file, stub prompt and pay CSV from one short source file (python3 chap.py <file.src>, from the repo root).
Source blocks start with a line '=name'. Text lines end with ' %% ids'. The .tex files are the reference afterwards: edits go there."""
import sys,re
src=open(sys.argv[1],encoding='utf8').read()
B={}; k=None
for l in src.split('\n'):
    if l.startswith('=') : k=l[1:].strip(); B[k]=[]
    elif k: B[k].append(l)
g=lambda k:'\n'.join(B.get(k,[])).strip()
def led(t): return re.sub(r'\s*%%\s*(.+)$',r'% ledger: \1',t)
def paras(k):
    out=[]
    for l in g(k).split('\n'):
        l=l.strip()
        if not l: continue
        if l.startswith('* '):
            a,b=l[2:].split('. ',1) if ': ' not in l.split('. ',1)[0] else l[2:].split(': ',1)
            sep='.' if ': ' not in l.split('. ',1)[0] else ':'
            out.append(led('\\item \\textbf{%s%s} %s'%(a,sep,b)))
        elif l.startswith('P '):
            a,b=l[2:].split('. ',1); out.append(led('\\paragraph{%s.} %s'%(a,b)))
        else: out.append(led(l))
    r=''; it=False
    for l in out:
        if l.startswith('\\item'):
            if not it: r+='\\begin{itemize}[nosep]\n'; it=True
            r+=l+'\n'
        else:
            if it: r+='\\end{itemize}\n\n'; it=False
            r+=l+'\n\n'
    if it: r+='\\end{itemize}\n\n'
    return r
h=dict(l.split(': ',1) for l in g('head').split('\n') if ': ' in l)
s=h['slug']; name=h['name']
def tb(x): return x.strip().replace('/','\\\\ ')
# route: "a|b ; c ; d ; e %% ids"
L=g('route').split('\n'); body,ids=L[0].split('%%'); cols=[c.split('|') for c in body.split(';')]
R=[];A=[]
for i,c in enumerate(cols):
    ys={1:[0],2:[0.95,-0.95],3:[1.6,0,-1.6]}[len(c)]
    for j,(y,t) in enumerate(zip(ys,c)): R.append(f'\\node[box] (b{i}{j}) at ({3.4*i:.2f},{y}) {{{tb(t)}}};')
for i in range(len(cols)-1):
    for j in range(len(cols[i])):
        for m in range(len(cols[i+1])):
            if len(cols[i])==1 and len(cols[i+1])>1: A.append(f'\\draw[->, omCard] (b{i}0.east) -- ++(0.3,0) |- (b{i+1}{m}.west);')
            elif len(cols[i])>1 and not (len(cols[i])==3 and j==1): A.append(f'\\draw[->, omCard] (b{i}{j}) -| (b{i+1}{m});')
            else: A.append(f'\\draw[->, omCard] (b{i}{j}) -- (b{i+1}{m});')
route='''\\begin{omfigure}
\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,
    text width=2.35cm, minimum height=1.15cm}, >=Stealth]
'''+'\n'.join(R+A)+'\n\\end{tikzpicture}% ledger: '+ids.strip()+'\n\\par\\smallskip{\\small '+L[1]+'}\n\\end{omfigure}\n'
# lead: line1 four posts, line2 four neighbours, line3 "index %% ids", line4 caption
L=[x for x in g('lead').split('\n') if x.strip()]; m=[tb(x) for x in L[0].split(';')]; n=[tb(x) for x in L[1].split(';')]; fr,ids=L[2].split('%%'); fx=4.0*int(fr)
T=[f'\\node[role] (m{i}) at ({4.0*i:.2f},0) {{{x}}};' for i,x in enumerate(m)]+[f'\\node[lat] (l{i}) at ({4.0*i:.2f},-2.7) {{{x}}};' for i,x in enumerate(n)]
T+=[f'\\draw[->, omCard] (m{i}) -- (m{i+1});' for i in range(len(m)-1)]
T+=[f'\\draw[omCard, dashed] (m{int(fr)}.south) -- ({fx:.2f},-1.5);',f'\\draw[omCard, dashed] (0,-1.5) -- ({4*(len(n)-1)},-1.5);']
T+=[f'\\draw[->, omCard, dashed] ({4.0*i:.2f},-1.5) -- (l{i}.north);' for i in range(len(n))]
lead='''\\begin{omfigure}
\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,
    align=center, text width=2.6cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]
'''+'\n'.join(T)+'\n\\end{tikzpicture}% ledger: '+ids.strip()+'\n\\par\\smallskip{\\small '+L[3]+'}\n\\end{omfigure}\n'
rows=[]
for l in g('rules').split('\n'):
    a,ids=l.split('%%'); rows.append(' & '.join(x.strip() for x in a.split('|'))+' \\\\% ledger: '+ids.strip())
assert len(rows)==10
rules='''\\begin{figure}[!htb]
\\begin{datedfloat}{2026}
{\\footnotesize\\setlength{\\tabcolsep}{3pt}
\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}X>{\\centering\\arraybackslash}p{1.75cm}>{\\raggedright\\arraybackslash}p{4.4cm}@{}}
\\toprule
Country & Usual qualification (local name, English gloss) & Years & Rule or requirement \\\\
\\midrule
'''+'\n'.join(rows)+'''
\\bottomrule
\\end{tabularx}}
\\end{datedfloat}
\\end{figure}
'''
gl=[]
for l in g('glance').split('\n'):
    a,b=l.split(': ',1); t,i=b.split('%%'); gl.append('\\glance{%s}{%s}%% ledger: %s'%(a,t.strip(),i.strip()))
    if a=='Licence': gl.append('\\glance{Pay}{x}')
N='\\Needspace*{0.22\\textheight}\n'
mt,mi=g('measure').split('%%')
art='an' if name[0].lower() in 'aeiou' else 'a'
o=f'''% Profile: {name} (Book 9, half A, written {h['date']}). Facts: sources/ledger/{s}.md and the shared rows named there.
% Codes (not printed): {h['codes']}
\\chapter{{{name[0].upper()+name[1:]}}}\\label{{ch:{s}}}
\\omimg{{book9/ai/{s}-{h['scene']}.jpg}}{{0.82\\linewidth}}{{{h['caption']}}}

\\begin{{ataglance}}
'''+'\n'.join(gl)+f'''
\\end{{ataglance}}

\\section{{The job}}
{paras('job')}
\\input{{parts/book9/people/{s}}} % Who does this job: best-guess charts (user 2026-12-11)

\\section{{A working day}}
{paras('day')}\\section{{Routes in}}
{led(g('routesintro'))}

{route}
{rules}
{paras('routes')}\\section{{How selective it is, and where to study}}
{paras('select')}{N}\\section{{Pay by experience}}
\\begin{{measure}}[what the figures measure]
{mt.strip()}
% ledger: {mi.strip()}
\\end{{measure}}

\\begin{{figure}}[!htb]
\\begin{{datedfloat}}{{2026}}
\\input{{figdata/out/{s}_pay.tex}}
\\end{{datedfloat}}
\\end{{figure}}

\\paychart{{{s}}}{{Fixed pay of {art} {name} at entry and after 2--3, 5 and 10 years, thousands of international dollars a year at purchasing-power parity.}}

{paras('pay')}{N}\\section{{Working conditions}}
{paras('cond')}{N}\\section{{Where it leads}}
{led(g('leadintro'))}

{lead}
{paras('next')}\\section{{Related careers}}
\\begin{{itemize}}[nosep]
'''
for l in g('related').split('\n'):
    a,b=l.split(': ',1); o+='\\item \\textbf{%s}'%a.split(' @')[0]+(' (\\cref{ch:%s})'%a.split(' @')[1] if ' @' in a else '')+': '+b+'\n'
o+='\\end{itemize}%\n\\label{ch:'+s+':end}\n'
open(f'parts/book9/careers/{s}.tex','w',encoding='utf8').write(o)
pl=h['plural']; b5=h['big5']; r=h['reason'].split()
open(f'parts/book9/people/{s}.tex','w',encoding='utf8').write(f'''% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {h['why']}
\\section{{Who does this job}}

\\omBigFiveChart{{{pl}}}{{{b5}}}

\\omReasoningChart{{{pl.replace('mergers and acquisitions',chr(77)+chr(92)+'&A')}}}{{{pl.replace('mergers and acquisitions',chr(77)+chr(92)+'&A')}}}{{{r[0]}}}{{{r[1]}}}{{{r[2]}}}{{{r[3]}}}
''')
open(f'images/book9/ai/batch_{s}.txt','w',encoding='utf8').write(f"{s}-{h['scene']} | 3:2\n{h['prompt']} Realistic; ordinary natural faces, not any real person, no readable text, no logo.\n")
c=['cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method']
for l in g('csv').split('\n'):
    if l.strip(): c.append(l.strip())
open(f'data/pay/{s}.csv','w',encoding='utf8').write('\n'.join(c)+'\n')
open(f'sources/ledger/{s}.md','w',encoding='utf8').write(f"# Ledger --- {name} (prefix `{h['prefix']}`), Book 9 half A, written {h['date']}\n\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n{g('sources')}\n\n## Rows\n\n| id | claim | value | unit | source | accessed |\n|---|---|---|---|---|---|\n{g('rows')}\n")
print('written',s)
