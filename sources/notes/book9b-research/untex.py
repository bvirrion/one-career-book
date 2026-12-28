#!/usr/bin/env python3
"""untex.py <slug> <a ...> <plural>: chap-first/<slug>.txt (head, image, route, ladder, tables) from a chapter written as TeX."""
import re,sys
R='/home/bvirrion/repositories/one-course/one-career-book/'; s,a,pl=sys.argv[1:4]
t=open(f'{R}parts/book9/careers/{s}.tex').read(); p=open(f'{R}parts/book9/people/{s}.tex').read(); im=open(f'{R}images/book9/ai/batch_{s}.txt').read().split('\n')
def un(x):
    x=re.sub(r'\\\\ ?',' / ',x); x=re.sub(r'\\loc\{([^}]*)\}',r'_\1_',x); x=re.sub(r'(\d)~\\%',r'\1%',x); x=re.sub(r'\\(eur|usd|gbp|inr|sar|brl|idr)\{([^}]*)\}',lambda m:m[1].upper()+m[2],x)
    return x.strip()
o=['@title '+re.search(r'\\chapter\{([^}]*)',t)[1],'@a '+a,'@pl '+pl,'@codes '+re.search(r'Codes \(not printed\): (.*?)\.?\n',t)[1],'@stem '+im[0].split(' |')[0]]
big=re.search(r'omBigFiveChart\{[^}]*\}\{([^}]*)',p)[1]; m=re.search(r'omReasoningChart\{[^}]*\}\{[^}]*\}\{(\d+)\}\{12\}\{(\d+)',p)
o.append(f'@charts {big} | {m[1]} | {m[2]} | '+re.search(r'Reasoning: (.*)',p)[1])
o+=['IMG '+x for x in im[1:] if x and not x.startswith('Landscape')]
pics=re.findall(r'\\begin\{tikzpicture\}(.*?)\\end\{tikzpicture\}% ledger: (.*?)\n\\par\\smallskip\{\\small (.*?)\}\n',t,re.S)
n=[un(x) for x in re.findall(r'\\node\[box\][^{]*?\{(.*?)\};',pics[0][0])]
if len(n)==4: n=n[:2]+['']+n[2:]
o.append('ROUTE '+' | '.join(n)+' | '+un(pics[0][2])+' %% '+pics[0][1])
r=[un(x) for x in re.findall(r'\\node\[role\][^{]*?\{(.*?)\};',pics[1][0])]; l=[un(x) for x in re.findall(r'\\node\[lat\][^{]*?\{(.*?)\};',pics[1][0])]
o.append('LADDER '+' | '.join(r)+' || '+' | '.join(l)+' || '+un(pics[1][2])+' %% '+pics[1][1])
for tb in re.findall(r'\\midrule\n(.*?)\\bottomrule',t,re.S):
    o.append('')
    for row in tb.strip().split('\n'):
        c,b=re.match(r'(.*?) *\\\\% ledger: (.*)',row).groups(); o.append('T '+un(c.replace(' & ',' | ').replace('\\&','&'))+' %% '+b)
open(f'{R}sources/notes/book9b-research/chap-first/{s}.txt','w').write('\n'.join(o)+'\n')
