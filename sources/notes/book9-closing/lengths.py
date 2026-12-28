"""Route tables: a length in years rests on a degree row. -w writes."""
import re,glob,os,sys
W='-w' in sys.argv
DEG={'France':[('5 years','dev:fr-master'),('3','scideg:fr-lic')],'Netherlands':[('','scideg:nl-ba')],'Spain':[('4 years','scideg:es-ba')],'Portugal':[('','dev:pt-lic')],'Brazil':[('4 years','scideg:br-bio')],
'India':[('','dev:in-ug')],'Indonesia':[('4 years','dev:id-s1'),('3 years','scideg:id-d3')],'Saudi Arabia':[('','dev:sa-bach')],'United States':[('4','scideg:us-wisc')],'United Kingdom':[('3 years','scideg:uk-york')]}
n=0
for p in sorted(glob.glob('parts/book9/careers/*.tex')):
    L=open(p,encoding='utf8').read().split('\n');ch=False
    k=next((i for i,l in enumerate(L) if '& Length &' in l),None)
    if k is None: print('NOLEN',os.path.basename(p),[l[:150] for l in L if 'Country &' in l]);continue
    for i in range(k+2,k+14):
        l=L[i]
        if 'bottomrule' in l: break
        m=re.match(r'\s*(.*?)\\\\\s*% ledger: (.*)',l)
        if not m: 
            if '&' in l: print('NOROW',os.path.basename(p),i+1,l[:120])
            continue
        c=[x.strip() for x in re.split(r'(?<!\\)&',m[1])];cc=re.sub(r'\\\w+|[{}*]','',c[0]).strip();ids=[x.strip() for x in m[2].split(',')]
        if not re.search(r'\d',c[2]): continue
        have=any(re.match(r'(scideg|dev):[a-z]{2}-(ba|lic|master|s1|bach|ug|12|wisc|york|bio|ctesp|d3|mbo|hbo)',x) for x in ids)
        if not have and re.search(r'(?i)bachelor|licen|grado|bacharel|sarjana|master|degree|diploma|graduad',c[1]) and re.search(r'\d',c[2]):
            row=next((r for t,r in DEG.get(cc,[]) if c[2].startswith(t)),None)
            if row and W: L[i]=l+', '+row;ch=True;continue
        print(os.path.basename(p)[:-4],i+1,cc,'|',c[1][:70],'|',c[2],'|',m[2] if not have else 'ok')
    if ch: open(p,'w',encoding='utf8').write('\n'.join(L))
