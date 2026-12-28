"""apply.py <file>: edits of chapters. @slug; @@ intro | day | p:Heading | del:Heading | after:Heading | li:Heading. Prose ends with "% ledger: ids"."""
import re,sys
def nthm(rx,t,n):
    L=list(re.finditer(rx,t));return L[n-1] if len(L)>=n else None
cur=None;kind=None;buf=[];E=[]
def flush():
    if kind: E.append((cur,kind,'\n'.join(buf).strip()))
for l in open(sys.argv[1],encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@@ '): flush();kind=l[3:].strip();buf=[]
    elif l.startswith('@'): flush();kind=None;buf=[];cur=l[1:].strip()
    else: buf.append(l)
flush();bad=0
for s,k,x in E:
    p=f'parts/book9/careers/{s}.tex';t=open(p,encoding='utf8').read();x=x.replace("\\'","'")
    if k=='intro': m=re.search(r'(?s)(?<=\\section\{The job\}\n).*?(?=\n\\begin\{itemize\})',t);n=x+'\n'
    elif k=='day': m=re.search(r'(?s)(?<=\\section\{A working day\}\n).*?(?=\n\\section\{Routes)',t);n=x+'\n'
    else:
        a,h=k.split(':',1);nth=1
        if '#' in h: h,nth=h.split('#');nth=int(nth)
        if a in('p','after','del'): m=nthm(r'(?s)\\paragraph\{'+re.escape(h)+r'\}.*?(?=\n\s*\n|\n\\(?:begin|section|input|paragraph)|\Z)',t,nth)
        elif a=='sec': m=re.search(r'(?s)(?<=\\section\{'+re.escape(h)+r'\}\n).*?(?=\n\s*\n)',t)
        elif a in('li','dli'): m=nthm(r'(?s)\\item \\textbf\{'+re.escape(h)+r'\}.*?(?=\n\\item|\n\\end\{itemize\})',t,nth)
        if m: n={'p':x,'after':m[0]+'\n\n'+x,'del':'','li':x,'sec':x,'dli':''}[a]
    if not m: print('!!',s,k);bad+=1;continue
    if '% ledger: KEEP' in n: n=n.replace('% ledger: KEEP','% ledger: '+', '.join(dict.fromkeys(re.findall(r'[a-z0-9]+:[A-Za-z0-9-]+',' '.join(re.findall(r'% ledger:(.*)',m[0]))))))
    t=t[:m.start()]+n+t[m.end():];t=re.sub(r'\n{3,}','\n\n',t);open(p,'w',encoding='utf8').write(t)
print(len(E)-bad,'of',len(E))
