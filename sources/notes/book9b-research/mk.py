#!/usr/bin/env python3
"""mk.py <slug>: writes parts/book9/careers/<slug>.tex, people/<slug>.tex and images/book9/ai/batch_<slug>.txt from the
compact text chap/<slug>.txt; run after gen.py <slug>. Text after '%%' = ledger ids ('.x' = own prefix). Shorthands:
_word_ = \\loc, EUR/USD/GBP/INR/BRL/IDR/SAR followed by digits without space = money macro, 5% = 5~\\%, {{slug}} = \\cref."""
import re, sys, os
R = '/home/bvirrion/repositories/one-course/one-career-book'; N = R + '/sources/notes/book9b-research'
s = sys.argv[1]
prog = open(R + '/sources/BOOK9B_PROGRESS.md').read()
no, P = re.search(r'\| (\d+) \| [^|]* \| ' + re.escape(s) + r' \| (\w+) \|', prog).groups()
n = int(no); grp = 'operations' if n <= 6 else 'accounting-and-audit' if n <= 26 else 'insurance-and-valuation'
def ids(t):
    return ', '.join((P + ':' + x[1:]) if x.startswith('.') else x for x in t.replace(',', ' ').split())
def fmt(t):
    t = re.sub(r'(?<![\w\\])(EUR|USD|GBP|INR|BRL|IDR|SAR)(\d[\d.]*\d|\d)', lambda m: '\\' + m[1].lower() + '{' + m[2] + '}', t)
    t = re.sub(r'(\d) ?%', r'\1~\\%', t)
    t = re.sub(r'(?<![\w\\{/])_([^_\n]+?)_(?!\w)', r'\\loc{\1}', t)
    t = re.sub(r'\{\{([\w-]+)\}\}', r'\\cref{ch:\1}', t)
    return re.sub(r'(?<!\\)&', r'\\&', t)
def cut(l):
    a, _, b = l.partition('%%'); return fmt(a.strip()), ids(b)
L = [l.rstrip() for l in open(f'{N}/chap/{s}.txt').read().split('\n')]
H = {}; O = []; sec = None; T = None; items = False; img = []
def led(b): return f' % ledger: {b}' if b else ''
def wrap(t, b):
    import textwrap
    x = textwrap.wrap(t, 150, break_long_words=False, break_on_hyphens=False); x[-1] += led(b); return '\n'.join(x)
def end():
    global T, items
    if items: O.append('\\end{itemize}\n'); items = False
    if T: O.append('\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n'); T = None
BOX = '''\\node[box] (a) at (0,0) {%s};
\\node[box] (b) at (4.2,1.2) {%s};
\\node[box] (c) at (4.2,-1.2) {%s};
\\node[box] (d) at (8.4,0) {%s};
\\node[box] (e) at (12.6,0) {%s};
\\draw[->, omCard] (a.east) -- (b.west); \\draw[->, omCard] (a.east) -- (c.west);
\\draw[->, omCard] (b.east) -- (d.west); \\draw[->, omCard] (c.east) -- (d.west); \\draw[->, omCard] (d.east) -- (e.west);'''
def nd(x): return re.sub(r' */ *', r'\\\\ ', fmt(x.strip()))
meas = open(f'{N}/specs/{s}.measure').read().strip()
for l in L:
    if l.startswith('@'):
        k, _, v = l[1:].partition(' '); H[k] = v
        if k == 'glance0': pass
        continue
    if l.startswith('IMG '): img.append(l[4:]); continue
    if l.startswith('G '):
        k, _, v = l[2:].partition('|'); a, b = cut(v)
        if 'g' not in H: H['g'] = 1; O.append('\\begin{ataglance}')
        O.append(f'\\glance{{{k.strip()}}}{{{a}}}% ledger: {b}'); continue
    if l.startswith('# '):
        end()
        if H.get('g') == 1: O.append('\\end{ataglance}\n'); H['g'] = 2
        if l[2:] == 'PEOPLE': O.append(f'\\input{{parts/book9/people/{s}}} % Who does this job: best-guess charts (user 2026-12-11)\n'); continue
        O.append(f'\\section{{{l[2:]}}}'); continue
    if not l.strip(): continue
    if l.startswith('T '):   # table row
        end() if items else None
        c, b = l[2:].partition('%%')[0].split('|'), ids(l.partition('%%')[2])
        c = [fmt(x.strip()) for x in c]
        if T is None:
            T = len(c)
            O.append('\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}')
            if T == 4: O.append('\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.4cm}@{}}\n\\toprule\nCountry & Usual route (local name) & Length & Entry \\\\\n\\midrule')
            else: O.append('\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}p{5.6cm}>{\\raggedright\\arraybackslash}X@{}}\n\\toprule\nCountry & School & Places and selectivity \\\\\n\\midrule')
        O.append(' & '.join(c) + f' \\\\% ledger: {b}'); continue
    if T: end()
    if l.startswith('- '):
        if not items: O.append('\\begin{itemize}' + ('[nosep]' if '%%' not in l else '')); items = True
        a, b = cut(l[2:]); a = re.sub(r'^\*(.+?)\*', r'\\textbf{\1}', a); O.append('\\item ' + wrap(a, b)); continue
    if items: end()
    if l == 'MEASURE': continue
    if l.startswith('M '):
        a, _ = cut(l[2:]); O.append('\\begin{measure}\n' + wrap(a, meas) + '\n\\end{measure}\n')
        O.append(f'\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{s}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}\n')
        O.append(f'\\paychart{{{s}}}{{Pay of {H["a"]} at entry and after 2--3, 5 and 10 years, in thousands of international dollars a\nyear, converted at purchasing-power parity.}}\n'); continue
    if l.startswith('ROUTE '):   # a | b | c | d | e | caption   (c empty: straight line of four)
        x, b = l[6:].partition('%%')[0].split('|'), ids(l.partition('%%')[2])
        head = '\\begin{omfigure}\n\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,\n    text width=2.9cm, minimum height=1.0cm}, >=Stealth]\n'
        if x[2].strip(): body = BOX % tuple(nd(y) for y in x[:5])
        else:
            y = [x[0], x[1], x[3], x[4]]
            body = '\n'.join(f'\\node[box] (n{i}) at ({4.2*i:.1f},0) {{{nd(z)}}};' for i, z in enumerate(y)) + '\n' + ' '.join(f'\\draw[->, omCard] (n{i}.east) -- (n{i+1}.west);' for i in range(3))
        O.append(head + body + f'\n\\end{{tikzpicture}}% ledger: {b}\n\\par\\smallskip{{\\small {fmt(x[5].strip())}}}\n\\end{{omfigure}}\n'); continue
    if l.startswith('LADDER '):  # t0 | t1 | t2 | t3 || b0 | b1 | b2 | b3 || caption
        a, b = l[7:].partition('%%')[0], ids(l.partition('%%')[2]); t, u, cap = a.split('||'); t = t.split('|'); u = u.split('|')
        o = '\\begin{omfigure}\n\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,\n    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]\n'
        o += '\n'.join(f'\\node[role] (t{i}) at ({4.2*i:.1f},0) {{{nd(z)}}};' for i, z in enumerate(t)) + '\n' + '\n'.join(f'\\node[lat] (b{i}) at ({4.2*i:.1f},-2.5) {{{nd(z)}}};' for i, z in enumerate(u))
        o += '\n' + ' '.join(f'\\draw[->, omCard] (t{i}.east) -- (t{i+1}.west);' for i in range(len(t)-1))
        o += f'\n\\draw[omCard, dashed] (t1.south) -- (4.2,-1.4); \\draw[omCard, dashed] (0,-1.4) -- ({4.2*(len(u)-1):.1f},-1.4);\n\\foreach \\n in {{' + ','.join(f'b{i}' for i in range(len(u))) + '} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}'
        O.append(o + f'\n\\end{{tikzpicture}}% ledger: {b}\n\\par\\smallskip{{\\small {fmt(cap.strip())}}}\n\\end{{omfigure}}\n'); continue
    if l.startswith('BARRIER'): O.append('\\FloatBarrier\n'); continue
    m = re.match(r'\*(.+?)\* (.*)', l)
    a, b = cut(m[2] if m else l)
    O.append(wrap((f'\\paragraph{{{fmt(m[1])}}} ' if m else '') + a, b) + '\n')
end()
top = f'''% Profile: {H["title"].lower()} (Book 9, half B, no. {no}, written {H.get("date", "2026-12-23")}). Facts: sources/ledger/{s}.md ({P}); made by
% sources/notes/book9b-research/mk.py from chap/{s}.txt (edit there or here, not both).
% Codes (not printed): {H["codes"]}.
\\chapter{{{H["title"]}}}\\label{{ch:{s}}}
\\omimg{{book9/ai/{H["stem"]}.jpg}}{{0.72\\linewidth}}{{{fmt(H["cap"])}}}

'''
x = top + '\n'.join(O).rstrip() + f'\n\\label{{ch:{s}:end}}\n'
open(f'{R}/parts/book9/careers/{s}.tex', 'w').write(x)
q = [y.strip() for y in H['charts'].split('|')]   # bigfive | math | verbal | reasoning
pl = H['pl']
open(f'{R}/parts/book9/people/{s}.tex', 'w').write(f'''% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {q[3]}
\\section{{Who does this job}}

\\omBigFiveChart{{{pl}}}{{{q[0]}}}

\\omReasoningChart{{{pl}}}{{{pl}}}{{{q[1]}}}{{12}}{{{q[2]}}}{{12}}
''')
open(f'{R}/images/book9/ai/batch_{s}.txt', 'w').write(f'{H["stem"]} | 3:2\n' + '\n'.join(img) + '\nLandscape format, realistic photograph style, ordinary natural faces, not any real person. Any screen is seen from behind. No readable text, no numbers, no logo or brand.\n')
g = f'{R}/parts/book9/groups/{grp}.tex'; t = open(g).read(); i = f'\\input{{parts/book9/careers/{s}}}'
if i not in t: t = re.sub(r'^% *(\\part)', r'\1', t, flags=re.M).rstrip() + '\n' + i + '\n'; open(g, 'w').write(t)
# unknown own ids
own = set(re.findall(r'^\| (' + P + r':[\w-]+) \|', open(f'{R}/sources/ledger/{s}.md').read(), re.M))
used = set(re.findall(P + r':[\w-]+', x)); print('unknown own ids:', sorted(used - own) or 'none', '| unused:', sorted(own - used) or 'none')
