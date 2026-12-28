import re
S=open('sources/notes/book10b-research/scripts/slugs.txt').read().split()
B=r'\loc{Bachillerato} or a vocational course'
for s in S:
    p='parts/book10/careers/%s.tex'%s; L=open(p).read().split('\n'); n=0
    for i,l in enumerate(L):
        m=re.match(r'^(\w[\w ]+?) & (.*) & ([^&]*?) \\\\(.*)$',l)
        if not m: continue
        c,mid,e,rest=m.groups(); o=e
        if re.fullmatch(r'Courses? of [\d,]+(?: (?:and|or) [\d,]+)? hours',e):
            e=B if c=='Spain' else '--'
            if c=='Spain': rest=rest.replace('% ledger: ','% ledger: offiman:es-af, ',1)
        elif e.startswith('Adult course of 1,920'): e='After class 9 (course for adults)'
        elif e.startswith('9th class; 210'): e='After class 9 (course for adults)'
        elif e.startswith('Gadjah Mada'): e='school record or national test'
        elif re.search(r'(call it necessary|of managers asked|of supply chain managers for new staff)$',e): e='Depends on the college' if 'Secondary' not in mid else '--'
        elif e.startswith('Diploma named by'): e='--'
        elif e in('Several years in buying',): e='2 to 3 A levels for a degree'
        elif e in('Then several years of experience',): e='Depends on the college'
        elif e=='State shipyard: 4 years of experience': e='--'
        elif e.startswith('Better than 85'): e='common test CAT'
        elif e=='3 years in sales' or e.startswith('Recruiters '): e='Competitive examination or application file'
        elif e.startswith('One to five years of commercial'): e=r'\loc{Havo}, \loc{vwo} or mbo level 4'
        elif e.startswith('Grade average'): e='Preparatory year with an average of 3.00'
        elif e.startswith('Two or three years with'): e='Application file or competitive examination'
        if e!=o: L[i]='%s & %s & %s \\\\%s'%(c,mid,e,rest); n+=1; print(s,c,'|',o,'->',e)
    open(p,'w').write('\n'.join(L))
