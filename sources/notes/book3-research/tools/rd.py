import re,sys,glob
B='/home/bvirrion/repositories/one-course/one-career-book/'
sl=sys.argv[1]
s=open(B+f'parts/book3/careers/{sl}.tex').read()
s=re.sub(r'(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','[TIKZ]',s)
s=re.sub(r'(?s)\\section\{A working day\}.*?(?=\\section)','',s)
s=re.sub(r'(?s)\\begin\{tabular.*?\\end\{tabular\w*\}','[TAB]',s)
out=[]
for l in s.split('\n'):
    if l.startswith('%') or re.match(r'\\(input|label|vspace|centering|begin|end|toprule|clearpage|needspace)',l) and 'item' not in l and 'measure' not in l and '%' not in l: continue
    l=re.sub(r'\\(textbf|loc|textit|emph|textsf)\{([^{}]*)\}',r'\2',l); l=re.sub(r'\\(paragraph|section|caption)\{',r'#\1 ',l); l=re.sub(r'~?\(\\cref\{[^}]*\}\)','',l)
    l=l.replace('\\,\\%','%').replace('{,}',',').strip()
    if l: out.append(l)
print('\n'.join(out))
print('=== ROWS')
for l in open(B+f'sources/ledger/{sl}.md'):
    m=re.match(r'\| (\w+:[\w-]+) \| (.*?) \| (.*?) \|',l)
    if m: print(m.group(1).split(':')[1],'|',m.group(2)[:420])
