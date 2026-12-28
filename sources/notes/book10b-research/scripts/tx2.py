import re,sys,subprocess
# chapter prose without day / pay / related, with table rows
for s in sys.argv[1:]:
    T=open('parts/book10/careers/%s.tex'%s).read()
    T=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','[TIKZ]',T,flags=re.S)
    T=re.sub(r'\\begin\{tabularx\}.*?\\midrule\n(.*?)\\bottomrule\n\\end\{tabularx\}\}?',r'\1',T,flags=re.S)
    T=re.sub(r'\\section\{(Pay|Related)[^\n]*\n.*?(?=\\section|\Z)','',T,flags=re.S)
    T=re.sub(r'(?m) ?(?<!\\)%.*$','',T); T=re.sub(r'(?m)^\\(input|Needspace|index|label|omphoto|begin|end|toprule|vspace|omai|includegraphics|chapter|glance\{Pay).*$','',T); T=re.sub(r'(?m)^\{\\footnotesize.*$','',T)
    print('######',s); print(re.sub(r'\n\s*\n+','\n',T))
