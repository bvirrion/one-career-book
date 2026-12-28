"""apply.py slug : put text/<slug>.txt into the career file, keep tables, figures and pay."""
import re,sys,csv
import tex as T
from career import R
s=sys.argv[1]; p=R+f'parts/book13/careers/{s}.tex'; t=open(p).read()
B=dict(re.findall(r'^#(\w+)\n(.*?)(?=^#\w+\n|\Z)',open(f'text/{s}.txt').read(),re.M|re.S))
def sub(a,b,new):
    global t
    i=t.index(a)+len(a); j=t.index(b,i); t=t[:i]+new+t[j:]
if 'cap' in B: t=re.sub(r'(\\omimg\{[^}]*\}\{[^}]*\}\{).*?(\}\n)',lambda m:m[1]+B['cap'].strip()+m[2],t,count=1)
if 'glance' in B:
    g='\n'.join(r'\glance{%s}{%s}%% ledger: %s'%(a.strip(),b.strip(),c.strip()) for a,b,c in (re.match(r'^(.*?) \| (.*) @ (.*)$',l.strip()).groups() for l in B['glance'].strip().split('\n')))
    sub('\\begin{ataglance}\n','\\end{ataglance}',g+'\n')
if 'job' in B: sub('\\section{The job}\n','\\input{parts/book13/people',T.para(B['job'])+'\n\n')
if 'day' in B: sub('\\section{A working day}\n','\\section{Routes in}',T.para(B['day'])+'\n\n')
if 'routes' in B: sub('\\section{Routes in}\n','\\begin{omfigure}',T.para(B['routes'])+'\n\n')
if 'rcap' in B:
    i=t.index('\\section{Routes in}'); t=t[:i]+re.sub(r'\\par\\smallskip\{\\small .*\}',lambda m:r'\par\smallskip{\small '+B['rcap'].strip()+'}',t[i:],count=1)
if 'sel' in B: sub('\\section{How selective it is, and where to study}\n','\\begin{figure}',T.para(B['sel'])+'\n\n')
if 'measure' in B:
    m=re.search(r'\\begin\{measure\}\n.*?\n\\end\{measure\}',t,re.S)
    ids=[]; ms,_,mi=B['measure'].strip().rpartition(' @ ')
    if not ms: ms,mi=mi,''
    for r in csv.DictReader(open(R+f'data/pay/{s}.csv')): ids+=[i for i in r['ledger'].split() if i not in ids]
    ids=[i.strip() for i in mi.split(',') if i.strip()]+ids; ids=list(dict.fromkeys(ids))
    t=t[:m.start()]+'\\begin{measure}\n'+T.wrap(ms)+' % ledger: '+', '.join(ids)+'\n\\end{measure}'+t[m.end():]
if 'pay' in B:
    i=t.index('\\paychart{'); j=t.index('parity.}',i)+8; k=t.index('\\section{Working conditions}',j)
    t=t[:j]+'\n\n'+T.para(B['pay'])+'\n\n'+t[k:]
if 'cond' in B: sub('\\section{Working conditions}\n','\\section{Where it leads}',T.items(B['cond'])+'\n\n')
if 'leads' in B:
    i=t.index('\\section{Where it leads}'); j=t.index('\\end{omfigure}',i)+14; k=t.index('\\section{Related careers}',j)
    t=t[:j]+'\n'+T.para(B['leads'])+'\n\n'+t[k:]
if 'rel' in B: sub('\\section{Related careers}\n','\\label{ch:%s:end}'%s,T.related(B['rel'])+'\n')
U=list(csv.DictReader(open(R+f'figdata/out/{s}_usd.csv'))); N=dict(zip('fr nl es pt br in id sa us uk'.split(),['France','the Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','the United States','the United Kingdom']))
e=[x for x in U if x['point']=='0']; d=[x for x in U if x['point']=='10']
lo=min(e,key=lambda x:float(x['usd_low'])); hi=max(e,key=lambda x:float(x['usd_high'])); te=max(d,key=lambda x:float(x['usd_high']))
nE=sum(x['kind']=='E' for x in csv.DictReader(open(R+f'data/pay/{s}.csv')))
for a,b in (('<<PAY>>',r'from \usd{%s} a year (%s) to \usd{%s} (%s) at the start; ten years on, up to \usd{%s}'%(lo['usd_low'],N[lo['cc']],hi['usd_high'],N[hi['cc']],te['usd_high'])),('<<NN>>',str(nE))): t=t.replace(a,b)
assert '<<' not in t
open(p,'w').write(t)
import glob
al=set()
for f in glob.glob(R+'sources/ledger/*.md'): al|=set(re.findall(r'^\| ([a-z0-9]+:[\w.-]+) \|',open(f).read(),re.M))
us=set()
for l in t.split('\n'):
    if '% ledger:' in l: us|={i.strip() for i in l.split('% ledger:',1)[1].split(',')}
print('MISSING',sorted(i for i in us if i and i not in al)) if us-al-{''} else None
