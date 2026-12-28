import re,sys
# sec.py <slug> <regex of section title>...  : prints the sections with ledger comments shortened
s=sys.argv[1]; T=open('parts/book10/careers/%s.tex'%s).read()
for q in sys.argv[2:]:
    for m in re.finditer(r'\\section\{('+q+r')[^\n]*\n.*?(?=\\section|\Z)',T,re.S):
        print('## %s L%d'%(s,T[:m.start()].count('\n')+1)); print(re.sub(r'\n\n+','\n',re.sub(r' ?% ledger:[^\n]*','',m[0])))
