import sys,re,json,html
s=open(sys.argv[1],encoding='utf8',errors='replace').read()
m=re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',s,re.S)
d=json.loads(m[1]); out=[]
def w(o):
    if isinstance(o,dict): [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
    elif isinstance(o,str) and len(o)>400: out.append(re.sub(r'<[^>]+>',' ',html.unescape(o)))
w(d)
seen=set()
for o in out:
    if o[:200] not in seen: seen.add(o[:200]); print('@@',o)
