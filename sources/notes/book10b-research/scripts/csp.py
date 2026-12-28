import sys,re
for n in sys.argv[2:]:
    t=re.sub(r'\s+',' ',open(f'/tmp/claude-1000/s/970553487341/scratchpad/book10b/txt/{n}.txt',encoding='utf8',errors='replace').read())
    i=max(t.find('Nature de l’emploi'),0);
    print('=====',n,len(t),i); print(t[i:i+int(sys.argv[1])])
