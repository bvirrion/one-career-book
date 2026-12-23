import re,sys
t=open(sys.argv[1]).read(); t=re.sub(r'\s*\n\s*',' ~ ',re.sub(r'[ \t]+',' ',t))
a=0
if len(sys.argv)>3 and sys.argv[3]: a=max(t.find(sys.argv[3]),0)
print(t[a:a+int(sys.argv[2])])
