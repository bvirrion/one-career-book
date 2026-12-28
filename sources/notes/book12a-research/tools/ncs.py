import sys,re
t=open(sys.argv[1],encoding='utf8').read()
a=t.find('Average salary'); b=t.find('Current opportunities'); s=t[a-600:b if b>a else a+9000]
print(re.sub(r'\s*\n\s*',' / ',s)[:int(sys.argv[2]) if len(sys.argv)>2 else 6000])
