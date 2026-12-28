"""Closing pass of Book 14: fill, dash or drop the 'none found' cells. Edits in fill14.txt:
R|slug|Country|length|entry|ledger add      S|slug|Country|text|ledger add     '=' keeps a cell, 'X' alone drops the row
Cells without an edit: route table -> '--' ; row with nothing -> dropped; school table -> dropped. A note names the dropped countries."""
import re,sys,glob,os
sys.path.insert(0,'.')
B='parts/book14/careers/'
ed={}
for l in open('sources/notes/run-9-14-tools/fill14.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    p=l.split('|'); ed[(p[0],p[1],p[2])]=p[3:]
used=set()
F=re.compile(r'no(ne| figure| place)? ?(was )?found',re.I)
dry='-n' in sys.argv
def join(cs): return cs[0] if len(cs)==1 else ', '.join(cs[:-1])+' and '+cs[-1]
only=[a for a in sys.argv[1:] if a!='-n']
for f in sorted(glob.glob(B+'*.tex')):
    s=os.path.basename(f)[:-4]
    if only and s not in only: continue
    L=open(f).read().split('\n'); out=[];t=None;drop=[];n=0;kept=0
    for l in L:
        m=re.match(r'Country & (.*?)\\\\',l)
        if m: t='R' if 'route' in m[1] else 'S'; drop=[]; kept=0
        if t and '&' in l and '\\\\' in l and not m:
            body,_,com=l.partition('\\\\')
            c=[x.strip() for x in body.split(' & ')]; k=(t,s,c[0]); e=ed.get(k)
            if e: used.add(k)
            if e or F.search(body):
                n+=1
                led=com.split('ledger:')[-1].strip() if 'ledger:' in com else ''
                if e and e[0]=='X': vals=None
                elif t=='R':
                    v=list(c[1:4])
                    if e:
                        for i in (0,1):
                            if e[i]!='=': v[i+1]=e[i]
                        add=e[2] if len(e)>2 else ''
                        if len(e)>3 and e[3]: v[0]=e[3]
                    else: add=''
                    v=['--' if F.search(x) else x for x in v]
                    vals=None if v[1]=='--' and v[2]=='--' and not(e and len(e)>4) else v
                else:
                    if e: vals=[e[2] if len(e)>2 and e[2] else c[1],e[0]]; add=e[1] if len(e)>1 else ''
                    else: vals=None
                if vals is None:
                    loc=re.fullmatch(r'\\loc\{[^}]*\}',c[1]); 
                    drop.append(('the ' if c[0].startswith(('Neth','United')) else '')+c[0]+(f' ({c[1]})' if loc and t=='R' else '')); continue
                if add:
                    a=[x.strip() for x in add.split(',')]; old=[x for x in led.split(', ') if x and '-est-' not in x and not x.startswith(('scipay:in-l3',))]
                    if add.startswith('!'): old=[]; a=[x.lstrip('! ') for x in a]
                    led=', '.join(old+[x for x in a if x not in old])
                l=' & '.join([c[0]]+vals)+f' \\\\% ledger: {led}'
            kept+=1
        if t and l.startswith('\\bottomrule'): n0=kept
        out.append(l)
        if t and l.startswith('\\end{tabularx}'):
            if drop:
                q='No official page on the way in was found for ' if t=='R' else 'No figure on places or selection was found for '
                out.append('\\par\\smallskip{\\small '+q+join(drop)+'.}')
            if n: print(s,t,'changed',n,'dropped',len(drop),'left',kept, '<<<' if kept<4 else '')
            t=None;n=0
    if not dry: open(f,'w').write('\n'.join(out))
for k in ed:
    if k not in used and (not only or k[1] in only): print('UNUSED',k)
