"""Helpers of fixer 12A (2026-12-24), on top of notes/run-9-14-tools/edit12.py.
S(slug); us(code[, words]) sets the American row on the book's one placing; clean() drops unused estimate rows;
fin(slug) = pay table + number of E cells in the box + pay line of the glance box."""
import sys,os,re,csv,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','run-9-14-tools'))
import edit12 as e
from edit12 import *
D='2026-12-24'
PRE={}
for l in open(f'{R}/sources/BOOK12A_PROGRESS.md',encoding='utf8'):
    m=re.match(r'\| \d+ \| [^|]+ \| ([\w-]+) \| (\w+) \|',l)
    if m: PRE[m.group(1)]=m.group(2)
# national wages 2025: 10th, 25th, 50th, 75th percentile; read 2026-12-24 at onetonline.org/link/localwages/<code>
W={'25-9042.00':('teaching assistants',27150,31060,36780,45360),'25-2011.00':('preschool teachers',28990,34530,38140,47550),
'25-2021.00':('elementary school teachers',47960,57710,63970,81450),'25-2022.00':('middle school teachers',48080,58530,64370,80490),
'25-2031.00':('secondary school teachers',48780,59980,72040,92570),'25-2032.00':('career and technical education teachers in secondary schools',50040,60590,66270,80060),
'25-2056.00':('special education teachers in elementary schools',49350,59710,65120,80280),
'25-3011.00':('teachers of adults and of English as a second language',41810,49100,61540,77690),'25-3041.00':('tutors',29430,35000,43350,54860),
'21-1012.00':('educational, guidance and career counsellors',45020,51270,64330,82870),'25-9031.00':('instructional coordinators',47980,60780,77440,98820),
'25-4022.00':('librarians and media collections specialists',43660,56310,68270,84480),'19-3099.00':('social scientists, all other',66120,80860,101110,129960),
'25-1125.00':('history teachers in higher education',48410,63920,83820,112090),'25-1199.00':('teachers in higher education, all other subjects',44300,59290,77640,106770),
'43-9081.00':('proofreaders and copy markers',34510,41170,51120,62390),'27-3091.00':('interpreters and translators',37070,46530,60170,80830),
'27-3042.00':('technical writers',57440,70880,90390,115510),'27-3043.00':('writers and authors',44310,58230,76910,101950),'27-3041.00':('editors',41250,57300,77920,106100),
'27-3023.00':('reporters and journalists',36240,45370,62200,98450),'27-3031.00':('public relations specialists',44110,56260,74750,100370),
'27-2022.00':('coaches and scouts',28790,35330,47320,64710),'29-1128.00':('exercise physiologists',42760,49620,59460,67230),
'27-2021.00':('athletes and sports competitors',26500,36790,66710,109880),'27-2023.00':('umpires, referees and other sports officials',26540,32260,40710,57160),
'29-9091.00':('athletic trainers',48180,55130,62520,74630),'39-9032.00':('recreation workers',27600,31780,36560,43470)}
PTS=['0','2-3','5','10']; PW=['lowest tenth','lowest quarter','median','start of the highest quarter']
def _src(key,title,url,ledger=None):
    f=f'{R}/sources/ledger/{ledger or e.cur}.md'; t=open(f,encoding='utf8').read().split('\n')
    if any(re.match(r'\|\s*'+re.escape(key)+r'\s*\|',l) for l in t): return
    i=[k for k,l in enumerate(t) if l.startswith('## Sources')]
    j=(i[0] if i else 0)
    while not t[j].startswith('|---'): j+=1
    while t[j+1].startswith('|'): j+=1
    t.insert(j+1,f'| {key} | {title} | {url} |'); open(f,'w',encoding='utf8').write('\n'.join(t))
src=_src
def us(code,note_=None,f=1.0,word=''):
    s=e.cur; p=PRE[s]; n,*v=W[code]; key='ONW-'+code[:7]
    src(key,f'O*NET OnLine, national wages of {code}, Bureau of Labor Statistics 2025',f'https://www.onetonline.org/link/localwages/{code}')
    led(f"| {p}:us-nat | United States, national wages of {n} 2025: lowest tenth {v[0]:,}; lowest quarter {v[1]:,}; median {v[2]:,}; highest quarter from {v[3]:,} | {'; '.join(map(str,v))} | USD a year | {key} | {D} |")
    for a,b,c in zip(PTS,v,PW):
        x_=round(b*f) if f!=1 else b
        led(f"| {p}:us-est-{a} | Estimate, United States, {a.replace('-','--')} years: {c} of the national wages of {n}{word} ({p}:us-nat) | {x_} | USD a year | {key} | {D} |")
        cells('us',[a],low=x_,high=x_,period='year',per_year='',year=2025,kind='E',basis='base',ledger=f'{p}:us-est-{a} {p}:us-nat',method=f'national percentile placed on the years by this book: {c}{word}')
    note('us',note_ or f'National wages of all {n}.')
def clean():
    """drop the <prefix>:..-est-.. rows of this career's ledger that no file uses any more"""
    s=e.cur; p=PRE[s]; f=f'{R}/sources/ledger/{s}.md'; ids_=re.findall(r'^\| ('+p+r':\w+-est-[\w-]+) \|',open(f,encoding='utf8').read(),re.M)
    for i in ids_:
        g=subprocess.run(['grep','-rlE',re.escape(i).replace('\\-','-')+r'($|[^0-9-])',f'{R}/data/pay',f'{R}/parts'],capture_output=True,text=True).stdout.split()
        # box ledger comments of this chapter do not count: they are rewritten by fin()
        g=[x_ for x_ in g if not x_.endswith(f'careers/{s}.tex')]
        if not g: unled(i)
def rows_(s): return list(csv.DictReader(open(f'{R}/data/pay/{s}.csv',encoding='utf8')))
CO={'fr':'France','nl':'the Netherlands','es':'Spain','pt':'Portugal','br':'Brazil','in':'India','id':'Indonesia','sa':'Saudi Arabia','us':'the US','uk':'the UK'}
def _ab(v,k):
    if k!='E': return r'\usd{%d}'%v
    d=len(str(int(v)))-3; return r'about \usd{%d}'%(round(v/10**d)*10**d if d>0 else v)
def ends(s):
    u=[r for r in csv.DictReader(open(f'{R}/figdata/out/{s}_usd.csv'))]; o=[]
    for p in ('0','10'):
        c=[r for r in u if r['point']==p]; lo=min(c,key=lambda r:float(r['usd_low'])); hi=max(c,key=lambda r:float(r['usd_high']))
        o+=[(float(lo['usd_low']),lo['kind'],lo['cc']),(float(hi['usd_high']),hi['kind'],hi['cc'])]
    return o
def fin(s=None,glance=True,names={}):
    s=s or e.cur; S(s)
    r=subprocess.run(['python3','tools/pay_table.py',s],cwd=R,capture_output=True,text=True)
    if r.returncode: print('!! pay_table',s,r.stderr[-400:],r.stdout[-300:]); bad.append((s,'paytable')); return
    clean()
    n=sum(x_['kind']=='E' for x_ in rows_(s)); t=_g()
    m=re.search(r'\\begin\{measure\}\n(.*?)\n\\end\{measure\}',t,re.S); b=m.group(1)
    if n: b2,k=re.subn(r'\b\d+(\s+)cells(\s+)\(\\textsf\{E\}\)(\s+)(are|is)\b',lambda q:f'{n}{q.group(1)}cells{q.group(2)}(\\textsf{{E}}){q.group(3)}{q.group(4)}',b)
    else: b2,k=b,1
    if k!=1: print('!! box count',s,k); bad.append((s,'boxcount'))
    # ledger ids of the box: those of the cells plus the ids that are not cells' estimates
    txt,_,c=b2.partition('% ledger:'); old=[i.strip() for i in c.split(',') if i.strip()]
    new=[]; 
    for x_ in rows_(s):
        for i in x_['ledger'].split():
            if i not in new: new.append(i)
    led_all=open(f'{R}/sources/ledger/{s}.md',encoding='utf8').read()
    keep=[i for i in old if i not in new and not re.search(r'-est-',i)]
    b2=txt.rstrip()+' % ledger: '+', '.join(new+keep)
    t=t[:m.start(1)]+b2+t[m.end(1):]
    if glance:
        z=ends(s); g=re.search(r'\\glance\{Pay\}\{(.*)\}(% ledger:[^\n]*)',t); l=g.group(1); it=iter(z)
        def rep(q):
            v,k_,cc=next(it); nm=names.get((len(done_)),None) or CO[cc]; done_.append(1); return f'{_ab(v,k_)}{q.group(1) or ""} ({nm})'
        done_=[]
        l2=re.sub(r'(?:about )?\\usd\{\d+\}( a year)? \(([^)]*)\)',rep,l)
        if len(done_)!=4: print('!! glance form',s,len(done_)); bad.append((s,'glance'))
        else:
            ids_=[]
            for x_ in rows_(s):
                for (v,k_,cc),p in zip(z,('0','0','10','10')):
                    if x_['cc']==cc and x_['point']==p:
                        for i in x_['ledger'].split():
                            if i not in ids_: ids_.append(i)
            t=t[:g.start()]+r'\glance{Pay}{'+l2+'}% ledger: '+', '.join(ids_)+t[g.end():]
    _p_(t)
    print('fin',s,'E',n,'|',re.sub(r'\\usd|\{|\}','',re.search(r'\\glance\{Pay\}\{(.*)\}%',t).group(1)))
def _g(): return e._get()
def _p_(t): e._put(t)
def fr(ids_,pts,basis='total',note_=None):
    """French cells of INSEE bands of the occupation itself: O (ruling on labels), the ages in the note"""
    cells('fr',pts,kind='O',basis=basis,method='',ledger=ids_)
    if note_: note('fr',note_)
def grepall(): pass
def para(start,new,ids_=None):
    """replace a whole paragraph or \\item (may span lines) that begins with `start`; None deletes it"""
    t=_g(); n=t.count('\n'+start)
    if n!=1: print('!! para',e.cur,n,start[:80]); bad.append((e.cur,n,start[:80])); return
    i=t.index('\n'+start)+1
    if start.startswith(r'\item'): m=re.compile(r'\n(?=\\item|\\end\{itemize\})').search(t,i+5); j=m.start()
    else: j=t.index('\n\n',i)
    old=t[i:j]
    if new is None:
        t=t[:i].rstrip('\n')+('\n' if start.startswith(r'\item') else '\n\n')+t[j:].lstrip('\n')
    else:
        c=re.findall(r'% ledger:([^\n]*)',old); c=ids_ if ids_ else ', '.join(dict.fromkeys(k.strip() for y in c for k in y.split(',') if k.strip()))
        t=t[:i]+new+' % ledger: '+c+t[j:]
    _p_(t)
BR='the national floor raised by a tenth after five and again after ten years, as in the scale of one city, Niterói'
USQ='the lowest tenth, the lowest quarter, the median and the beginning of the highest quarter of the national wages'
def sa2(kind='S',what='',meth='the scale of state school teachers, from the second step of the first level'):
    """Saudi row on the one starting step of state school teachers (H10): 8,070 a month"""
    if kind=='S':
        copyrow('sa','primary-school-teacher'); return
    pre=PRE[e.cur]
    for pt,lo,hi,st in (('0',8070,8070,'level 1, second step'),('2-3',9070,9570,'level 1, fourth and fifth step'),('5',10570,10570,'level 2, first step'),('10',13170,13170,'level 2, sixth step')):
        led(f"| {pre}:sa-est-{pt} | Estimate, Saudi Arabia, {pt.replace('-','--')} years: the scale of state school teachers with a teaching degree or diploma, {st} (humapay:sa-prac, teach:sa-entry, humasel:sa-move) | {lo if lo==hi else f'{lo}--{hi}'} | SAR a month | WDEFT-SA | {D} |")
        cells('sa',[pt],low=lo,high=hi,period='month',per_year=12,year=2026,kind='E',basis='base',ledger=f'{pre}:sa-est-{pt} humapay:sa-prac teach:sa-entry',method=f'the scale of state school teachers with a teaching degree or diploma, {st}')
