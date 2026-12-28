"""Route tables of half A: same head and same form of the length as half B, empty words out, lengths filled and resting on rows. Done once."""
import re,glob,os
DEG={'France':{'5':['dev:fr-master'],'3':['scideg:fr-lic'],'2':['dev:fr-bts-years']},'Netherlands':{'*':['scideg:nl-ba']},'Spain':{'4':['scideg:es-ba']},'Portugal':{'*':['dev:pt-lic']},'Brazil':{'4':['scideg:br-bio']},
'India':{'*':['dev:in-ug']},'Indonesia':{'4':['dev:id-s1'],'3':['scideg:id-d3']},'Saudi Arabia':{'*':['dev:sa-bach']},'United States':{'4':['scideg:us-wisc']},'United Kingdom':{'3':['scideg:uk-york']}}
FILL={'India':('3 to 4 years',['dev:in-ug']),'Indonesia':('4 years',['dev:id-s1']),'United States':('4 years',['scideg:us-wisc']),'Brazil':('at least 4 years',['scideg:br-bio'])}
CNMV=('80 hours of training to inform clients, 150 to advise','stockb:es-cnmv');EU=('regular training for those who grant credit','finacre:eu-train')
R={('institutional-salesperson','Spain'):CNMV,('private-banker','Spain'):CNMV,('financial-planner','Spain'):CNMV,('credit-analyst','Spain'):('50 hours of training for those who decide on mortgage loans','finalic:es-lci'),
('credit-analyst','Netherlands'):EU,('credit-analyst','Portugal'):EU,('relationship-manager','Spain'):EU,('relationship-manager','Portugal'):EU,('investment-banker','India'):('an exam in merchant banking exists','finalic:in-list')}
EMPTY=r'none( named| found)?( in the agreement| by the guide| by the bank agreement| in the scale| by the survey| for the post| for company staff| for traders of a bank| for a single analyst| for control staff| for advice on deals| for the central bank| for business loans| by the public bank| for advice to firms)?$'
for p in sorted(glob.glob('parts/book9/careers/*.tex')):
    s=os.path.basename(p)[:-4];L=open(p,encoding='utf8').read().split('\n')
    k=next((i for i,l in enumerate(L) if 'Country & Usual qualification' in l),None)
    if k is None: continue
    L[k]='Country & Usual route (local name) & Length & Rule or requirement \\\\'
    for i in range(k+2,k+14):
        if 'bottomrule' in L[i]: break
        m=re.match(r'(.*?)\s*\\\\\s*% ledger: (.*)$',L[i]);assert m,(p,L[i])
        c=[x.strip() for x in re.split(r'(?<!\\)&',m[1])];ids=[x.strip() for x in m[2].split(',')]
        assert len(c)==4,(p,L[i])
        cc=c[0]
        if re.match(EMPTY,c[1]): c[1]='none named'
        if re.match(EMPTY,c[3]):
            f=R.get((s,cc))
            if f: c[3]=f[0];ids.append(f[1])
            else: c[3]='--'
        y=c[2]
        if y=='--' and cc in FILL and re.search(r"^(any )?(bachelor's )?degree|bachelor's degree|graduação|nível superior",c[1]) and 'high school' not in c[1]:
            c[2]=FILL[cc][0];ids+=FILL[cc][1]
        elif re.search(r'^\d[\d;, -]*$|^\d or \d$|^about 1$',y):
            v=y.replace('; ',' or ').replace('--',' to ')
            if v=='4 or 4': v='4'
            c[2]=v+(' year' if v=='about 1' else ' years')
            if not any(re.match(r'(scideg|dev):[a-z]{2}-(ba|lic|master|s1|bach|ug|12|wisc|york|bio|bts-years|d3)',x) for x in ids):
                for n in dict.fromkeys(re.findall(r'\d',y)):
                    for x in DEG.get(cc,{}).get(n,[])+DEG.get(cc,{}).get('*',[]):
                        if x not in ids: ids.append(x)
        L[i]=' & '.join(c)+' \\\\% ledger: '+', '.join(ids)
    open(p,'w',encoding='utf8').write('\n'.join(L))
# BTS rows of half B
for p in glob.glob('parts/book9/careers/*.tex'):
    t=open(p,encoding='utf8').read()
    t2=re.sub(r'(?m)^(France & .*BTS.*& [^&\n]*2 (?:to 3 )?years[^&\n]*&.*% ledger: (?!.*fr-bts-years).*)$',r'\1, dev:fr-bts-years',t)
    if t2!=t: open(p,'w',encoding='utf8').write(t2)
