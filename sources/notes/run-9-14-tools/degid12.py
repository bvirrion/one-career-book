"""Adds the shared ledger rows on degree lengths to route-table rows of Book 12 whose length no cited row holds (list: output of number_check in argv[1]); -w writes"""
import re,sys
B=dict(France='scideg:fr-lic',Netherlands='scideg:nl-ba',Spain='teach:es-grado',Portugal='dev:pt-lic',Brazil='scideg:br-bio',India='dev:in-ug',Indonesia='dev:id-s1')
B.update({'Saudi Arabia':'dev:sa-bach','United States':'dev:us-bach-years','United Kingdom':'dev:uk-degree-years'})
M=dict(France='dev:fr-master',Portugal='teach:pt-master',Indonesia='scideg:id-phd')
D=dict(France='scideg:fr-phd',Netherlands='scideg:nl-phd',Spain='scideg:es-phd',Portugal='scideg:pt-phd',India='scideg:in-phd',Indonesia='scideg:id-phd')
D.update({'Saudi Arabia':'scideg:sa-phd','United States':'scideg:us-sed-time','United Kingdom':'scideg:uk-phd'})
t=open(sys.argv[1]).read(); w='-w' in sys.argv
for m in re.finditer(r'^(\S+)\.tex:(\d+)\s',t,re.M):
    f=f'parts/book12/careers/{m[1]}.tex'; L=open(f).read().split('\n'); i=int(m[2])-1; l=L[i]
    k=re.match(r'([A-Z][\w ]+?) & (.*?) & (.*?) & (.*?)\\\\(% ledger: (.*))?$',l)
    if not k or k[1] not in B or not re.search(r'year|\+',k[3]): continue
    c=k[1]; r=k[2].lower(); a=[B[c]]
    if c in M and re.search(r"master|mestrado|máster",r): a.append(M[c])
    if c in D and re.search(r'doct|phd|doutor',r): a.append(D[c])
    if not re.search(r"licen|bachelor|bacharel|degree|grado|sarjana|s1|master|doct|sc\b|ba\b|letras|psicolog|hbo|studies|ciên|filosof|college|university",r): print('??',m[1],l[:150]); continue
    have=[z.strip() for z in (k[6] or '').split(',') if z.strip()]
    if c=='Spain' and 'scideg:es-ba' in have or c=='Netherlands' and 'dev:nl-hbo' in have and len(a)==1: continue
    n=have+[z for z in a if z not in have]
    if n==have: continue
    print(m[1],'|',c,'|',k[2][:60],'|',k[3],'| +',' '.join(z for z in n if z not in have))
    if w: L[i]=l.split('\\\\% ledger')[0]+'\\\\% ledger: '+', '.join(n); open(f,'w').write('\n'.join(L))
