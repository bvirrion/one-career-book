import glob,re,os
D='/tmp/claude-1000/s/970553487341/scratchpad/book10a/dl/x/'
def val(s): return re.sub(r'[^\d]','',s.split(',')[0])
for f in sorted(glob.glob(D+'e_*/f.txt')):
    t=open(f).read(); n=f.split('/')[-2][2:]
    if 'Pleno |' not in t: continue
    m=re.findall(r'(Júnior|Pleno|Sênior) \| ([^|]+?) \| ([^|]+?) \|',t); d=re.search(r'· (\d+ de \w+ de \d{4})',t); b=re.search(r'Os valores têm base[^\n]*',t)
    ev=re.search(r'pode evoluir são:\n([^\n]*)',t)
    print('E',n,'|',d and d[1],'|',' ; '.join(f'{a} {y}: {v}' for a,y,v in m),'| next:',ev and ev[1][:160])
for f in sorted(glob.glob(D+'v_*/f.txt')):
    t=open(f).read(); n=f.split('/')[-2][2:]
    if 'Mediana nacional' not in t: continue
    v=re.findall(r'\$ ([\d.]+),00 \n (Grande|Mediana|Cidade)',t)
    def occ(h):
        i=t.rfind(h); return re.findall(r'(\d+%)\n ([^\n]+?) ?\n',t[i:i+1400])[:4]
    g=re.search(r'(\d+%)\n Mulheres',t); fo=re.findall(r'\n (\d) ((?:Gradua|Técnic|Ensino|Pós|Tecn)[^\n]*)',t)
    print('V',n,'|',[(x[0].replace('.','')) for x in v],'| women',g and g[1],'| form',[x[1] for x in fo][:2],'| before',occ('Ocupações Anteriores\n'),'| next',occ('Próxima Ocupação\n'))
