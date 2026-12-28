import re,sys
s=open(f'parts/book10/careers/{sys.argv[1]}.tex').read()
s=re.sub(r'\\begin\{(tikzpicture|tabularx|datedfloat)\}.*?\\end\{\1\}','[..]',s,flags=re.S)
s=re.sub(r'\\begin\{figure\}.*?\\end\{figure\}','[FIG]',s,flags=re.S)
s=re.sub(r'\n{2,}','\n',s)
print(s)
