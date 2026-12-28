import sys,re,os
S='/tmp/claude-1000/s/970553487341/scratchpad/book9b/'
for p in open(S+sys.argv[1]):
    p=p.strip(); m=re.search(r'jn-\d+-\d+',p); t=S+'dl/es-'+m[0]+'/t.txt'
    if not os.path.exists(t): continue
    L=open(t,errors='replace').read().split('\n')
    a=next((re.match(r'.*?por (año|mes|day|día)',x)[0] for x in L if 'Ver descripción del puesto' in x and re.match(r'.*?por (año|mes|day|día)',x)),'')
    s=[x[:90] for x in L if re.search(r'(brut|salari)',x,re.I) and re.search(r'\d',x)][:1]
    e=[x[:150] for x in L if re.search(r'\d+ ?(-|a|y)? ?\d* ?años|experiencia (previa|mínima)',x,re.I) and 'trayectoria' not in x][:2]
    if a or s: print('#',re.sub(r'%C3%[A-F0-9]{2}','_',p[12:]).replace('/ref/',' '),'|',a[:80],'|',*s,'|','~'.join(e))
