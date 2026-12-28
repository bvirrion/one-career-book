"""Prose paragraphs of two chapters that share runs of eight words. usage: shared.py a b [a b ...]"""
import re,sys
def paras(s):
    t=open(f'parts/book9/careers/{s}.tex',encoding='utf8').read();t=t[t.index('\\section{The job}'):t.index('\\section{Related')]
    t=re.sub(r'(?s)\\begin\{(figure|tikzpicture|tabular|center|table|measurebox)\}.*?\\end\{\1\}','',t);t=re.sub(r'(?<!\\)%.*','',t)
    return [re.sub(r'\s+',' ',p).strip() for p in re.split(r'\n\s*\n|\\item',t) if len(p.split())>8]
def runs(p):
    w=re.findall(r'[\w.]+',p.lower());return {' '.join(w[i:i+8]) for i in range(len(w)-7)}
a=sys.argv[1:]
for x,y in zip(a[::2],a[1::2]):
    print('#####',x,y)
    for p in paras(x):
        for q in paras(y):
            n=len(runs(p)&runs(q))
            if n>=3: print(f' [{n}]\n   A {p[:700]}\n   B {q[:700]}')
