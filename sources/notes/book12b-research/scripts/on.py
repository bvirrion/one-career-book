# on.py name... : tasks, top technology of work context, education, from an O*NET details page
import sys,re
for f in sys.argv[1:]:
    t=[l.strip() for l in open(f'/tmp/claude-1000/s/970553487341/scratchpad/book12b/pages/{f}.txt',encoding='utf8') if l.strip()]
    print('=====',f)
    i=next(k for k,l in enumerate(t) if l=='Tasks' or l.startswith('Tasks'))
    n=0
    for l in t[i:]:
        if len(l)>40 and re.match(r'[A-Z]',l) and not re.search(r'\d+ of|displayed|Related occup',l): print('-',l[:230]); n+=1
        if n>24 or l.startswith('Technology Skills'): break
    for k,l in enumerate(t):
        if re.fullmatch(r'\d+%',l) and k+1<len(t) and re.search(r'degree|diploma|certif|college',t[k+1],re.I): print('ed',l,t[k+1][:60])
    s=' '.join(t); m=re.search(r'Work Context(.*?)Job Zone',s,re.S)
