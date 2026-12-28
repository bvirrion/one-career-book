#!/usr/bin/env python3
"""mktex.py <src> <no>: compact source -> parts/book12/careers/<slug>.tex (written by hand in compact form, expanded here)."""
import sys,re,textwrap
src,no=sys.argv[1:3]
L=open(src,encoding='utf-8').read().split('\n')
out=[];mode=None;slug='';title=''
def f(l): return [x.strip() for x in l[2:].split(' | ')]
def wrap(t): return textwrap.fill(t,130,break_long_words=False,break_on_hyphens=False)
def led(t,ids): return wrap(t)+' % ledger: '+ids
def close():
    global mode
    if mode=='G': out.append('\\end{ataglance}\n')
    if mode=='I': out.append('\\end{itemize}\n')
    if mode in('R','T'): out.append('\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n')
    if mode=='C': out.append('\\end{itemize}\n\\label{ch:%s:end}\n'%slug)
    mode=None
BOX="""\\begin{omfigure}
\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,
    text width=2.9cm, minimum height=1.0cm}, >=Stealth]"""
for l in L:
    if not l.strip(): continue
    k=l[:2] if len(l)>1 else l+' '
    if k=='H ':
        slug,pre,title,codes,shared=f(l)
        out.append(f"% Profile: {title[0].lower()+title[1:]} (Book 12, half A, no. {no}, written 2026-12-23, stint 2). Facts: sources/ledger/{slug}.md ({pre});\n% shared rows: {shared}.\n% Codes (not printed): {codes}.\n\\chapter{{{title}}}\\label{{ch:{slug}}}")
    elif k=='M ':
        w,c=f(l); out.append(f"\\omimg{{book12/ai/{slug}-{w}.jpg}}{{0.72\\linewidth}}{{{c}}}\n")
    elif k=='G ':
        if mode!='G': close(); out.append('\\begin{ataglance}'); mode='G'
        a,t,i=f(l); out.append(f"\\glance{{{a}}}{{{t}}}% ledger: {i}")
    elif k=='S ':
        close(); s=l[2:].strip()
        out.append(f"\\section{{{s}}}")
        if s=='Pay by experience': pass
    elif k=='W ': close(); out.append(f"\\input{{parts/book12/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)\n")
    elif k=='X ': close(); t,i=f(l); out.append(led(t,i)+'\n')
    elif k=='P ': close(); a,t,i=f(l); out.append(led(f"\\paragraph{{{a}}} {t}",i)+'\n')
    elif k=='I ':
        if mode!='I': close(); out.append('\\begin{itemize}'); mode='I'
        a,t,i=f(l); out.append(led(f"\\item \\textbf{{{a}}} {t}",i))
    elif k=='D ':   # diagram: raw nodes/draws ; caption ; ids
        close(); body,cap,i=f(l)
        out.append(BOX); 
        for s in body.split(' ;; '):
            m=re.match(r'^(\w+)@([-\d.]+,[-\d.]+) (.*)$',s)
            if m: out.append(f"\\node[box] ({m[1]}) at ({m[2]}) {{{m[3]}}};"); continue
            for e in s.split():
                m=re.match(r'^(\w+)\.(\w+)>(\w+)\.(\w+)$',e); out.append(f"\\draw[->, omCard] ({m[1]}.{m[2]}) -- ({m[3]}.{m[4]});")
        out.append(f"\\end{{tikzpicture}}% ledger: {i}\n\\par\\smallskip{{\\small {cap}}}\n\\end{{omfigure}}\n")
    elif k=='L ':   # where it leads: 4 roles / index / 4 laterals ; caption ; ids
        close(); body,cap,i=f(l); r,ix,b=body.split(' // '); r=r.split(' ; '); b=b.split(' ; '); ix=int(ix); xs=['0.0','4.2','8.4','12.6']
        out.append("""\\begin{omfigure}
\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,
    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]""")
        for j,t in enumerate(r): out.append(f"\\node[role] (t{j}) at ({xs[j]},0) {{{t}}};")
        for j,t in enumerate(b): out.append(f"\\node[lat] (b{j}) at ({xs[j]},-2.5) {{{t}}};")
        for j in range(3): out.append(f"\\draw[->, omCard] (t{j}.east) -- (t{j+1}.west);")
        out.append(f"""\\draw[omCard, dashed] (t{ix}.south) -- ({xs[ix]},-1.4); \\draw[omCard, dashed] (0,-1.4) -- (12.6,-1.4);
\\foreach \\n in {{b0,b1,b2,b3}} {{\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}}
\\end{{tikzpicture}}% ledger: {i}
\\par\\smallskip{{\\small {cap}}}
\\end{{omfigure}}
""")
    elif k=='R ':
        if mode!='R':
            close(); mode='R'
            out.append("""\\begin{figure}[!htb]
\\begin{datedfloat}{2026}
{\\footnotesize\\setlength{\\tabcolsep}{3pt}
\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.6cm}@{}}
\\toprule
Country & Usual route (local name) & Length & Entry \\\\
\\midrule""")
        c,a,b,d,i=f(l); out.append(f"{c} & {a} & {b} & {d} \\\\% ledger: {i}")
    elif k=='T ':
        if mode!='T':
            close(); mode='T'
            out.append("""\\begin{figure}[!htb]
\\begin{datedfloat}{2026}
{\\footnotesize\\setlength{\\tabcolsep}{3pt}
\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}p{5.8cm}>{\\raggedright\\arraybackslash}X@{}}
\\toprule
Country & School or competition & Places and selectivity \\\\
\\midrule""")
        c,a,b,i=f(l); out.append(f"{c} & {a} & {b} \\\\% ledger: {i}")
    elif k=='E ':   # measure box + table + chart ; text ; caption ; extra ids. NE replaced by the number of E cells
        close(); t,cap,i=f(l)
        import csv
        rows=list(csv.DictReader(open(f'data/pay/{slug}.csv',encoding='utf-8')))
        ne=sum(r['kind']=='E' for r in rows); ids=[]
        for r in rows:
            for x in r['ledger'].split():
                if x not in ids: ids.append(x)
        for x in i.split(', '):
            if x and x!='-' and x not in ids: ids.append(x)
        t=t.replace('NE',str(ne))
        out.append('\\begin{measure}\n'+led(t,', '.join(ids))+'\n\\end{measure}\n')
        out.append(f"\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{slug}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}\n")
        out.append(wrap(f"\\paychart{{{slug}}}{{{cap}}}")+'\n')
    elif k=='C ':
        if mode!='C': close(); out.append('\\begin{itemize}[nosep]'); mode='C'
        a,ref,t=f(l)
        if ref.startswith('Book'): out.append(f"\\item \\textbf{{{a}}} ({ref}): {t}")
        elif ref=='12B': out.append(f"\\item \\textbf{{{a}}}: {t} % other half of Book 12")
        else: out.append(f"\\item \\textbf{{{a}}}%REF:{ref}\n: {t}")
    else: sys.exit('bad line: '+l[:80])
close()
open(f'parts/book12/careers/{slug}.tex','w',encoding='utf-8').write('\n'.join(out).rstrip('\n')+'\n')
for l in L:
    if l[:2] in('D ','L '):
        for seg in re.split(r'\\\\| ;; | ; | // ',l[2:].split(' | ')[0]):
            seg=re.sub(r'^\s*\w+@[-\d.,]+ ','',seg).strip()
            if len(seg)>21 and '>' not in seg: print('LONG NODE LINE',len(seg),seg)
print(slug,'written')
