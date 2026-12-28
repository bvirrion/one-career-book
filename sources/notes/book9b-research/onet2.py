"""onet2.py <folder of details pages>: writes sources/ledger/study-9b-onet2.md (prefix finons) from O*NET OnLine details pages read one by one."""
import sys,re,os,subprocess
R='/home/bvirrion/repositories/one-course/one-career-book/'; D=sys.argv[1]
O=[('13-2031.00','budg'),('13-1051.00','cost'),('41-3021.00','insa'),('13-2053.00','undw'),('13-1031.00','claa'),('43-9041.00','clac'),('13-2023.00','appr'),('13-1032.00','auto'),('13-2041.00','cred'),('43-4131.00','loan'),('13-2099.04','frau'),('13-2072.00','lnof')]
src=[];rows=[]
for c,k in O:
    t=subprocess.run(['python3','-I',R+'sources/notes/book9b-research/h2t.py',f'{D}/{c}.html'],capture_output=True,text=True).stdout.split('\n')
    i=[n for n,l in enumerate(t) if re.match(r'\d\d-\d{4}\.\d\d$',l.strip())][0]; name=t[i-1].strip(); key='OND-'+c.replace('.00','').replace('.','-')
    src.append(f'| {key} | O*NET OnLine, details report {c}, {name} | https://www.onetonline.org/link/details/{c} |')
    def sec(h):
        a=[n for n,l in enumerate(t) if l.strip().startswith(h+' Save Table')]
        if not a: return []
        a=a[0]; b=next((n for n in range(a+1,len(t)) if 'Save Table' in t[n]),len(t)); return [x.strip() for x in t[a+1:b]]
    T=[]
    s=sec('Tasks')
    for n,l in enumerate(s):
        if l in('| Core |','| Supplemental |'): T.append(s[n+1].rstrip('.'))
    if not T: print('no tasks',c); print(s[:12])
    nm='United States, '+name.lower()
    q=max(1,min(4,(len(T)+6)//7)); z=-(-len(T)//q)
    for j in range(q):
        p=T[j*z:(j+1)*z]
        if p: rows.append(f'| finons:{k}-t{j+1} | {nm}, tasks {j*z+1}--{j*z+len(p)} of {len(T)} in order of importance: '+'; '.join(x[0].lower()+x[1:] for x in p).replace('|','/')+f' | list | text | {key} | 2026-12-23 |')
    s=sec('Work Context'); C=[]
    n=0
    while n<len(s):
        m=re.match(r'(.+?) — (?:How|Does|In|To|If|Please)',s[n])
        if m:
            pc=next((x for x in s[n+1:n+4] if re.match(r'\d+%$',x)),None); ans=[]
            j=n+1
            while j<len(s) and s[j]!='Related occupations':
                if s[j]=='responded:': ans.append((s[j-1],s[j+1]))
                j+=1
            if ans: C.append(f'{m[1].lower()} '.replace('e-mail','e-mail')+', '.join(f'{a[0].replace("%"," %")} ({a[1][0].lower()+a[1][1:]})' for a in ans[:2])); n=j
        n+=1
    if C: rows.append(f'| finons:{k}-ctx | {nm}, conditions of work, share of answers: '+'; '.join(C[:24])+f' | see quantity | % of answers | {key} | 2026-12-23 |')
    a=[n for n,l in enumerate(t) if l.startswith('How much education does a new hire need')]
    if a:
        e=[(t[n-1].strip(),t[n+1].strip()) for n in range(a[0],a[0]+14) if t[n].strip()=='responded:']
        rows.append(f'| finons:{k}-edu | {nm}, education asked of a new hire, share of answers: '+'; '.join(f'{y[0].lower()+y[1:]} {x.replace("%"," %")}' for x,y in e)+f' | {"; ".join(x.rstrip("%") for x,y in e)} | % of answers | {key} | 2026-12-23 |')
    print(k,name,len(T),len(C),bool(a))
open(R+'sources/ledger/study-9b-onet2.md','w').write('''# Shared ledger --- tasks and conditions of twelve occupations of finance, insurance and valuation, O*NET (prefix `finons`), Book 9, half B, 2026-12-23

O*NET OnLine, U.S. Department of Labor, Employment and Training Administration, licence CC BY 4.0; pages read one by one, no database downloaded.

## Sources

| key | source | URL |
|---|---|---|
'''+'\n'.join(src)+'\n\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n'+'\n'.join(rows)+'\n')
