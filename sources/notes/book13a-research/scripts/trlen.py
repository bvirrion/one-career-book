# trlen.py : adds the rows that carry the length of the degree to the route tables (TR) of the specs
import re,glob
C='France|Netherlands|Spain|Portugal|Brazil|India|Indonesia|Saudi Arabia|United States|United Kingdom'
for f in sorted(glob.glob('n[0-9][0-9].txt')+glob.glob('old/c*.txt')):
    out=[];ch=0
    for l in open(f):
        m=re.match(r'(%s) \| (.*) \| (.*) \| (.*) ## (.*)$'%C,l.rstrip('\n'))
        if m and re.search(r'\d',m[3]):
            c,r,n,ids=m[1],m[2],m[3],m[5]; add=[]
            if c=='Brazil' and re.search(r'^(degree|bachelor)',r) and re.match(r'(4|5)( to 5)? years',n): add=['artasch:br-len']
            if c=='India' and 'years' in n:
                if re.search('achelor of design|BDes',r) and 'nift' not in ids: add+=['artasch:in-bdes']
                if 'fine arts' in r and 'bachelor of' in r: add+=['artasch:in-bfa']
                if 'BArch' in r: add+=['artasch:in-barch']
            if c=='Portugal' and re.search('licenciatura|^degree',r): add+=['artbsch:pt-lic']
            if c=='Portugal' and re.search('5 years',n): add+=['artasch:pt-arch']
            if c=='United States' and re.search('achelor|^degree',r) and '4' in n: add+=['scideg:us-wisc']
            if c=='Spain' and re.search('grado|^degree',r): add+=['scideg:es-ba']
            if c=='France' and 'licence}' in r: add+=['scideg:fr-lic']
            if c=='Netherlands' and re.search('bachelor|^hbo|loc.hbo',r): add+=['scideg:nl-ba']
            if c=='United Kingdom' and re.search('degree|bachelor',r) and re.match('3',n): add+=['scideg:uk-york']
            if c=='France' and re.search(r'5|3 \+ 2',n) and 'architecte}' not in r: add+=['gallman:fr-p1']
            add=[a for a in add if a not in ids]
            if add: l=l.rstrip('\n')+', '+', '.join(add)+'\n'; ch+=1
        out.append(l)
    open(f,'w').write(''.join(out)); print(f,ch,end='; ')
