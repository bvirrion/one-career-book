import re,json,sys
t=open(sys.argv[1],encoding='utf8',errors='replace').read()
for m in re.finditer(r'"career":\s*"([^"]*)"(.*?)"positions":\s*\[(.*?)\]',t):
    if re.search(sys.argv[2],m.group(1),re.I):
        c=re.search(r'"cat":\s*"([^"]*)"',m.group(2)); sg=re.search(r'"subgroup":\s*"([^"]*)"',m.group(2))
        print(m.group(1),'|',sg and sg.group(1),'|',c and c.group(1),'|',' '.join(re.findall(r'"v":\s*"([\d\s.,\u202f\xa0]*)',m.group(3))))
