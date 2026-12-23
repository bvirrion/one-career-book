import re,sys
B='/home/bvirrion/repositories/one-course/one-career-book/'
order=re.findall(r'careers/([\w-]+)\}',open(B+'parts/book3/book.tex').read())
a,b=int(sys.argv[1]),int(sys.argv[2])
W=r"\b(often|usually|many|most|rarely|seldom|always|never|some|few|people like|proud|pride|regulars?|laugh|enjoy|love|satisf|hard|depends?|matters?|counts?|quick|quiet|friend|smile|experience[ds]?|the best|better|busiest|first years?|over time)\b"
for i in range(a,b+1):
    s=open(B+f'parts/book3/careers/{order[i-1]}.tex').read()
    s=re.sub(r'(?s)\\section\{A working day\}.*?(?=\\section)','',s)
    s=re.sub(r'(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',s)
    s=re.sub(r'(?s)\\begin\{tabular.*?\\end\{tabular\w*\}','',s)
    print(f'\n##### {i} {order[i-1]}')
    for p in re.split(r'\n\s*\n|(?=\\section)|(?=\\paragraph)|(?=\\item )',s):
        led=re.findall(r'% ledger: *(.*)',p); t=re.sub(r'%.*','',p); t=re.sub(r'\s+',' ',t).strip()
        if len(t)<40 or t.startswith('\\chapter') or 'omimg' in t: continue
        t=re.sub(r'\\(textbf|loc|textit|emph|textsf|paragraph|section)\{([^{}]*)\}',r'\2 ',t).replace('\\,\\%','%').replace('{,}',',')
        if not led: print('NOID:',t[:420])
        elif re.search(r'(what is hard|what people like|what experience changes|what the job asks|who does|people who)',t[:60],re.I): print('HEAD:',t[:600],led)
