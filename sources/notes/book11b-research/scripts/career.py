"""Own authoring helper (half 11B). career.py facts <spec.py> writes ledger + pay CSV + people + prompt; career.py text <slug> converts w/<slug>.txt to the profile."""
import sys,re,os,csv,importlib.util,subprocess
ROOT='/home/bvirrion/repositories/one-course/one-career-book'; W='/tmp/claude-1000/s/970553487341/scratchpad/book11b/w'
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',**{'in':'India','id':'Indonesia'},sa='Saudi Arabia',us='United States',uk='United Kingdom')
CUR=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',**{'in':'INR','id':'IDR'},sa='SAR',us='USD',uk='GBP')
PT=['0','2-3','5','10']; D='2026-12-23'
def load(slug):
    s=importlib.util.spec_from_file_location('spec',f'{W}/{slug}.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def num(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.') if isinstance(x,float) else str(x)
def facts(slug):
    m=load(slug); p=m.PREFIX; ex=lambda s:' '.join(i if ':' in i else f'{p}:{i}' for i in s.replace(',',' ').split())
    est=[];rows=[]
    for cc,c in m.PAY.items():
        if c=='none' or (isinstance(c,tuple) and c[0]=='none'):
            rows.append([cc,'none']+['']*7+[ex(c[1]),'','']); continue
        period,per,year,note,src,cells=c
        for i,(k,lo,hi,ids,method) in enumerate(cells):
            hi=lo if hi is None else hi; ids=ex(ids)
            if k=='E':
                e=f'{p}:{cc}-est-{PT[i]}'; unit=f"{CUR[cc]} a {period}"
                v=num(lo) if lo==hi else f'{num(lo)}; {num(hi)}'
                est.append(f"| {e} | Estimate, {CN[cc]} {PT[i].replace('-','--')} years: {method} ({ids.replace(' ',', ')}) | {v} | {unit} | {src} | {D} |")
                ids=e+' '+ids
            rows.append([cc,PT[i],num(lo),num(hi),period,per,year,k,'base',ids,note if i==0 else '',method if k=='E' else ''])
    with open(f'{ROOT}/data/pay/{slug}.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(',')); w.writerows(rows)
    with open(f'{ROOT}/sources/ledger/{slug}.md','w') as f:
        f.write(f"# Ledger --- {m.NAME} (prefix `{p}`), Book 11, no. {m.NO}, written {D}\n\n{m.HEAD.strip()}\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n")
        for k,n,u in m.SRC: f.write(f'| {k} | {n} | {u} |\n')
        have={s[0] for s in m.SRC}; need={r[4] for r in m.ROWS}|{c[4] for c in m.PAY.values() if len(c)>4}
        for k in sorted(need-have):
            g=subprocess.run(['grep','-rhm1','-F',f'| {k} | ','sources/ledger/study-11b-pay.md','sources/data_ledger.md','sources/ledger/'],cwd=ROOT,capture_output=True,text=True).stdout.split('\n')
            g=[x for x in g if x.startswith(f'| {k} |') and 'http' in x]
            if g: f.write(g[0]+'\n')
            else: print('NO SOURCE',k)
        f.write('\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n')
        for r in m.ROWS: f.write(f"| {p}:{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {D} |\n")
        f.write('\n'.join(est)+'\n')
    pl,b5,r,why=m.PEOPLE
    open(f'{ROOT}/parts/book11/people/{slug}.tex','w').write(f"""% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {why}
\\section{{Who does this job}}

\\omBigFiveChart{{{pl}}}{{{', '.join(f'{t-20 if t-20>3 else 3}/{t+18 if t+18<97 else 97}/{t}' for t in b5)}}}

\\omReasoningChart{{{pl}}}{{{pl}}}{{{r[0]}}}{{12}}{{{r[1]}}}{{12}}
""")
    open(f'{ROOT}/images/book11/ai/batch_{slug}.txt','w').write(f"{slug}-{m.IMG[0]} | 3:2\n{m.IMG[1].strip()} Landscape format, realistic photograph style, ordinary natural faces, not any real person.\nNo readable text, no numbers on displays, no logo or brand.\n")
    r=subprocess.run(['python3','tools/pay_table.py',slug],cwd=ROOT,capture_output=True,text=True); print(r.stdout[-600:],r.stderr[-1500:])
    u=f'{ROOT}/figdata/out/{slug}_usd.csv'; print(open(u).read() if os.path.exists(u) else 'no usd')
    print('E',sum(1 for x in rows if x[1] in PT and x[7]=='E'),{cc:sum(1 for x in rows if x[0]==cc and x[7]=='E') for cc in CN})
def usd(slug):
    d={}
    for r in csv.DictReader(open(f'{ROOT}/figdata/out/{slug}_usd.csv')): d[(r['cc'],r['point'])]=r
    return d
def text(slug):
    m=load(slug); p=m.PREFIX; t=open(f'{W}/{slug}.txt').read()
    ex=lambda s:', '.join(i if ':' in i else f'{p}:{i}' for i in s.replace(',',' ').split())
    pays=list(csv.DictReader(open(f'{ROOT}/data/pay/{slug}.csv'))); u=usd(slug)
    allids=[]; 
    for r in pays:
        for i in r['ledger'].split():
            if i not in allids: allids.append(i)
    nE=sum(1 for r in pays if r['kind']=='E')
    def money(g):
        cc,pt,h=g.group(1),g.group(2),g.group(3); r=u[(cc,{'2':'2-3'}.get(pt,pt))]
        lo,hi=[int(round(float(r[k]))) for k in ('usd_low','usd_high')]
        if h=='h': return f'\\usd{{{hi}}}'
        if h=='r' and lo!=hi: return f'\\usd{{{lo}}}--\\usd{{{hi}}}'
        return f'\\usd{{{lo}}}'
    t=re.sub(r'\{\{([a-z]{2})(\d+)([hr]?)\}\}',money,t).replace('{{E}}',str(nE)+(' cell' if nE==1 else ' cells'))
    t=re.sub(r'(\d) %',r'\1~\\%',t)
    out=[]; lines=t.split('\n'); i=0
    head={}
    while lines[i].startswith('!'):
        k,v=lines[i][1:].split(' ',1); head[k]=v; i+=1
    title=head['title']
    o=out.append
    o(f"% Profile: {m.NAME} (Book 11, no. {m.NO}, written {D}, half B). Facts: sources/ledger/{slug}.md ({p});\n% shared rows from study-11b-pay.md (lawbpay) and others named in the comments.\n% Codes (not printed): {m.CODES}")
    o(f"\\chapter{{{title}}}\\label{{ch:{slug}}}\n\\omimg{{book11/ai/{slug}-{m.IMG[0]}.jpg}}{{0.72\\linewidth}}{{{head['cap']}}}\n\n\\begin{{ataglance}}")
    for k,l in (('job','The job'),('route','Route in'),('lic','Licence'),('pay','Pay'),('hours','Hours'),('status','Status')):
        v,ids=head[k].rsplit('§',1); o(f"\\glance{{{l}}}{{{v.strip()}}}% ledger: {ex(ids)}")
    o('\\end{ataglance}\n')
    def led(s):
        parts=re.split(r'\s*§([A-Za-z0-9:,\-]+)',s); r=''
        for j in range(0,len(parts)-1,2): r+=(parts[j].strip() if j==0 else parts[j].strip())+' % ledger: '+ex(parts[j+1])+'\n'
        r+=parts[-1].strip(); return r.rstrip('\n')
    def table(kind,rows):
        if kind=='routes':
            sp=r'@{}l>{\raggedright\arraybackslash}Xc>{\raggedright\arraybackslash}p{4.4cm}@{}'; h=r'Country & Usual route (local name) & Length & Entry \\'
            sp=sp.replace('Xc>','X>{\\raggedright\\arraybackslash}p{2.6cm}>')
        else:
            sp=r'@{}l>{\raggedright\arraybackslash}p{5.6cm}>{\raggedright\arraybackslash}X@{}'; h=r'Country & School or competition & Places and selectivity \\'
        o('\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n{\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabularx}{\\linewidth}{'+sp+'}\n\\toprule\n'+h+'\n\\midrule')
        for r in rows:
            c=[x.strip() for x in r.split('|')]; o(' & '.join(c[:-1])+' \\\\% ledger: '+ex(c[-1]))
        o('\\bottomrule\n\\end{tabularx}}\n\\end{datedfloat}\n\\end{figure}\n')
    def flow(cap,ids,rows):
        pos={}; o('\\begin{omfigure}\n\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center,\n    text width=2.9cm, minimum height=1.0cm}, >=Stealth]')
        for r in rows:
            if '>' in r and len(r)<9:
                a,b=[x.strip() for x in r.split('>')]; (xa,ya),(xb,yb)=pos[a],pos[b]
                if xa==xb: s,e=('south','north') if ya>yb else ('north','south')
                else: s,e=('east','west') if xb>xa else ('west','east')
                o(f'\\draw[->, omCard] ({a}.{s}) -- ({b}.{e});')
            else:
                n,x,y,tx=r.split(None,3); pos[n]=(float(x),float(y)); o(f'\\node[box] ({n}) at ({float(x)*4.2:.1f},{y}) {{{tx}}};')
        o('\\end{tikzpicture}% ledger: '+ex(ids)+'\n\\par\\smallskip{\\small '+cap.strip()+'}\n\\end{omfigure}\n')
    def rmap(cap,ids,rows):
        top=[x.strip() for x in rows[0].split('|')]; lat=[x.strip() for x in rows[1].split('|')]; at=int(rows[2]) if len(rows)>2 else 1
        o('\\begin{omfigure}\n\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize,\n    align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]')
        for j,x in enumerate(top): o(f'\\node[role] (t{j}) at ({4.2*j:.1f},0) {{{x}}};')
        for j,x in enumerate(lat): o(f'\\node[lat] (b{j}) at ({4.2*j:.1f},-2.5) {{{x}}};')
        for j in range(len(top)-1): o(f'\\draw[->, omCard] (t{j}.east) -- (t{j+1}.west);')
        o(f'\\draw[omCard, dashed] (t{at}.south) -- ({4.2*at:.1f},-1.4); \\draw[omCard, dashed] (0,-1.4) -- ({4.2*(len(lat)-1):.1f},-1.4);')
        o('\\foreach \\n in {'+','.join(f'b{j}' for j in range(len(lat)))+'} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}')
        o('\\end{tikzpicture}% ledger: '+ex(ids)+'\n\\par\\smallskip{\\small '+cap.strip()+'}\n\\end{omfigure}\n')
    initem=False
    while i<len(lines):
        l=lines[i]; i+=1
        if initem and not l.startswith('- '): o('\\end{itemize}\n'); initem=False
        if not l.strip(): continue
        if l.startswith('# '):
            o(f'\\section{{{l[2:].strip()}}}')
        elif l.startswith('@people'): o(f'\\input{{parts/book11/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)\n')
        elif l.startswith('@measure '): o('\\begin{measure}\n'+l[9:].strip()+' % ledger: '+', '.join(allids)+'\n\\end{measure}\n\n\\begin{figure}[!htb]\n\\begin{datedfloat}{2026}\n\\input{figdata/out/'+slug+'_pay.tex}\n\\end{datedfloat}\n\\end{figure}\n')
        elif l.startswith('@chart '): o('\\paychart{'+slug+'}{'+l[7:].strip()+'}\n')
        elif l.startswith('@raw '): o(l[5:]+'\n')
        elif l.startswith(('@routes','@schools','@flow','@map')):
            b=[]
            while i<len(lines) and lines[i].strip(): b.append(lines[i]); i+=1
            k=l[1:].split()[0]
            if k in('routes','schools'): table(k,b)
            else:
                cap,ids=l[len(k)+1:].rsplit('§',1); (flow if k=='flow' else rmap)(cap,ids,b)
        elif l.startswith('- '):
            if not initem: o('\\begin{itemize}'+('[nosep]' if l.startswith('- >') else '')); initem=True
            s=l[2:].lstrip('> ')
            g=re.match(r'([^:]+?): (.*)',s); 
            if '[nosep]' in ''.join(out[-3:]) or l.startswith('- >'): 
                a,b=s.split(' :: '); mc=re.fullmatch(r'\\cref\{ch:([a-z-]+)\}',a)
                if mc:
                    mt=re.search(r'\\chapter\{([^}]*)\}',open(f'{ROOT}/parts/book11/careers/{mc.group(1)}.tex').read()); a=f'{mt.group(1)} ({a})'
                mm=re.match(r'(.*?)( \(.*\))?$',a); o(f'\\item \\textbf{{{mm.group(1)}}}{mm.group(2) or ""}: {b}')
            else: o(led(f'\\item \\textbf{{{g.group(1)}.}} {g.group(2)}'))
        else:
            g=re.match(r'\*\*(.+?)\*\* (.*)',l)
            o(led(f'\\paragraph{{{g.group(1)}}} {g.group(2)}' if g else l)+'\n')
    if initem: o('\\end{itemize}')
    o(f'\\label{{ch:{slug}:end}}')
    s='\n'.join(out)+'\n'
    # wrap long lines at 140 outside comments
    res=[]
    for l in s.split('\n'):
        body,cm=(l,'') 
        mt=re.search(r'(?<!\\)%',l)
        if mt: body,cm=l[:mt.start()],l[mt.start():]
        if len(body)>140 and '&' not in body and not body.startswith(('\\glance','\\node','\\omimg','\\paychart','%')):
            ws=body.split(' '); cur=''; 
            for w in ws:
                if len(cur)+len(w)>138: res.append(cur); cur=w
                else: cur=(cur+' '+w) if cur else w
            res.append(cur+cm)
        else: res.append(l)
    s='\n'.join(res); s=re.sub(r'\n{3,}','\n\n',s)
    open(f'{ROOT}/parts/book11/careers/{slug}.tex','w').write(re.sub(r'(?<=\d) \\%',r'~\\%',s))
    g=f"{ROOT}/parts/book11/groups/{'compliance' if m.NO<=5 else 'public-administration'}.tex"; c=open(g).read().replace('\n%\\part','\n\\part'); line=f'\\input{{parts/book11/careers/{slug}}}\n'
    if line not in c: c=c.rstrip('\n')+'\n'+line
    open(g,'w').write(c)
    print('words',len(re.sub(r'%.*','',s).split()))
if __name__=='__main__':
    {'facts':facts,'text':text}[sys.argv[1]](sys.argv[2])
