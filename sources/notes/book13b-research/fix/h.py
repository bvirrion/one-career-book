"""Helpers of fixer 13B: exact replacements in chapters, school-table rows, marks in the findings lists."""
import re
P='parts/book13/careers/'
def ed(s,*pairs):
    f=f'{P}{s}.tex'; t=open(f).read(); bad=0
    for o,n in pairs:
        c=t.count(o)
        if c!=1: print(f'!! {s}: {c}x {o[:70]!r}'); bad+=1; continue
        t=t.replace(o,n)
    open(f,'w').write(t); return bad
def par(s,head,new=None):
    """replace or delete the paragraph that starts with \\paragraph{head} (up to the blank line)"""
    f=f'{P}{s}.tex'; t=open(f).read()
    m=list(re.finditer(r'^\\paragraph\{'+re.escape(head)+r'\}.*?(?:\n\n|\n(?=\\(?:section|begin|FloatBarrier)))',t,re.S|re.M))
    if len(m)!=1: print(f'!! {s}: {len(m)} paragraphs {head!r}'); return
    m=m[0]; t=t[:m.start()]+((new.strip()+'\n\n') if new else '')+t[m.end():]; open(f,'w').write(t)
def rows(s,upd,sec='How selective',note=True,also='',skip=()):
    """school table: {'Country': None | 'School & text \\\\ % ledger: id'}; the note below lists the countries without a row"""
    ALL=['France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom']
    f=f'{P}{s}.tex'; t=open(f).read(); i=t.index('\\section{'+sec); a=t.index('\\midrule\n',i)+9; b=t.index('\\bottomrule',a)
    have={}
    for l in t[a:b].strip('\n').split('\n'):
        c=l.split('&')[0].strip()
        if c in ALL: have[c]=l; last=c
        else: have[last]+='\n'+l
    for c,v in upd.items():
        if v is None: have.pop(c,None)
        else: have[c]=f'{c} & {v}'
    body='\n'.join(have[c] for c in ALL if c in have)+'\n'
    e=t.index('\\end{datedfloat}',b); tail=t[b:e]
    tail=re.sub(r'\\end\{tabularx\}\}.*',r'\\end{tabularx}}',tail,flags=re.S)
    miss=[c for c in ALL if c not in have and c not in skip]
    if not miss and also: tail+=f'\n\\par\\smallskip{{\\small {also}}}'
    if miss and note:
        N=['the '+c if c in('Netherlands','United States','United Kingdom') else c for c in miss]
        l=N[0] if len(N)==1 else ', '.join(N[:-1])+' and '+N[-1]
        tail+=f'\n\\par\\smallskip{{\\small {also+(" " if also else "")}No figure on places or selection was found for {l}.}}'
    t=t[:a]+body+tail+'\n'+t[e:]; open(f,'w').write(t)
def mark(which,no,word,txt):
    f=f'sources/notes/book13-step3-findings-{which}.md'; L=open(f).read().split('\n'); l=L[no-1]
    if not re.match(r'OPEN \|',l): print('?? already',which,no,l[:60]); return
    L[no-1]=re.sub(r'^OPEN',lambda m:f'{word} ({txt})',l); open(f,'w').write('\n'.join(L))
def add(which,no,txt):
    f=f'sources/notes/book13-step3-findings-{which}.md'; L=open(f).read().split('\n'); L[no-1]+=' | '+txt; open(f,'w').write('\n'.join(L))
def after(s,head,new):
    t=open(P+s+'.tex').read(); m=re.search(r'^\\paragraph\{'+re.escape(head)+r'\}.*?\n\n',t,re.S|re.M)
    if not m: print('!! after',s,head); return
    open(P+s+'.tex','w').write(t[:m.end()]+new.strip()+'\n\n'+t[m.end():])
def lic(s,txt,led):
    t=open(P+s+'.tex').read(); m=re.search(r'^\\glance\{Licence\}.*$',t,re.M); open(P+s+'.tex','w').write(t[:m.start()]+f'\\glance{{Licence}}{{{txt}}}% ledger: {led}'+t[m.end():])
def item(s,h,new=''):
    t=open(P+s+'.tex').read(); t,n=re.subn(r'\\item \\textbf\{'+re.escape(h)+r'\.\}.*?\n(?=\\item|\\end\{itemize)',lambda m:new,t,flags=re.S)
    if n!=1: print('!! item',s,h,n)
    open(P+s+'.tex','w').write(t)
