import sys,re
sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book10a/scripts')
from t import txt
for c in sys.argv[1:]:
    x=txt('/tmp/claude-1000/s/970553487341/scratchpad/book10a/onet/%s.html'%c)
    x=re.sub(r'\n\s*(Related occupations|\||Core|Supplemental)\s*(?=\n)','',x); 
    def cut(a,b):
        m=re.search(a+r' Save Table.*?\n(.*?)(?=\n [^\n]* Save Table|\n'+b+')',x,re.S); return m[1] if m else ''
    print('#####',re.search(r'\d\d-\d{4}\.\d\d - [^\n]*',x)[0], '| updated', (re.search(r'Updated (\d{4})',x) or ['','?'])[1])
    m=re.search(r'Sample of reported job titles:\s*\n([^\n]*)',x); print('TITLES',m and m[1])
    t=cut('Tasks','ZZZ'); print('TASKS',' / '.join(l.strip() for l in t.split('\n') if len(l)>30 and 'displayed' not in l and 'Importance' not in l and 'multiple tasks' not in l))
    w=cut('Work Context','ZZZ'); out=[]
    cur=None
    L=[l.strip() for l in w.split('\n') if l.strip()]
    i=0
    while i<len(L):
        l=L[i]
        if ' — ' in l: cur=l.split(' — ')[0]; out.append([cur])
        elif re.match(r'^\d+%$',l) and i+1<len(L):
            j=i+1
            while j<len(L) and (re.match(r'^\d+%$',L[j]) or L[j].startswith('responded')): j+=1
            if out and j<len(L): out[-1].append(l+' '+L[j]); i=j
        i+=1
    K=['Telephone','E-Mail','Contact With','Face-to-Face','Unpleasant','Conflict','Sitting','Repetitive Motions','Repeating','Exact','Freedom','Determine Tasks','Work Week','Time Pressure','Automation','Infections','External Customers','Team','Decision Making','Impact','Consequence','Competition','Lead Others','Letters','Public Speaking','Indoors, Env','Vehicle','Outdoors, Exposed','Standing']
    print('CTX','; '.join(o[0][:38]+': '+', '.join(o[1:4]) for o in out if any(k in o[0] for k in K)))
    m=re.search(r'Job Zone \d[^\n]*',x); print('ZONE',m and m[0]); m=re.search(r'SVP[^\n]*',x)
    m=re.search(r'How much education does a new hire need.*?\n(.*?)back to top',x,re.S); print('EDU',re.sub(r'\s+',' ',m[1]) if m else None)
    m=re.search(r'Median wages.*?State wages',x,re.S); print('WAGE',re.sub(r'\s+',' ',m[0]) if m else None); m=re.search(r'Employment \(20.*?Projected growth[^\n]*',x,re.S); print('EMP',re.sub(r'\s+',' ',m[0]) if m else None)
