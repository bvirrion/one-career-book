import re,sys
s=open(sys.argv[1]).read(); s=re.sub(r'<script.*?</script>','',s,flags=re.S)
for r in re.findall(r'<tr.*?</tr>',s,flags=re.S):
    c=[re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x)).strip() for x in re.findall(r'<t[dh].*?</t[dh]>',r,flags=re.S)]
    if c: print(' | '.join(c)[:230])
