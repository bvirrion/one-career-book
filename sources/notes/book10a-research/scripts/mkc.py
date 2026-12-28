#!/usr/bin/env python3
"""mkc.py <slug>: one compact source file src/<slug>.txt -> ledger, pay CSV, people file, prompt, chapter, group line, build."""
import sys,re,os,csv,subprocess,datetime
S='/tmp/claude-1000/s/970553487341/scratchpad/book10a'; R='/home/bvirrion/repositories/one-course/one-career-book'
slug=sys.argv[1]; os.chdir(R); D='2026-12-23'
raw=open(f'{S}/src/{slug}.txt',encoding='utf8').read()
sec={}; cur=None
for l in raw.split('\n'):
    if l.startswith('@@'): cur=l[2:].strip(); sec[cur]=[]
    elif cur: sec[cur].append(l)
m=dict(x.split('=',1) for x in sec['meta'] if '=' in x); px=m['prefix']; group=m['group']
def ids(s): return ', '.join((px+x if x.startswith(':') else x) for x in re.split(r'[,\s]+',s.strip()) if x)
# ledger
lf=f'sources/ledger/{slug}.md'; so=[];ro=[]
for l in sec['ledger']:
    if not l.strip(): continue
    f=[x.strip() for x in l.split('|')]
    if f[0]=='S': assert len(f)==4,l; so.append(f'| {f[1]} | {f[2]} | {f[3]} |')
    else: assert f[0]=='R' and len(f)==6,(len(f),l); ro.append(f'| {px}:{f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | {D} |')
so.append('| B10-SHARED | Rows of the shared ledgers named in the claim | the URLs are in those ledgers |')
open(lf,'w').write(f"# Ledger: {m['title']} (Book 10, half A)\n\nShared rows: `study-10a-pay.md` (bizapay), `study-10a-routes.md` (bizart), `study-minimum-wage.md`, `study-us-bls-9-14.md`.\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n"+'\n'.join(so)+'\n\n## Rows\n\n| id | claim | value | unit | source | accessed |\n|---|---|---|---|---|---|\n'+'\n'.join(ro)+'\n')
# pay: cc ;; period ;; per_year ;; year ;; basis ;; kinds ;; v|v|v|v ;; ids ;; note ;; methods
P=['0','2-3','5','10']; w=csv.writer(open(f'data/pay/{slug}.csv','w'),lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
for l in sec['pay']:
    if not l.strip(): continue
    f=[x.strip() for x in l.split(';;')]; f+=['']*(10-len(f)); cc,per,py,yr,ba,k,v,li,note,me=f
    if per=='none': w.writerow([cc,'none','','','','','','','',ids(li).replace(',',''),'','']); continue
    ks=k.split(','); ks=ks*4 if len(ks)==1 else ks; vs=v.split('|'); ms=me.split('|') if me else ['']*4
    if len(ms)==1: ms=ms*4
    assert len(vs)==4 and len(ms)==4 and len(ks)==4,l
    for i in range(4):
        if not vs[i].strip(): continue
        a=vs[i].split('-'); w.writerow([cc,P[i],a[0],a[-1],per,py,yr,ks[i],ba,ids(li).replace(',',''),note if i==0 else '',ms[i] if ks[i]=='E' else ''])
w=None
r=subprocess.run(['python3','tools/pay_table.py',slug],capture_output=True,text=True); print((r.stdout+r.stderr).strip()[-300:])
usd={(x['cc'],x['point']):x for x in csv.DictReader(open(f'figdata/out/{slug}_usd.csv'))}
def U(t):
    def g(k): x=usd[(k[1],k[2])]; return r'\usd{%s}'%x['usd_'+k[3]]
    return re.sub(r'\{\{(\w\w),([\d-]+),(low|high)\}\}',g,t)
# people, prompt
pp=[x for x in sec['people'] if x.strip()]
open(f'parts/book10/people/{slug}.tex','w').write("% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS\n% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.\n% Reasoning: "+pp[0]+"\n\\section{Who does this job}\n\n\\omBigFiveChart{"+m['plural']+"}{"+pp[1]+"}\n\n\\omReasoningChart{"+m['plural']+"}{"+m['plural']+"}"+''.join('{%s}'%x for x in pp[2].split())+"\n")
os.makedirs('images/book10/ai',exist_ok=True)
open(f'images/book10/ai/batch_{slug}.txt','w').write(m['img']+' | 3:2\n'+'\n'.join(x for x in sec['prompt'] if x.strip())+'\n')
# chapter
def body(name,opt='[nosep]'):
    out=[];it=[]
    def flush():
        if it: out.append('\\begin{itemize}%s\n'%opt+'\n'.join(it)+'\n\\end{itemize}'); it.clear()
    for l in sec[name]:
        if not l.strip(): continue
        if l.startswith('%RAW'): flush(); out.append(l[5:]); continue
        assert '##' in l,('no ids',l[:80]); t,i=l.rsplit('##',1); t=U(t.strip()); c=' % ledger: '+ids(i)
        if t.startswith('* '):
            t=t[2:]; 
            a,b=(t.split(':::',1) if ':::' in t else t.split('::',1)) if '::' in t else (None,t); a=a+':' if (':::' in t or name=='job') and a else a
            it.append('\\item '+(f'\\textbf{{{a}}} {b.strip()}' if a else b)+c)
        else:
            flush()
            if t.startswith('P '): a,b=t[2:].split('::',1); a=a.strip(); a=a if a[-1] in '.?!:' else a+'.'; out.append(f'\\paragraph{{{a}}} {b.strip()}{c}')
            else: out.append(t+c)
    flush(); return '\n\n'.join(out).replace('\n\n\\begin{itemize}','\n\\begin{itemize}')
def diag(name,style):
    L=[x for x in sec[name] if x.strip()]; cap=[x for x in L if x.startswith('CAP ')][0][4:]; li=[x for x in L if x.startswith('IDS ')][0][4:]
    return '\\begin{omfigure}\n\\begin{tikzpicture}['+style+']\n'+'\n'.join(x for x in L if x[:4] not in('CAP ','IDS '))+'\n\\end{tikzpicture}% ledger: '+ids(li)+'\n\\par\\smallskip{\\small '+cap+'}\n\\end{omfigure}'
N=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); N['in']='India'
rows=[]
for l in sec['table']:
    if not l.strip(): continue
    f=[x.strip() for x in l.split(';;')]; assert len(f)==5,l; rows.append(f"{N[f[0]]} & {f[1]} & {f[2]} & {f[3]} \\\\% ledger: {ids(f[4])}")
assert len(rows)==10,len(rows)
gl=[]
for l in sec['glance']:
    if not l.strip(): continue
    t,i=l.rsplit('##',1); a,b=t.split('::',1); gl.append(f'\\glance{{{a.strip()}}}{{{U(b.strip())}}}% ledger: {ids(i)}')
assert [re.search(r'glance\{(.*?)\}',g)[1] for g in gl]==['The job','Route in','Licence','Pay','Hours','Status']
me=[x for x in sec['measure'] if x.strip()]; mt,mi=me[-1].rsplit('##',1); mt=U(' '.join(me[:-1]+[mt]).strip())
T=[f"% Profile: {m['title']} (Book 10 half A, written {D}). Facts: {lf}; shared rows from\n% study-10a-pay.md, study-10a-routes.md, study-us-bls-9-14.md.\n% Codes (not printed): {m['codes']}\n\\chapter{{{m['title']}}}\\label{{ch:{slug}}}\n\\omimg{{book10/ai/{m['img']}.jpg}}{{0.82\\linewidth}}{{{m['caption']}}}\n",
'\\begin{ataglance}\n'+'\n'.join(gl)+'\n\\end{ataglance}\n',
'\\section{The job}\n'+body('job'),'',f'\\input{{parts/book10/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)\n',
'\\section{A working day}\n'+body('day'),'','\\section{Routes in}\n'+body('routes'),'',
diag('routemap','box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,\n    text width=2.9cm, minimum height=1.1cm}, >=Stealth'),'',
'\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{@{}l>{\\raggedright\\arraybackslash}Xc>{\\raggedright\\arraybackslash}p{4.1cm}@{}}\n\\toprule\nCountry & Usual qualification (local name, English gloss) & Years & Rule or requirement \\\\\n\\midrule\n'+'\n'.join(rows)+'\n\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n',
body('moving'),'','\\FloatBarrier\n\\section{How selective it is, and where to study}\n'+body('study'),'',
'\\Needspace*{0.15\\textheight}\n\\section{Pay by experience}\n\\begin{measure}[what the figures measure]\n'+mt+'\n% ledger: '+ids(mi)+'\n\\end{measure}\n',
f'\\begin{{figure}}[!htb]\n\\begin{{datedfloat}}{{2026}}\n\\input{{figdata/out/{slug}_pay.tex}}\n\\end{{datedfloat}}\n\\end{{figure}}\n',
f"\\paychart{{{slug}}}{{{m['paycap']}}}\n",body('payx'),'',
'\\Needspace*{0.2\\textheight}\n\\section{Working conditions}\n'+body('cond',''),'','\\section{Where it leads}\n'+body('leads0'),'',
diag('leadmap','role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,\n    align=center, text width=2.6cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth'),'',
body('leads'),'','\\section{Related careers}\n'+body('related'),f'\\label{{ch:{slug}:end}}\n']
open(f'parts/book10/careers/{slug}.tex','w',encoding='utf8').write('\n'.join(T))
g=f'parts/book10/groups/{group}.tex'; s=open(g).read(); line=f'\\input{{parts/book10/careers/{slug}}}'
if line not in s:
    s=re.sub(r'(?m)^%\s*(\\part\{)',r'\1',s).rstrip('\n')+'\n'+line+'\n'; open(g,'w').write(s)
subprocess.run(['python3','tools/ai_stubs.py'],capture_output=True)
