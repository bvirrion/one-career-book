import sys,re,os
S='/tmp/claude-1000/s/970553487341/scratchpad/book9b/'; cc=sys.argv[1]
pat={'fr':(r'Voir la description de poste',r'\d+ ?(à|-|ou|et)? ?\d* ?ans|expérience'),'in':(r'View job description',r'\d+ ?(-|to|\+)? ?\d* ?years|experience'),'nl':(r'Bekijk vacature|Vacature',r'\d+ ?(-|tot)? ?\d* ?jaar|ervaring')}[cc]
for p in open(S+cc+'-list.txt'):
    p=p.strip(); m=re.search(r'jn-\d+-\d+',p); t=S+'dl/'+cc+'-'+m[0]+'/t.txt'
    if not os.path.exists(t): continue
    L=open(t,errors='replace').read().split('\n')
    a=next((x.split(re.search(pat[0],x)[0])[0] for x in L if re.search(pat[0],x) and re.search(r'\d',x)),'')
    e=[x[:140] for x in L if re.search(pat[1],x,re.I) and 'Voir la' not in x and len(x)>25][:2]
    if re.search(r'\d',a): print('#',re.sub(r'%C3%[A-F0-9]{2}','_',p[12:]).replace('/ref/',' '),'|',a[:90],'|','~'.join(e))
