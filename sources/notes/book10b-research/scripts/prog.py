"""prog.py slug : fill the row of BOOK10B_PROGRESS.md for one career from its files; prog.py --next 'text' ; prog.py --stint 'text'"""
import sys,csv,re,collections
R='/home/bvirrion/repositories/one-course/one-career-book/'; P=R+'sources/BOOK10B_PROGRESS.md'; s=open(P,encoding='utf8').read()
if sys.argv[1]=='--next': s=re.sub(r'\*\*Next:\*\* .*',lambda m:'**Next:** '+sys.argv[2],s,count=1)
elif sys.argv[1]=='--stint': s=s.rstrip('\n')+'\n- '+sys.argv[2]+'\n' if '## Stints' in s else s.rstrip('\n')+'\n\n## Stints\n\n- '+sys.argv[2]+'\n'
else:
    g=sys.argv[1]; c=list(csv.DictReader(open(R+f'data/pay/{g}.csv'))); k=collections.Counter(r['kind'] for r in c); e=collections.Counter(r['cc'] for r in c if r['kind']=='E')
    own=sum(1 for l in open(R+f'sources/ledger/{g}.md') if re.match(r'\| [a-z]+:',l)) 
    aux=open(R+f'build/book10b/ch/one_career_book_10_{g}.aux').read(); a=re.search(r'\\newlabel\{ch:%s:end\}\{\{[^}]*\}\{(\d+)\}'%g,aux)
    pg=a.group(1) if a else '?'
    L=s.split('\n')
    for i,l in enumerate(L):
        if f'| {g} |' in l:
            f=l.split('|'); f[5]=' done 23 Dec (stint 4); every page looked at '; f[6]=f' {pg} '; f[7]=f' {own} '
            f[8]=f" {k['E']}: "+' '.join(x+str(e[x]) for x in 'fr nl es pt br in id sa us uk'.split() if e[x])+' ('+', '.join(f'{x} {k[x]}' for x in 'GASOR')+') '; L[i]='|'.join(f); print(L[i])
    s='\n'.join(L)
open(P,'w',encoding='utf8').write(s)
