import sys,re
for f in sys.argv[1:]:
    t=[l.strip() for l in open(f'pages/{f}.txt',encoding='utf8') if l.strip()]
    i=next(k for k,l in enumerate(t) if re.fullmatch(r'\d+%',l))
    out=[];cur=None;last=None
    k=i-3
    while k<len(t):
        l=t[k]
        if re.fullmatch(r'\d+%',l):
            if l!=last or True:
                nx=t[k+1] if k+1<len(t) else ''
                if nx==l: k+=1; nx=t[k+1] if k+1<len(t) else ''
                if nx.startswith('responded'): k+=1; nx=t[k+1] if k+1<len(t) else ''
                out.append(f'{l} {nx.strip('“”"')[:40]};'); k+=1
        elif '—' in l or ' - ' in l or l.endswith('?'): out.append('\n  '+l.split('—')[0][:40]+':')
        k+=1
        if len(out)>170: break
    print('===',f); 
    for x in ' '.join(out).split('\n')[1:]:
        if re.search(r'E-Mail|Telephone|Contact W|Work With|Sitting|Freedom|Letter|Time Pressure|Face|Determine|Consequence of|speaking|Frequency of Dec',x,re.I): print(x[:190])
