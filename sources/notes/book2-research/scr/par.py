import re,sys
R='/home/bvirrion/repositories/one-course/one-career-book/'
for s in sys.argv[1:]:
    led=open(R+f'sources/ledger/{s}.md').read()
    ids=[l.split('|')[1].strip() for l in led.split('\n') if 'FR-ONISEP' in l and re.match(r'\| [a-z]+:',l)]
    print('#####',s)
    for b in re.split(r'\n\n+',open(R+f'parts/book2/careers/{s}.tex').read()):
        if 'tikzpicture' in b or 'tabularx' in b or 'ataglance' in b: continue
        if any(re.search(re.escape(x)+r'(?![\w-])',b) for x in ids): print(b,'\n')
