#!/usr/bin/env python3
r"""gen.py slug: parts/book2/careers/<slug>.tex from the short form sources/notes/book2-research/src/<slug>.txt (writer's helper).
Lines: "@title T", "@img width | caption", "@note text" (top comment), "@g Field | text | ids", "@sec Title", "@people",
"P Title. | text | ids", "T text | ids" (plain paragraph), "* text | ids" (list item; consecutive ones form a list),
"@route any | sec | tr | sch | op | al | sv | caption | ids", "@rt" then "Country | route | length | entry | ids" rows,
"@st" then "Country | where | how | ids" rows, "@pay plural noun", "@map g|op|st|sv|sm|qc|sa|ow|y1..y7| caption noun | ids"
(names starting with ~ are sideways moves, dashed), "R text" (related). Blank line = end of a table or list. Generated files may then be edited by hand:
the .tex is the master once the career is closed."""
import sys
R="/home/bvirrion/repositories/one-course/one-career-book/"
s=sys.argv[1]; L=open(R+f"sources/notes/book2-research/src/{s}.txt").read().split("\n")
o=[]; title=""; notes=[]; mode=None; glance=[]; img=""
led=lambda i: " % ledger: "+", ".join(i.replace(","," ").split())
NAMES={"fr":"France","nl":"the Netherlands","es":"Spain","pt":"Portugal","br":"Brazil","in":"India","id":"Indonesia","sa":"Saudi Arabia","us":"the United States","uk":"the United Kingdom"}
def payline(slug):
    """At a glance: lowest and highest pay at entry and after ten years, from the dollar file; 'estimate' where the kind is E."""
    import csv
    led={(r["cc"],r["point"]):r["ledger"].split()[0] for r in csv.DictReader(open(f"data/pay/{slug}.csv"))}
    U=[(r[0],r[1],int(float(r[2])),int(float(r[3])),r[4]) for r in csv.reader(open(f"figdata/out/{slug}_usd.csv")) if r[0] in NAMES]
    ids=[]; out=[]
    for pt in ("0","10"):
        R=[r for r in U if r[1]==pt]; lo=min(R,key=lambda r:r[2]+r[3]); hi=max(R,key=lambda r:r[2]+r[3]); w=[]
        for r in (lo,hi):
            m=f"\\usd{{{r[2]}}}" if r[2]==r[3] else f"between \\usd{{{r[2]}}} and \\usd{{{r[3]}}}"
            w.append(f"{m} ({NAMES[r[0]]}{', estimate' if r[4]=='E' else ''})"); ids.append(led[(r[0],pt)])
        out.append(f"from {w[0]} to {w[1]}")
    return f"Gross, a year, in US dollars at 2025 exchange rates: at entry {out[0]}; after 10 years {out[1]}.",", ".join(dict.fromkeys(ids))

def cut(x,n): 
    p=[a.strip() for a in x.split(" | ")]
    if len(p)!=n: sys.exit(f"FIELDS {len(p)} not {n}: {x[:90]}")
    return p
def close():
    global mode
    if mode=="list": o.append("\\end{itemize}\n")
    if mode=="rel": o.append("\\end{itemize}")
    if mode in("rt","st"): o.append("\\bottomrule\n\\end{tabularx}\\par}\n\\end{datedfloat}\n\\end{figure}\n")
    mode=None
BX=r"""\begin{omfigure}
\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!8, rounded corners=2pt, font=\footnotesize,
    text width=2.8cm, align=center, minimum height=1.0cm, inner sep=3pt}, >=Stealth]
\node[box] (any) at (0,-1.1) {%s};
\node[box] (sec) at (0,1.1) {%s};
\node[box] (tr) at (4.6,-1.1) {%s};
\node[box] (sch) at (4.6,1.1) {%s};
\node[box] (op) at (9.2,0) {%s};
\node[box] (al) at (13.5,1.1) {%s};
\node[box] (sv) at (13.5,-1.1) {%s};
\draw[->, omCard, thick] (any.east) -- (tr.west);
\draw[->, omCard, thick] (sec.east) -- (sch.west);
\draw[->, omCard, thick] (tr.east) -- (op.south west);
\draw[->, omCard, thick] (sch.east) -- (op.north west);
\draw[->, omCard, thick] (op.north east) -- (al.west);
\draw[->, omCard, thick] (op.south east) -- (sv.west);
\end{tikzpicture}
\par\smallskip{\small %s}
\end{omfigure}
"""
def lx(p):
    """linear route: five steps, caption"""
    x=[0,3.4,6.8,10.2,13.6]; t=r"""\begin{omfigure}
\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!8, rounded corners=2pt, font=\footnotesize,
    text width=2.5cm, align=center, minimum height=1.15cm, inner sep=3pt}, >=Stealth]
"""
    for i in range(5): t+=f"\\node[box] (s{i}) at ({x[i]},0) {{{p[i]}}};\n"
    for i in range(4): t+=f"\\draw[->, omCard, thick] (s{i}.east) -- (s{i+1}.west);\n"
    return t+"\\end{tikzpicture}\n\\par\\smallskip{\\small "+p[5]+"}\n\\end{omfigure}\n"
def mp(p):
    st=lambda x:("lat" if x.startswith("~") else "role",x.lstrip("~"))
    pos=dict(g="0,0",op="4.7,0",st="9.4,0",sv="13.6,0",sm="0,-1.6",qc="4.7,-1.6",sa="9.4,-1.6",ow="13.6,-1.6")
    t=r"""\begin{omfigure}
\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!8, rounded corners=2pt, font=\footnotesize,
    text width=2.8cm, align=center, minimum height=0.95cm, inner sep=2pt},
    lat/.style={role, fill=white, dashed}, >=Stealth, yrs/.style={font=\scriptsize, fill=white, inner sep=1pt}]
"""
    for k,x in zip(pos,p[:8]): a,b=st(x); t+=f"\\node[{a}] ({k}) at ({pos[k]}) {{{b}}};\n"
    for (a,b),y in zip((("g","op"),("op","st"),("st","sv"),("op","sm"),("op","qc"),("op","sa"),("st","ow")),p[8:15]): t+=f"\\draw[->, omCard, thick] ({a}) -- node[yrs] {{{y}}} ({b});\n"
    return t+r"""\end{tikzpicture}
\par\smallskip{\small Where """+p[15]+r""" come from and go. The years are this book's orders of magnitude, without a
source; dashed boxes are sideways moves.}
\end{omfigure}
"""
for l in L:
    if not l.strip():
        close(); continue
    if mode in("rt","st"):
        p=cut(l.replace(" & "," | "),5 if mode=="rt" else 4); o.append(" & ".join(p[:-1])+" \\\\"+led(p[-1])); continue
    k,_,x=l.partition(" ")
    if mode=="list" and k!="*": close()
    if k=="@title": title=x
    elif k=="@note": notes.append("% "+x)
    elif k=="@img": w,c=cut(x,2); img=f"\\omimg{{book2/ai/{s}-main.jpg}}{{{w}\\linewidth}}{{{c}}}\n"
    elif k=="@g":
        a,b,c=cut(x,3)
        if b=="PAYLINE": b,c=payline(sys.argv[1])
        glance.append(f"\\glance{{{a}}}{{{b}}}"+led(c))
    elif k=="@sec":
        if x=="Pay by experience": o.append("\\needspace{17\\baselineskip}")
        o.append(f"\\section{{{x}}}\n")
    elif k=="@people": o.append(f"\\input{{parts/book2/people/{s}}} % Who does this job: best-guess charts (user 2026-12-12)\n")
    elif k=="P": a,b,c=cut(x,3); o.append(f"\\paragraph{{{a}}} {b}"+led(c)+"\n")
    elif k=="T": b,c=cut(x,2); o.append(b+led(c)+"\n")
    elif k=="M": b,c=cut(x,2); o.append("\\begin{measure}\n"+b+led(c)+"\n\\end{measure}\n")
    elif k=="*":
        if mode!="list": o.append("\\begin{itemize}[nosep]"); mode="list"
        b,c=cut(x,2); o.append("\\item "+b+led(c))
    elif k=="@route": p=cut(x,9); o.append(BX%tuple(p[:8])+led(p[8]).strip()+"\n")
    elif k in("@rt","@st"):
        mode=k[1:]; col="l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}X" if mode=="rt" else "l>{\\raggedright\\arraybackslash}X>{\\raggedright\\arraybackslash}X"
        h="Country & Usual route (local name) & Length & Entry" if mode=="rt" else "Country & Where the job is learnt & How places are given, with the figures found"
        o.append("\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}"+col+"@{}}\n\\toprule\n"+h+" \\\\\n\\midrule")
    elif k=="@pay": o.append(f"\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{s}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}\n\n\\paychart{{{s}}}{{Gross pay of {x} by years of experience, at purchasing-power parity (PPP), thousands of\ninternational dollars a year; the midpoint of a range is shown. The table above gives local currency and US dollars at\nmarket exchange rates.}}\n")
    elif k=="@line": p=cut(x,7); o.append(lx(p)+led(p[6]).strip()+"\n")
    elif k=="@map": p=cut(x,17); o.append(mp(p)+led(p[16]).strip()+"\n")
    elif k=="R":
        if mode!="rel": o.append("\\begin{itemize}[nosep]"); mode="rel"
        o.append("\\item "+x)
    else: sys.exit("LINE? "+l[:80])
close()
bar="% "+"="*76
H=[bar,f"% Profile: {title[0].lower()+title[1:]} (slug {s}), Book 2, written 2026-12-22."]+notes+[bar,f"\\chapter{{{title}}}\\label{{ch:{s}}}\n",img,"\\begin{ataglance}"]+glance+["\\end{ataglance}\n"]
open(R+f"parts/book2/careers/{s}.tex","w").write("\n".join(H+o)+f"\n\\label{{ch:{s}:end}}\n")
