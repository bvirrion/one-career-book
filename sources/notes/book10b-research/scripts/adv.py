import sys,re
for n in sys.argv[2:]:
    t=re.sub(r'\s+',' ',open(f'/tmp/claude-1000/s/970553487341/scratchpad/book10b/txt/{n}.txt',encoding='utf8',errors='replace').read())
    t=re.sub(r'^.*?improve this service\.','',t)
    # drop repeated second half
    i=t.find('Job responsibilities'); j=t.find('Job responsibilities',i+30)
    k=t.find('Person Specification',j if j>0 else 0)
    if j>0: t=t[:j]+' ##PS '+(t[k:k+1700] if k>0 else '')
    print('=====',n,len(t)); print(t[:int(sys.argv[1])])
