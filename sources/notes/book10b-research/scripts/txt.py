import re,sys
# txt.py slug [from-section-regex] : the whole prose of a chapter, no ledger comments, figures skipped
for s in sys.argv[1:]:
    T=open('parts/book10/careers/%s.tex'%s).read()
    T=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','[TIKZ]',T,flags=re.S)
    T=re.sub(r'\\begin\{tabularx\}.*?\\midrule\n(.*?)\\bottomrule\n\\end\{tabularx\}\}?',r'[TAB]\n\1',T,flags=re.S)
    T=re.sub(r'(?m)(?<!\\)%.*$','',T); T=re.sub(r'(?m)^\\(input|Needspace|index|label|omphoto|begin|end|toprule|vspace|omai|includegraphics).*$','',T)
    print('######',s); print(re.sub(r'\n\s*\n+','\n',T))
