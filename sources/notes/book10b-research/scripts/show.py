import re,sys
for s in sys.argv[1:]:
    T=open('parts/book10/careers/%s.tex'%s).read()
    m=re.search(r'\\section\{Pay.*?(?=\\section)',T,re.S); t=m[0]
    t=re.sub(r' ?% ledger:[^\n]*','',t); t=re.sub(r'\\begin\{figure\}.*?\\end\{figure\}','[TABLE]',t,flags=re.S)
    print('#####',s,'line',T[:m.start()].count('\n')+1); print(t.strip())
