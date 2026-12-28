"""dup.py [slug...]: paragraphs of one chapter that repeat each other (old and new text printed together), and headings used twice."""
import re,sys,glob,os
D='/home/bvirrion/repositories/one-course/one-career-book/parts/book9/careers/'
B=sys.argv[1:] or [re.search(r'careers/([\w-]+)',l)[1] for g in ['operations','accounting-and-audit','insurance-and-valuation'] for l in open(D+f'../groups/{g}.tex') if l.startswith('\\input')]
for s in B:
    t=open(D+s+'.tex').read(); P=[re.sub(r'%.*|\\\w+|[{}\\~]',' ',x,flags=0) for x in re.split(r'\n\s*\n|\\item',t)]
    P=[re.sub(r'\W+',' ',p.lower()).split() for p in P]
    h=re.findall(r'\\paragraph\{([^}]*)',t); d={x for x in h if h.count(x)>1}
    if d: print(s,'headings twice',d)
    for i in range(len(P)):
        a={tuple(P[i][k:k+5]) for k in range(len(P[i])-4)}
        for j in range(i+1,len(P)):
            b={tuple(P[j][k:k+5]) for k in range(len(P[j])-4)}; c=a&b
            if len(c)>=4: print(s,i,j,len(c),' '.join(sorted(c)[0]),'|',' '.join(P[i][:9]),'|',' '.join(P[j][:9]))
