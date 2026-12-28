import re
S=open('sources/notes/book10b-research/scripts/slugs.txt').read().split()
KEEP={'general-manager','economist'}
C=[(r'Carlos III[^&]*?of 14 marks[^&]*?|Business at Carlos III: 11\.566 of 14 marks|Carlos III, Madrid: 12\.444 of 14 marks','entrance mark of the university'),
(r'Lisbon, ISEG: (?:137 places|168\.6 of 200 points(?: in management)?)','marks and a national examination'),
(r'(?:national test: 2,782 candidates, 90 places|Universitas Indonesia: 90 places(?: for|,) 2,782(?: candidates)?|Universitas Indonesia: 2,782 candidates, 90 places)','school record or national test'),
(r'HEC Paris: 415 places after (?:a )?preparatory class','examination after a preparatory class'),
(r'FGV São Paulo: full day until semester 5','--'),
(r'IIM Kozhikode(?: and others: common test CAT|: under 1\\,\\% of candidates)','common test CAT'),
(r'(?:Ahmedabad: 414 students on the course|IIM Ahmedabad: two-year course, 414 students)','common test CAT'),
(r'Saint-Nazaire: 100 places, 989 applicants|Chevilly-Larue BTS: 35 places, 1,186 applicants','school record')]
for s in S:
    p='parts/book10/careers/%s.tex'%s; L=open(p).read().split('\n'); n=0
    for i,l in enumerate(L):
        if ' & ' not in l or s in KEEP: continue
        a=l
        for r,t in C: a=re.sub(r'& *(?:'+r+r') *\\\\','& '+t.replace('\\','\\\\')+r' \\\\',a)
        if s!='sales-manager': a=a.replace('business administration, 136 credit hours','business administration')
        a=re.sub(r'& *136 credit hours[^&]*?\\\\',r'& -- \\\\',a) if s!='sales-manager' else a
        if a!=l: n+=1; L[i]=a
    open(p,'w').write('\n'.join(L)); print(s,n,end='; ')
