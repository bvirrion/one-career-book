#!/usr/bin/env python3
"""mk.py spec.py : writes the files of one career (ledger, pay csv, people, chapter, picture prompt) from one spec, then the pay table.
Light markup of BODY: '# Section', 'P Title. text [[ids]]', 'T 5.00. text [[ids]]', '* Title. text [[ids]]', '!people !route !places !pay !flow !map !clear', other = paragraph.
Ids without a colon take the prefix. In MEASURE, @E@ = number of estimated cells."""
import sys,re,os,csv,subprocess
R='/home/bvirrion/repositories/one-course/one-career-book/'
sp={}; exec(open(sys.argv[1],encoding='utf8').read(),sp)
g=sp.get
slug,pre,no=sp['SLUG'],sp['PRE'],sp['NO']
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom'); CN['in']='India'
CC=['fr','nl','es','pt','br','in','id','sa','us','uk']
SH=dict(CN,nl='the Netherlands',us='the US',uk='the UK')
DATE=g('DATE','2026-12-23')
def ids(s):
    return ', '.join(x if ':' in x else pre+':'+x for x in re.split(r'[,\s]+',s.strip()) if x)
def led(line):
    m=re.search(r'\s*\[\[(.*?)\]\]\s*$',line)
    if not m: return line+'\n'
    return line[:m.start()]+' % ledger: '+ids(m[1])+'\n'
def srckey(i):
    import glob
    for r in sp['ROWS']:
        if pre+':'+r[0]==i: return r[4]
    for f in glob.glob(R+'sources/ledger/*.md'):
        for l in open(f,encoding='utf8'):
            if l.startswith(f'| {i} |'):
                k=l.split('|')[5].strip()
                if k not in sp['SOURCES']:
                    s=next((x for x in open(f,encoding='utf8') if x.startswith(f'| {k} |')),None)
                    if s: q=[c.strip() for c in s.split('|')]; sp['SOURCES'][k]=(q[2],q[-2])
                return k
    raise SystemExit('no source for '+i)
# ---------- pay
rows=[]; est=[]
for r in sp['PAY']:
    cc,pt,lo,hi,per,py,yr,kind,basis,idl,note,meth=(list(r)+['','',''])[:12]
    hi=lo if hi in (None,'') else hi
    i=ids(idl) if idl else ''
    auto=kind=='O' and (cc in('us','uk','nl','es') or 'avg' in i)  # ruling of 2026-12-23, 19:20: percentiles placed on years by us are E
    if auto: kind='E'; meth='published percentile, median or mean of the occupation, placed on this year of experience by us'
    if kind=='E':
        e=f'{pre}:{cc}-est-{pt}'; long_,src=('@m',srckey(i.split(', ')[0])) if auto else (g('EST',{}).get((cc,pt)) or g('EST',{})[cc])
        base=i.split(', ') if i else []
        v=f'{lo}' if lo==hi else f'{lo}; {hi}'
        cur=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP'); cur['in']='INR'
        est.append(f"| {e} | Estimate, {CN[cc]} {str(pt).replace('-','--')} years: {long_.replace('@m',meth)}{' ('+', '.join(base)+')' if base else ''} | {v} | {cur[cc]} a {per} | {src} | {DATE} |")
        i=' '.join([e]+base)
    else: i=i.replace(', ',' ')
    rows.append([cc,pt,lo,hi,per,py,yr,kind,basis,i,note,meth])
rows.sort(key=lambda r:(CC.index(r[0]),['0','2-3','5','10','-',''].index(str(r[1]))))
with open(R+f'data/pay/{slug}.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
    for r in rows: w.writerow(['' if x is None else x for x in r])
nE=sum(r[7]=='E' for r in rows)
# ---------- ledger
L=[f"# Ledger --- {slug} (prefix `{pre}`), Book 14, half B, no. {no}, written {DATE}\n",sp['NOTES'].strip()+'\n','## Sources\n','| key | source | URL |','|---|---|---|']
for k,(a,b) in sp['SOURCES'].items(): L.append(f'| {k} | {a} | {b} |')
L+=['','## Rows\n','| id | quantity | value | unit | source | accessed |','|---|---|---|---|---|---|']
seen=set()
for i,q,v,u,s in sp['ROWS']:
    assert i not in seen,i; seen.add(i); assert '|' not in q+str(v)+u,i
    L.append(f'| {pre}:{i} | {q} | {v} | {u} | {s} | {DATE} |')
L+=est
open(R+f'sources/ledger/{slug}.md','w').write('\n'.join(L)+'\n')
used=set()
# ---------- pay table, glance
print(subprocess.run(['python3','tools/pay_table.py',slug],cwd=R,capture_output=True,text=True).stdout[-300:])
U=[r for r in csv.DictReader(open(R+f'figdata/out/{slug}_usd.csv')) if r['usd_low']]
def ext(pt):
    x=[(float(r['usd_low']),float(r['usd_high'] or r['usd_low']),r['cc']) for r in U if r['point']==pt]
    a=min(x); b=max(x,key=lambda t:t[1]); return a[0],a[2],b[1],b[2]
a=ext('0'); b=ext('10')
def pid(cc,pt): return next(r[9] for r in rows if r[0]==cc and str(r[1])==pt).split()
n=lambda x:'%d'%round(x)
pl=[]
for x in pid(a[1],'0')+pid(a[3],'0')+pid(b[1],'10')+pid(b[3],'10'):
    if x not in pl: pl.append(x)
payline=f"From \\usd{{{n(a[0])}}} a year ({SH[a[1]]}) to \\usd{{{n(a[2])}}} ({SH[a[3]]}) at the start; after ten years from \\usd{{{n(b[0])}}} ({SH[b[1]]}) to \\usd{{{n(b[2])}}} ({SH[b[3]]})."
# ---------- tex
o=[f"% Profile: {sp['NAME']} (Book 14, half B, no. {no}, written {DATE}, stint {g('STINT',2)}). Facts: sources/ledger/{slug}.md ({pre}).",f"% Codes (not printed): {sp['CODES']}.",f"\\chapter{{{sp['TITLE']}}}\\label{{ch:{slug}}}",f"\\omimg{{book14/ai/{sp['IMG'][0]}.jpg}}{{0.72\\linewidth}}{{{sp['IMG'][1]}}}",'','\\begin{ataglance}']
for k,t in sp['GLANCE']:
    if k=='Pay': o.append(f"\\glance{{Pay}}{{{payline}}}% ledger: {', '.join(pl)}")
    else:
        m=re.search(r'\s*\[\[(.*?)\]\]\s*$',t); o.append(f"\\glance{{{k}}}{{{t[:m.start()]}}}% ledger: {ids(m[1])}")
o.append('\\end{ataglance}\n')
def arrows(E): return [f'\\draw[->, omCard] ({p}.{"south" if d else "east"}) -- ({q}.{"north" if d else "west"});' for p,q,*d in E]
def table(spec,cols,rows_,foot=''):
    out=['\\begin{figure}[!htb]','\\begin{datedfloat}{2026}','{\\footnotesize\\setlength{\\tabcolsep}{3pt}',f'\\begin{{tabularx}}{{\\linewidth}}{{{spec}}}','\\toprule',' & '.join(cols)+' \\\\','\\midrule']
    for cc,*c,i in rows_: out.append(CN.get(cc,cc)+' & '+' & '.join(c)+' \\\\% ledger: '+ids(i))
    return out+['\\bottomrule','\\end{tabularx}}','\\end{datedfloat}','\\end{figure}','']
RR='>{\\raggedright\\arraybackslash}'
inl=False
def close():
    global inl
    if inl: o.append('\\end{itemize}\n'); inl=False
for line in sp['BODY'].split('\n'):
    line=line.strip()
    if not line: continue
    if not line.startswith('* '): close()
    if line.startswith('# '):
        if line[2:]=='Pay by experience': o.append('\\needspace{16\\baselineskip}')
        o.append(f'\\section{{{line[2:]}}}')
    elif line.startswith('* '):
        if not inl: o.append('\\begin{itemize}'); inl=True
        m=re.match(r'\* (.*?[.!?])\s+(.*)',line); o.append(led(f'\\item \\textbf{{{m[1]}}} {m[2]}').rstrip())
    elif re.match(r'[PT] ',line):
        m=re.match(r'[PT] (\d+\.\d+\.|.*?\.)\s+(.*)',line); o.append(led(f'\\paragraph{{{m[1]}}} {m[2]}'))
    elif line=='!people': o.append(f'\\input{{parts/book14/people/{slug}}} % Who does this job: best-guess charts (user 2026-12-11)\n')
    elif line=='!clear': o.append('\\FloatBarrier\n')
    elif line=='!flow':
        N,E,i,cap=sp['FLOW']
        o+=['\\begin{omfigure}','\\begin{tikzpicture}[box/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center, text width=2.9cm, minimum height=1.05cm}, >=Stealth]']
        o+=[f'\\node[box] ({k}) at ({x*4.2:g},{y:g}) {{{t}}};' for k,x,y,t in N]
        o+=arrows(E); o+=['\\end{tikzpicture}% ledger: '+ids(i),f'\\par\\smallskip{{\\small {cap}}}','\\end{omfigure}','']
    elif line=='!map':
        top,lat,i,cap=sp['MAP']; fr=g('MAPFROM',1)
        o+=['\\begin{omfigure}','\\begin{tikzpicture}[role/.style={draw=omCard, fill=omGlance!10, rounded corners=2pt, font=\\footnotesize, align=center, text width=2.9cm, minimum height=1.05cm}, lat/.style={role, fill=white, dashed}, >=Stealth]']
        o+=[f'\\node[role] (t{j}) at ({j*4.2:g},0) {{{t}}};' for j,t in enumerate(top)]+[f'\\node[lat] (b{j}) at ({j*4.2:g},-2.5) {{{t}}};' for j,t in enumerate(lat)]
        o+=arrows([(f't{j}',f't{j+1}') for j in range(len(top)-1)])
        o+=[f'\\draw[omCard, dashed] (t{fr}.south) -- ({fr*4.2:g},-1.4); \\draw[omCard, dashed] (0,-1.4) -- ({(len(lat)-1)*4.2:g},-1.4);','\\foreach \\n in {'+','.join(f'b{j}' for j in range(len(lat)))+'} {\\draw[->, omCard, dashed] (\\n.north |- 0,-1.4) -- (\\n.north);}','\\end{tikzpicture}% ledger: '+ids(i),f'\\par\\smallskip{{\\small {cap}}}','\\end{omfigure}','']
    elif line=='!route': o+=table('@{}l'+RR+'X'+RR+f'p{{{g("RW",("3.6cm","4.4cm"))[0]}}}'+RR+f'p{{{g("RW",("3.6cm","4.4cm"))[1]}}}@{{}}',['Country','Usual route (local name)','Length','Entry'],sp['ROUTE'])
    elif line=='!places': o+=table('@{}l'+RR+f'p{{{g("PW","5.6cm")}}}'+RR+'X@{}',['Country',g('PLHEAD','School or employer'),'Places and selectivity'],sp['PLACES'])
    elif line=='!pay':
        al=[]
        for r in rows:
            for x in r[9].split():
                if x not in al: al.append(x)
        o+=['\\begin{measure}',sp['MEASURE'].strip().replace('@E@',str(nE))+' % ledger: '+', '.join(al),'\\end{measure}','','\\begin{figure}[!htb]','\\begin{datedfloat}{2026}',f'\\input{{figdata/out/{slug}_pay.tex}}','\\end{datedfloat}','\\end{figure}','',f"\\paychart{{{slug}}}{{Pay of {sp['CHART']} at entry and after 2--3, 5 and 10 years, in thousands of international dollars a year, converted at purchasing-power parity.}}",'']
    else: o.append(led(line))
close()
o+=['\\section{Related careers}','\\begin{itemize}[nosep]']
for t,ref,d in sp['RELATED']:
    p=R+f'parts/book14/careers/{ref}.tex' if ref else ''
    r=f' (\\cref{{ch:{ref}}})' if ref and (os.path.exists(p)) and ref in open(R+'sources/BOOK14B_PROGRESS.md').read() else (f' ({ref})' if ref.startswith('Book') else '')
    o.append(f'\\item \\textbf{{{t}}}{r}: {d}')
o+=['\\end{itemize}','',f'\\label{{ch:{slug}:end}}']
tex='\n'.join(o)+'\n'
open(R+f'parts/book14/careers/{slug}.tex','w').write(tex)
b5,rs,why=sp['PEOPLE']
open(R+f'parts/book14/people/{slug}.tex','w').write(f"""% Who does this job (CONTRIBUTING ruling 12): the heading and the two charts only. Every number is a BEST-GUESS
% ESTIMATE (no source, no ledger row); the charts print Source: none, best-guess estimate.
% Reasoning: {why}
\\section{{Who does this job}}

\\omBigFiveChart{{{sp['PLURAL']}}}{{{b5}}}

\\omReasoningChart{{{sp['PLURAL']}}}{{{sp['SHORT']}}}{{{rs[0]}}}{{{rs[1]}}}{{{rs[2]}}}{{{rs[3]}}}
""")
tail="Landscape format, realistic photograph style, ordinary natural faces, not any real person. No readable text, no numbers, no badges or insignia, no logo or brand, no flag."
open(R+f'images/book14/ai/batch_{slug}.txt','w').write(f"{sp['IMG'][0]} | 3:2\n{sp['IMG'][2].strip()}\n{tail}\n")
al=set(re.findall(r'(?<![\w-])'+pre+r':[\w-]+',tex)); own={pre+':'+x for x in seen}|{e.split('|')[1].strip() for e in est}
print('E cells',nE,{c:sum(r[7]=='E' and r[0]==c for r in rows) for c in CC if any(r[7]=='E' and r[0]==c for r in rows)},'own rows',len(own)); print('missing',sorted(al-own)); print('unused',sorted(own-al))
