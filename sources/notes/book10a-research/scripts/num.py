import sys,re,glob,os,html
d='/tmp/claude-1000/s/970553487341/scratchpad/book10a/dl/num/'
for f in sorted(glob.glob(d+'*.html')):
    s=os.path.basename(f)[:-5]
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',open(f,errors='ignore').read(),flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    m=re.search(r'Quanto Ganha um (.*?) ?\?',t); n=re.search(r'·\s*([\d.]+) registros',t); ref=re.search(r'Referência: ([\d-]+)',t)
    v=[re.search(k+r'\W+R\$ ?([\d.]+)',t) for k in (r'Piso \(P10\)',r'1° Quartil \(P25\)',r'Mediana \(P50\)',r'3° Quartil \(P75\)',r'Teto \(P90\)')]
    if m and v[2]: print(s,'|',m[1],'|',n and n[1].replace('.',''),'|',ref and ref[1],'|','; '.join(x[1].replace('.','') if x else '?' for x in v))
