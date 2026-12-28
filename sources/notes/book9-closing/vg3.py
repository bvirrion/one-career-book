import re,html,sys,glob
for f in sorted(glob.glob('m-*.html')):
    t=open(f,encoding='utf8',errors='replace').read()
    i=t.rfind('Salários de ')
    if i<0: continue
    s=t[i:i+9000]; s=re.sub(r'(?is)<(script|style).*?</\1>',' ',s)
    s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
    if len(sys.argv)>1: print(f, s[:500]);
    else:
        n=re.findall(r'\d{1,2}\.\d{3}|\d{4,5}',s[:700]); print(f[2:-5],n[:6])
