import sys,re,html
s=open(sys.argv[1],errors='ignore').read()
for m in re.finditer(r'<a[^>]+href="(/job/[A-Z0-9]+/[^"]*)"[^>]*>(.*?)</a>(.*?)(?=<a[^>]+href="/job/|$)',s,re.S):
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m[2]))).strip(); r=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m[3])))
    sal=re.search(r'Salary: *(.{0,90})',r); print(m[1],'|',t[:90],'|',sal and sal[1])
