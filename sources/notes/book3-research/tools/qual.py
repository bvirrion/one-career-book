# sentences without digits outside "A working day", with the rows cited
import re,sys,glob
B='/home/bvirrion/repositories/one-course/one-career-book/'
R={}
for f in glob.glob(B+'sources/ledger/*.md'):
    for l in open(f):
        m=re.match(r'\| (\w+:[\w-]+) \| (.*?) \| (.*?) \|',l)
        if m: R[m.group(1)]=m.group(2)
order=re.findall(r'careers/([\w-]+)\}',open(B+'parts/book3/book.tex').read())
for i in map(int,sys.argv[1:]):
    s=open(B+f'parts/book3/careers/{order[i-1]}.tex').read()
    s=re.sub(r'(?s)\\section\{A working day\}.*?(?=\\section)','',s)
    s=re.sub(r'(?s)\\begin\{(tikzpicture|tabular\w*)\}.*?\\end\{\1\}','',s)
    print(f'\n##### {i} {order[i-1]}'); seen=set()
    for p in re.split(r'\n\s*\n|(?=\\section)|(?=\\paragraph)|(?=\\item )|(?=\\glance)|(?=\\omimg)|(?<=\n)(?=\\begin\{measure)',s):
        ids=[x.strip() for g in re.findall(r'% ledger: *(.*)',p) for x in g.split(',')]
        t=re.sub(r'(?<!\\)%.*','',p); t=re.sub(r'\\(begin|end|input|label|Needspace\*?|vspace|centering|par|smallskip|footnotesize|small)\b(\{[^}]*\})*(\[[^\]]*\])?','',t)
        t=re.sub(r'~?\(\\cref\{[^}]*\}\)','',t); t=re.sub(r'\\(textbf|loc|textit|emph|textsf|section|paragraph)\{([^{}]*)\}',r'\2',t)
        t=re.sub(r'\s+',' ',t.replace('\\,\\%','%').replace('{,}',',')).strip()
        ss=[x for x in re.split(r'(?<=[.!?:;]) ',t) if len(x)>25 and not re.search(r'\d',x)]
        if ss and not re.search('figures marked E|Figures marked E|marked E',t):
            print('-',' '.join(ss))
            new=[x for x in ids if x and x not in seen]
            for x in [y for y in new if not re.match('hosp|minw|occth|leis:in|trav|foods|bakp',y) and '-est' not in y]:
                seen.add(x); print('      ',x,'=',R.get(x,'??')[:170])
