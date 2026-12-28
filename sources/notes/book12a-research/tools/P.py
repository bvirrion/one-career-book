"""helpers to patch finished chapters: src, row, para, rep"""
import re,textwrap
D='2026-12-23'
def W(t): return textwrap.fill(t,130,break_long_words=False,break_on_hyphens=False)
def tex(s): return f'parts/book12/careers/{s}.tex'
def src(s,k,title,url):
    f=f'sources/ledger/{s}.md'; t=open(f).read()
    if f'| {k} |' in t: return
    m=list(re.finditer(r'^\| [^|]+ \| [^|]+ \| http[^|]*\|\n',t,flags=re.M))[-1]; t=t[:m.end()]+f'| {k} | {title} | {url} |\n'+t[m.end():]; open(f,'w').write(t)
def row(s,i,q,v,u,k):
    f=f'sources/ledger/{s}.md'; t=open(f).read()
    if f'| {i} |' in t: return
    a=t.find('<!-- estimates -->'); h=t[:a] if a>0 else t
    m=list(re.finditer(r'^\| [a-z]+:[^\n]*\|\n',h,flags=re.M))[-1]; t=t[:m.end()]+f'| {i} | {q} | {v} | {u} | {k} | {D} |\n'+t[m.end():]; open(f,'w').write(t)
def pat(a): return re.compile(r'\s+'.join(re.escape(w) for w in a.split()))
def rep(s,a,b):
    t=open(tex(s)).read(); n=len(pat(a).findall(t))
    if n!=1: print('COUNT',s,n,a[:60]); return
    open(tex(s),'w').write(pat(a).sub(lambda m:b,t))
def after(s,name,block,ids,item=False,sec=None):
    """new paragraph (Title | text) after the paragraph called name (within section sec)"""
    t=open(tex(s)).read(); i=t.index('\\section{'+sec) if sec else 0
    k=('\\item \\textbf{' if item else '\\paragraph{')+name+'}'
    j=t.find(k,i)
    if j<0: print('NOT FOUND',s,name); return
    e=t.index('\n',t.index('% ledger:',j))+1
    h,x=block.split(' | ',1)
    n=(W(f'\\item \\textbf{{{h}}} {x}') if item else '\n'+W(f'\\paragraph{{{h}}} {x}'))+' % ledger: '+ids+'\n'
    open(tex(s),'w').write(t[:e]+n+t[e:])
def trow(s,country,old,new):
    t=open(tex(s)).read(); 
    if t.count(old)!=1: print('ROW',s,t.count(old),old[:60]); return
    open(tex(s),'w').write(t.replace(old,new))
def srow(s,table,country,cells,ids):
    """table 1 = routes, 2 = schools: replace the country row"""
    t=open(tex(s)).read(); b=t.index('\\section{Routes in}') if table==1 else t.index('\\section{How selective')
    b=t.index('\\midrule',b); j=t.index('\n'+country+' &',b)+1; e=t.index('\n',j)
    open(tex(s),'w').write(t[:j]+country+' & '+cells+' \\\\% ledger: '+ids+t[e:])
