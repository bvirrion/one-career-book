import os; os.chdir('/home/bvirrion/repositories/one-course/one-career-book')
import re,glob,os,subprocess
tex=open('parts/book12/groups/psychology.tex').read()+open('parts/book12/groups/social-work-and-guidance.tex').read()+open('parts/book12/groups/social-sciences-and-heritage.tex').read()
C={'France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom'}
def val(s):
    v=[float(a)*{'k':1e3,'M':1e6,'':1}[b] for a,b in re.findall(r'\\num\{([\d.]+)\}([kM]?)',s)]
    return sum(v)/len(v) if v else None
for f in sorted(glob.glob('parts/book12/careers/*.tex')):
    s=os.path.basename(f)[:-4]
    if s not in tex: continue
    p=f'figdata/out/{s}_pay.tex'
    if not os.path.exists(p): continue
    t={};cur=None
    for l in open(p):
        c=l.split('&')[0].strip()
        if c in C: cur=c
        if (c=='United States') or 'in USD' in c:
            cells=l.split('\\\\')[0].split(' & ')[1:]
            t[cur]=[val(x) for x in cells]
    e={k:v[0] for k,v in t.items() if v[0]}; d={k:v[3] for k,v in t.items() if v[3]}
    g=re.search(r'From .*?\.\s*(?:\\\\|\}|$)|[^\n]*at the start[^\n]*',open(f).read())
    print(s,'| start',min(e,key=e.get),round(min(e.values())),max(e,key=e.get),round(max(e.values())),'| ten',min(d,key=d.get),round(min(d.values())),max(d,key=d.get),round(max(d.values())))
    print('    ',g.group(0)[:330] if g else None)
