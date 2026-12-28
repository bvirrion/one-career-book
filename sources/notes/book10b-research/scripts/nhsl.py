import re,sys,html
t=open(sys.argv[1],encoding='utf8',errors='replace').read()
for m in re.finditer(r'href="(/candidate/jobadvert/([^"?]+))[^"]*"[^>]*>\s*(.*?)\s*</a>(.*?)(?=href="/candidate/jobadvert/|$)',t,re.S):
    tx=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',m[4])))
    s=re.search(r'Salary: ?(.{0,45})',tx)
    print(m[2],'|',re.sub('<[^>]+>','',m[3]).strip(),'|',tx[14:75],'|',s and s[1])
