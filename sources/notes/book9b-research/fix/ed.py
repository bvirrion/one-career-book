"""Text engine: exact replacement (white space free), finding marks. Import and call."""
from eng import *
def path(s): return R+f'parts/book9/careers/{s}.tex'
def S(s,old,new,n=1):
    p=path(s); t=open(p,encoding='utf8').read()
    rx=r'\s+'.join(re.escape(w) for w in old.split())
    k=len(re.findall(rx,t))
    if k!=n: print('!!',s,k,'x:',old[:90]); return False
    t=re.sub(rx,lambda m:new,t); open(p,'w',encoding='utf8').write(t); return True
def mark(ln,word,why,f='b',only=False):
    """ln: distinctive start text after 'OPEN | ' (regex-free substring) of the line in list f"""
    p=R+f'sources/notes/book9-step3-findings-{f}.md'; L=open(p,encoding='utf8').read().split('\n')
    k=[i for i,l in enumerate(L) if ln in l]
    if len(k)!=1: print('?? mark',len(k),ln[:80]); return
    i=k[0]
    if only: L[i]=L[i]+f' | 9B done: {why}'
    else:
        assert L[i].startswith('OPEN'),L[i][:60]; L[i]=f'{word} ({why})'+L[i][4:]
    open(p,'w',encoding='utf8').write('\n'.join(L))
def unled(s,*ids):
    p=lp(s); L=open(p,encoding='utf8').read().split('\n')
    for i in ids:
        k=[j for j,l in enumerate(L) if l.startswith(f'| {i} |')]
        if len(k)!=1: print('?? row',i,len(k)); continue
        L.pop(k[0])
    open(p,'w',encoding='utf8').write('\n'.join(L))
def unsrc(s,*keys):
    p=lp(s); t=open(p,encoding='utf8').read()
    for k in keys:
        if re.search(r'\| %s \| 20\d\d'%re.escape(k),t): print('?? source still used',k); continue
        t,n=re.subn(r'(?m)^\| %s \|.*\n'%re.escape(k),'',t); 
        if n!=1: print('?? src',k,n)
    open(p,'w',encoding='utf8').write(t)
def uncite(s,*ids):
    """take the ids out of comments that cite something else too; print the sentences left with nothing"""
    p=path(s); t=open(p,encoding='utf8').read()
    def f(m):
        a=[x.strip() for x in m[1].split(',')]; b=[x for x in a if x not in ids]
        if a!=b and not b: print('?? only source',s,m[0]); return m[0]
        return '% ledger: '+', '.join(b)
    t=re.sub(r'% ledger: *([^\n]*)',f,t); open(p,'w',encoding='utf8').write(t)
CN=['France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom']
def tabs(s):
    t=open(path(s),encoding='utf8').read(); out=[]
    for m in re.finditer(r'\\begin\{tabularx\}.*?\\end\{tabularx\}',t,re.S): out.append((m.start(),m.end(),m[0]))
    return t,out
def row(s,which,country,line):
    """which: 0 routes table, 1 schools table; line without country and end: 'a & b \\\\% ledger: ids' given as (cells, ids)"""
    t,o=tabs(s); a,b,x=o[which]
    y,n=re.subn(r'(?m)^%s & .*$'%country,lambda m:f'{country} & {line[0]} \\\\% ledger: {line[1]}',x)
    if n!=1: print('!! row',s,which,country,n); return
    t=t[:a]+y+t[b:]; open(path(s),'w',encoding='utf8').write(t)
def cite(s,frag,*ids):
    """add ids to the first ledger comment after frag"""
    p=path(s); t=open(p,encoding='utf8').read(); m=re.search(r'\s+'.join(re.escape(w) for w in frag.split()),t)
    if not m: print('!! cite',s,frag[:60]); return
    c=re.compile(r'% ledger: *([^\n]*)').search(t,m.end()); a=[x.strip() for x in c[1].split(',')]; a+=[i for i in ids if i not in a]
    t=t[:c.start()]+'% ledger: '+', '.join(a)+t[c.end():]; open(p,'w',encoding='utf8').write(t)
def cut(s,title):
    """delete a whole \\paragraph{title} up to the blank line"""
    p=path(s); t=open(p,encoding='utf8').read(); t,n=re.subn(r'\\paragraph\{'+re.escape(title)+r'\}.*?\n(?=\n)\n','',t,flags=re.S)
    if n!=1: print('!! cut',s,title,n)
    open(p,'w',encoding='utf8').write(t)
def cutitem(s,title):
    p=path(s); t=open(p,encoding='utf8').read(); t,n=re.subn(r'\\item \\textbf\{'+re.escape(title)+r'\}.*?% ledger[^\n]*\n','',t,flags=re.S)
    if n!=1: print('!! cutitem',s,title,n)
    open(p,'w',encoding='utf8').write(t)
def para(s,title,body,ids,before=None,after=None,end=None):
    """insert a paragraph before/after a named one, or at the end of a section (its title)"""
    p=path(s); t=open(p,encoding='utf8').read(); new='\\paragraph{%s} %s %% ledger: %s\n\n'%(title,body,ids)
    if before: i=t.index('\\paragraph{%s}'%before)
    elif after: i=t.index('\\paragraph{%s}'%after); i=t.index('\n\n',i)+2
    else: i=t.index('\\section{%s}'%end); i=t.index('\\section',i+5)
    open(p,'w',encoding='utf8').write(t[:i]+new+t[i:])
def orphans(s):
    L=open(path(s),encoding='utf8').read().split('\n'); out=[]
    for l in L:
        if re.match(r'\s*% ledger:',l) and (not out or not out[-1].strip() or '% ledger' in out[-1] or out[-1].startswith('\\begin')): continue
        out.append(l)
    open(path(s),'w',encoding='utf8').write(re.sub(r'\n{3,}','\n\n','\n'.join(out)))
