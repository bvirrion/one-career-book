import re,glob
R='/home/bvirrion/repositories/one-course/one-career-book/'; T='/tmp/claude-1000/s/970553487341/scratchpad/book10b/txt/'; P=R+'sources/ledger/study-10b-pay.md'
D='2026-12-23'; s=open(P,encoding='utf8').read().rstrip('\n').split('\n')
EN={'gerente-de-operacoes':('ops','operations manager'),'coordenador-de-operacoes':('cop','coordinator of operations'),'gerente-de-frota':('fro','fleet manager'),'supervisor-de-frota':('sfr','fleet supervisor'),'coordenador-de-frota':('cfr','fleet coordinator'),'analista-de-planejamento-de-demanda':('dem','demand planning analyst'),'planejador-de-demanda':('pld','demand planner'),'controlador-de-estoque':('est','stock controller'),'analista-de-estoque':('aes','stock analyst'),'gerente-de-compras':('com','purchasing manager'),'gerente-de-suprimentos':('sup','supply manager'),'analista-de-negocios':('an','business analyst'),'gerente-de-projetos':('prj','project manager'),'analista-de-projetos':('apr','project analyst'),'coordenador-de-projetos':('cpr','project coordinator'),'gerente-de-produto':('prd','product manager'),'product-owner':('po','product owner'),'consultor-de-gestao':('cge','management consultant'),'consultor-empresarial':('cem','business consultant'),'consultor-de-negocios':('cne','business consultant in sales and services'),'economista':('eco','economist'),'gerente-geral':('gge','general manager'),'diretor-geral':('dge','general director'),'diretor-de-operacoes':('dop','director of operations'),'analista-de-planejamento-estrategico':('ape','strategic planning analyst'),'gerente-administrativo':('gad','administrative manager')}
rows=[];have='\n'.join(s)
def num(x): return re.sub(r',\d\d$','',x).replace('.','')
for t,(k,e) in EN.items():
    try: x=open(T+'em-'+t+'.txt',encoding='utf8').read()
    except OSError: x=''
    m=[re.search(l+r' \| [^|]*\| R\$ ([\d.]+) – R\$ ([\d.]+)',x) for l in ('Júnior','Pleno','Sênior')]
    if all(m) and f'bizbpay:br-em-{k} ' not in have: 
        med=re.search(r'R\$ ([\d.]+)\npor mês',x)
        rows.append(f"| bizbpay:br-em-{k} | Brazil, August 2026, job board's pay guide (own data with the national register), {e} ({t}), pay a month: junior, 0--2 years; pleno, 2--5; senior, 5 years or more; median of all | {'; '.join(num(a.group(1))+'-'+num(a.group(2)) for a in m)}; {num(med.group(1)) if med else '--'} | BRL a month | BR-EMPREGOS | {D} |")
    try: x=open(T+'vg-'+t+'.txt',encoding='utf8').read()
    except OSError: x=''
    v=[re.search(p+r'\s*\n\s*\$ ([\d.,]+)',x) for p in ('Começando, abaixo de','Valor médio','Experiente, acima de')]
    if all(v) and f'bizbpay:br-vg-{k} ' not in have: rows.append(f"| bizbpay:br-vg-{k} | Brazil, pay reported in the CVs of a job board, {e} ({t}), a month: people starting, below; median; experienced people, above | {'; '.join(num(a.group(1)) for a in v)} | BRL a month | BR-VAGAS | {D} |")
rows+= [f"| bizbpay:{a} | {b} | {c} | {d} | {f} | {D} |" for a,b,c,d,f in [
 ('place-em','Method for the Brazilian guide with levels: junior (0--2 years) = entry; pleno (2--5) = 2--3 and 5 years; senior (5 or more) = 10 years. Five years stand on the border of two levels; the lower one is taken, because the upper one begins at the highest quarter of the wages','rule','text','BR-EMPREGOS'),
 ('place-vagas','Method for the pay in CVs, which has levels but no years: entry = people starting; 2--3 years = halfway to the median; 5 years = median; 10 years = experienced people','rule','text','BR-VAGAS'),
 ('es-dir-age','Spain 2022, directors and managers of all kinds (CNO-11 major group 1), mean gross pay a year: ages 25 to 34; 35 to 44; 45 to 54; 55 and over; all ages','41646.94; 57607.02; 63225.79; 61583.54; 59478.63','EUR a year','INE-EES-AGE'),
 ('es-dir-place','Method for the Spanish pay by age: first post as a manager at about 28 to 30, so entry and 2--3 years = ages 25 to 34; 5 and 10 years = ages 35 to 44','rule','text','INE-EES-AGE'),
 ('es-cons4','Spain, consultancy firms, area 4 (consulting), least pay for a full year with supplement, 2026: group A; B1; B2; C1; C2; C3; D1; D2; D3; E1; E2','31021.24; 30853.02; 29949.83; 28970.97; 27076.93; 24409.33; 20686.62; 19479.45; 18930.26; 18407.38; 18210.40','EUR a year','ES-CONS25')]]
i=next(k for k,l in enumerate(s) if l.startswith('| PT-APAT26'))
src=["| BR-EMPREGOS | Empregos.com.br, Salários: pay by occupation and level with years of experience, August 2026 (page of each job: /salario/<job>) | https://www.empregos.com.br/salario/gerente-de-operacoes |","| BR-VAGAS | VAGAS.com.br, Mapa VAGAS de Carreiras: pay reported in CVs (page of each job: /cargos/<job>) | https://www.vagas.com.br/mapa-de-carreiras/cargos/gerente-de-operacoes |","| INE-EES-AGE | INE, Encuesta de Estructura Salarial 2022, by occupation group and age, via data/derived/es_ine_ees2022_age.csv | data/derived/PAY_DATA.md |","| ES-CONS25 | Spain, XIX state collective agreement for consultancy, information technology and market research firms, BOE 16 April 2025 | https://www.boe.es/boe/dias/2025/04/16/pdfs/BOE-A-2025-7766.pdf |"]
s[i:i]=src; open(P,'w',encoding='utf8').write('\n'.join(s+rows)+'\n'); print('\n'.join(r[:330] for r in rows))
