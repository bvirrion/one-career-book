import re,sys,textwrap
spec,tex=sys.argv[1:]; PRE='psycho'
t=open(tex,encoding='utf8').read()
def fmt(s):
    s=re.sub(r'(?<![\w\\])_([^_]+)_',r'\\loc{\1}',s)
    return re.sub(r'(\d) ?%',r'\1~\\%',s)
def ids(s): return '% ledger: '+', '.join(i if ':' in i else PRE+':'+i for i in (x.strip() for x in s.split(',')))
sec={};cap=None;cur=None
for l in open(spec,encoding='utf8').read().split('\n'):
    if not l.strip(): continue
    if l.startswith('@cap '): cap=l[5:]; continue
    if l.startswith('G '):
        h,x,i=[z.strip() for z in l[2:].split('|')]
        t,n=re.subn(r'\\glance\{'+re.escape(h)+r'\}.*',lambda m:'\\glance{%s}{%s}%s'%(h,fmt(x),ids(i)),t); assert n==1; continue
    if l.startswith('S '): cur=l[2:]; sec[cur]=[]; continue
    k,r=l[0],[z.strip() for z in l[2:].split('|')]
    if k=='T': sec[cur].append(textwrap.fill(fmt(r[0]),150,break_long_words=False,break_on_hyphens=False)+' '+ids(r[1])+'\n')
    if k in 'PB':
        lead={'P':'\\paragraph{%s.} ','B':'\\item \\textbf{%s.} '}[k]%fmt(r[0])
        sec[cur].append(textwrap.fill(lead+fmt(r[1]),150,break_long_words=False,break_on_hyphens=False)+' '+ids(r[2])+('\n' if k=='P' else ''))
if cap: t,n=re.subn(r'(\\omimg\{[^}]*\}\{[^}]*\}\{)[^\n]*\}\n',lambda m:m.group(1)+cap+'}\n',t); assert n==1
names={'job':'The job','day':'A working day','routes':'Routes in','select':'How selective it is, and where to study','pay':'Pay by experience','cond':'Working conditions','leads':'Where it leads'}
for k,body in sec.items():
    a=t.index('\\section{%s}'%names[k]); s0=t.index('\n',a)+1; e=t.index('\\section{',s0); old=t[s0:e]; new='\n'.join(body)
    if k in('job','day','routes','select'):
        m=re.search(r'\\begin\{(omfigure|figure|table|center)\}|\\input\{|\\cref',old); tail=old[m.start():] if m else ''
        old2=new+'\n'+tail
    elif k=='pay': i=old.index('\\paragraph{'); old2=old[:i]+new+'\n'
    elif k=='cond': old2='\\begin{itemize}\n'+new+'\n\\end{itemize}\n\n'
    else: i=old.index('\\end{omfigure}')+len('\\end{omfigure}'); old2=old[:i]+'\n\n'+new+'\n'
    t=t[:s0]+old2+t[e:]
open(tex,'w',encoding='utf8').write(t)
