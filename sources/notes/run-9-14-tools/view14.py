"""Short view of a chapter of Book 14: text without ledger comments, tables, TikZ reduced to its nodes; pay file by country.
view14.py <slug> [ids]   (ids: keep the ledger comments)"""
import sys,re,csv,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')
s=sys.argv[1]; ids='ids' in sys.argv
t=open(f'{R}/parts/book14/careers/{s}.tex').read()
tik=False
for l in t.split('\n'):
    if l.startswith('%') or not l.strip(): continue
    if '\\begin{tikzpicture}' in l: tik=True
    if tik:
        n=re.findall(r'\\node\[(\w+)[^\]]*\]\s*\((\w+)\)[^{]*(\{.*?\});',l)
        for a in n: print('   N',*a)
        if '\\end{tikzpicture}' in l: tik=False
        continue
    if re.match(r'\\(begin|end|setlength|toprule|midrule|bottomrule|input|FloatBarrier|label)|\{\\footnotesize',l) and 'measure' not in l: continue
    if not ids: l=re.sub(r'\s*% ledger:.*','',l)
    print(l)
if 'nocsv' not in sys.argv:
    d={}
    for r in csv.DictReader(open(f'{R}/data/pay/{s}.csv')): d.setdefault(r['cc'],[]).append(r)
    for cc,rs in d.items():
        o=[]
        for r in rs:
            if r['point']=='none': o.append('NONE');continue
            k=float(r['per_year'] or 1); f=lambda v:'%.5g'%(v/1000)
            a,b=float(r['low'])*k,float(r['high'])*k
            o.append(r['point']+': '+f(a)+('-'+f(b) if a!=b else '')+r['kind']+('+' if r['basis']=='total' else '')+(' ['+r['method']+']' if r['method'] else ''))
        print('$',cc,'; '.join(o),'|| NOTE:',' '.join(r['note'] for r in rs if r['note']),'(',rs[0]['year'],')')
