# text blocks embedded as escaped JSON strings in the page itself (werkenbijdefensie.nl)
import re,sys,html
for d in sys.argv[1:]:
    s=open('/tmp/claude-1000/s/970553487341/scratchpad/book14a/dl/'+d+'/f',encoding='utf-8',errors='replace').read()
    s=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),s).replace('\\n',' ').replace('\\/','/').replace('\\"','"')
    s=html.unescape(s); print('=====',d); seen=set()
    for b in re.findall(r'<(?:p|li|h2|h3)[^>]*>(.*?)</(?:p|li|h2|h3)>',s,flags=re.S):
        t=re.sub(r'<[^>]+>','',b); t=re.sub(r'\s+',' ',t).strip()
        if len(t)>25 and t not in seen and len(t)<1500: seen.add(t); print('-',t)
