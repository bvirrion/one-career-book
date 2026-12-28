"""Stint 4: replace estimated pay cells of careers 1-23 by published guides and scales. Run once from the repository root."""
import re,os,subprocess,csv
D='2026-12-23'; SH='sources/ledger/study-10b-pay.md'
EM={ # code: (slug of page, English, month, low..high)
'rco':('representante-comercial','commercial representative','July','1582-1975; 1975-4366; 4366-7931; 2643'),
'exc':('executivo-de-contas','account executive','July','1655-2099; 2099-6391; 6391-10587; 3566'),
'gnn':('gerente-de-novos-negocios','new business manager','August','7000-10250; 10250-15750; 15750-18000; 13500'),
'gco':('gerente-comercial','commercial manager','July','2104-2750; 2750-10058; 10058-22000; 4281'),
'gec':('gerente-de-e-commerce','e-commerce manager','August','3200-3790; 3790-5240; 5240-6100; 4380'),
'cpr2':('comprador','buyer','July','2426-3227; 3227-6686; 6686-9883; 4530'),
'ins':('inside-sales','inside sales','August','1621-2102; 2102-3984; 3984-5385; 2582'),
'env':('engenheiro-de-vendas','sales engineer','August','6444-8222; 8222-13000; 13000-16000; 10000'),
'prg':('propagandista','medical representative','August','5832-8803; 8803-15847; 15847-19046; 11907'),
'gex':('gerente-de-exportacao','export manager','August','2257-3146; 3146-16908; 16908-28852; 6609'),
'ace':('assistente-de-comercio-exterior','foreign trade assistant','July','1689-2059; 2059-3601; 3601-6691; 2581'),
'dea':('despachante-aduaneiro','customs broker','August','1950-3083; 3083-6543; 6543-9459; 4444'),
'clo':('coordenador-de-logistica','logistics coordinator','July','2554-3445; 3445-7725; 7725-11502; 5025'),
'gar':('gerente-de-armazem','warehouse manager','August','2493-3401; 3401-11246; 11246-21405; 5513'),
'ppr':('planejador-de-producao','production planner','August','2467-3354; 3354-7176; 7176-10191; 4865'),
'gsp':('gerente-de-suprimentos','supply manager','August','3151-5303; 5303-20552; 20552-29874; 11303')}
WR={'am':('accountmanager','account manager',78,'3400-4500; 3650-4800; 4100-5400; 4650-6150; 5400-6850'),
'se':('sales-engineer','sales engineer',88,'3400-4300; 3650-4650; 4150-5350; 4500-5800; 5450-6200'),
'ti':('technisch-inkoper','technical, project and operational buyers',16,'3000-3800; 3200-4100; 3700-4650; 4100-5200; 4850-5350')}
def shared():
    t=open(SH,encoding='utf8').read()
    if 'nl-wr-am' in t: return
    src=['| NL-WR | WR (recruiter), Salarisgids per functie, updated 23 December 2026: gross pay a month by years of experience, from its own vacancies of three years; free to use with the source named (CC BY 4.0) | https://www.wr.nl/salarisgids-per-functie/ |',
     '| US-OPM-1152 | OPM, position classification standard, Production Control Series, GS-1152 (May 1992) | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/standards/1100/gs1152.pdf |',
     '| US-OPM-2030 | OPM, position classification flysheet, Distribution Facilities and Storage Management Series, GS-2030 | https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/standards/2000/gs2030.pdf |']
    rows=[f"| bizbpay:br-em-{k} | Brazil, {m} 2026, job board's pay guide (own data with the national register), {e} ({p}), pay a month: junior, 0--2 years; pleno, 2--5; senior, 5 years or more; median of all | {v} | BRL a month | BR-EMPREGOS | {D} |" for k,(p,e,m,v) in EM.items()]
    rows+=[f"| bizbpay:nl-wr-{k} | Netherlands, December 2026, recruiter's guide from {n} vacancies of its own, {e} ({p}), gross pay a month for 40 hours, without holiday allowance: 0--1 year; 2; 3--4; 5--7; 8 years or more | {v} | EUR a month | NL-WR | {D} |" for k,(p,e,n,v) in WR.items()]
    rows+=[f"| bizbpay:place-wr | Method for the Dutch guide by years: 0--1 year = entry; 2 years = 2--3; 5--7 = 5; 8 years or more = 10 | rule | text | NL-WR | {D} |",
     f"| bizbpay:us-gs1152 | United States, federal production controllers plan, schedule and expedite the use of labour, machines and materials in making or repairing goods; aides in grade 4, production controllers in grades 5 and 6, specialised production controllers from grade 7 | 4; 5--6; 7 | grade | US-OPM-1152 | {D} |",
     f"| bizbpay:us-gs2030 | United States, federal managers and analysts of storage and distribution of goods: receiving, handling, storing, issuing; support posts below grade 9 belong to another group | 9 | grade | US-OPM-2030 | {D} |",
     f"| bizbpay:us-gs-step | Method, federal scale of 2026, general area: first step at entry, third after 2 years, fifth after 5, seventh after 10 (steps 2 to 4 after a year each, then two years each). Grade 7: 50,460; 53,824; 57,188; 60,553. Grade 9: 61,722; 65,838; 69,954; 74,070 | 50460-74070 | USD a year | US-OPM-RUS26 | {D} |"]
    L=t.rstrip('\n').split('\n'); i=max(n for n,l in enumerate(L) if re.match(r'\| [A-Z0-9][A-Za-z0-9-]+ \| .* \| http',l))
    if 'US-OPM-RUS26' not in t: src.append("| US-OPM-RUS26 | OPM, Salary Table 2026-RUS (General Schedule, Rest of U.S.) | "+re.search(r'\| US-OPM-RUS26 \|.*\| (http\S+) \|',subprocess.run('grep -rh "^| US-OPM-RUS26 " sources/ledger',shell=True,capture_output=True,text=True).stdout).group(1)+' |')
    L[i+1:i+1]=src; open(SH,'w',encoding='utf8').write('\n'.join(L+rows)+'\n')
def cells(kind,k):
    if kind=='br':
        v=[tuple(map(int,x.split('-'))) for x in EM[k][3].split('; ')[:3]]; return ('month',13,2026,f'bizbpay:br-em-{k} bizbpay:place-em','BR-EMPREGOS'),[v[0],v[1],v[1],v[2]],'G'
    if kind=='nl':
        v=[tuple(map(int,x.split('-'))) for x in WR[k][3].split('; ')]; return ('month',12,2026,f'bizbpay:nl-wr-{k} bizbpay:place-wr','NL-WR'),[v[0],v[1],v[3],v[4]],'G'
    a={'7':[50460,53824,57188,60553],'9':[61722,65838,69954,74070]}[k]; return ('year','',2026,f"bizbpay:us-gs{'1152' if k=='7' else '2030'} bizbpay:us-gs-step scipay:us-gs",'US-OPM-RUS26'),[(x,x) for x in a],'S'
def direct(slug,cc,kind,k,note):
    (per,py,yr,led,_),v,g=cells(kind,k); f=f'data/pay/{slug}.csv'; L=open(f,encoding='utf8').read().rstrip('\n').split('\n'); q='"'+note+'"' if ',' in note else note
    i=[n for n,l in enumerate(L) if l.startswith(cc+',')]; assert len(i)==4,(slug,cc)
    L[i[0]:i[-1]+1]=[f"{cc},{p},{a},{b},{per},{py},{yr},{g},base,{led},{q if p=='0' else ''}," for p,(a,b) in zip(['0','2-3','5','10'],v)]
    open(f,'w',encoding='utf8').write('\n'.join(L)+'\n')
    f=f'sources/ledger/{slug}.md'; t=open(f,encoding='utf8').read(); n=len(re.findall(rf'^\| \w+:{cc}-est-.*\n',t,re.M)); t=re.sub(rf'^\| \w+:{cc}-est-.*\n','',t,flags=re.M); open(f,'w',encoding='utf8').write(t); print(slug,cc,'est rows removed',n)
def spec(slug,cc,kind,k,note):
    (per,py,yr,led,src),v,g=cells(kind,k); f=f'sources/notes/book10b-research/specs/{slug}.py'; t=open(f,encoding='utf8').read()
    m=re.search(rf"^{cc}=.*\n",t,re.M); n="'"+note.replace("'","\\'")+"'"; led=led.replace('bizbpay:','b:'); py=repr(py)
    new=f"{cc}=dict(h=('{per}',{py},{yr},'base','{led}',{n},'{src}'),c=[{','.join(f'({a},{b},{g!r})' for a,b in v)}]),\n"; t=t[:m.start()]+new+t[m.end():]; open(f,'w',encoding='utf8').write(t); print(slug,cc,'spec')
def glance(slug):
    CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='US',uk='UK'); CN['in']='India'
    print(subprocess.run(['python3','tools/pay_table.py',slug],capture_output=True,text=True).stderr[-300:])
    U={(r['cc'],r['point']):(float(r['usd_low'])+float(r['usd_high']))/2 for r in csv.DictReader(open(f'figdata/out/{slug}_usd.csv'))}
    LED={(r['cc'],r['point']):r['ledger'] for r in csv.DictReader(open(f'data/pay/{slug}.csv'))}; o=[]; li=[]
    for p in ('0','10'):
        m={c:x for (c,q),x in U.items() if q==p}; a=min(m,key=m.get); b=max(m,key=m.get); o+=[int(round(m[a]/10)*10),CN[a],int(round(m[b]/10)*10),CN[b]]; li+=LED[a,p].split()+LED[b,p].split()
    li=[x for x in dict.fromkeys(li)]
    s='\\glance{Pay}{At entry about \\usd{%d} a year (%s) to \\usd{%d} (%s); at 10 years \\usd{%d} (%s) to \\usd{%d} (%s).}%% ledger: %s'%(*o,', '.join(li))
    f=f'parts/book10/careers/{slug}.tex'; t=open(f,encoding='utf8').read(); t=re.sub(r'^\\glance\{Pay\}.*$',lambda m:s,t,flags=re.M); open(f,'w',encoding='utf8').write(t); print(s[:200])
N=lambda what:f"Job board's guide by level, {what}."
if __name__=='__main__':
    shared()
    for s,k,w in [('sales-representative','rco','commercial representatives'),('account-manager','exc','account executives'),('business-development-manager','gnn','managers of new business'),('sales-manager','gco','commercial managers'),('e-commerce-manager','gec','e-commerce managers'),('inside-sales-representative','ins','inside sales'),('pre-sales-consultant','env','sales engineers'),('medical-sales-representative','prg','medical representatives')]: direct(s,'br','br',k,N(w))
    W='Recruiter\'s guide by years from its own vacancies, %s; no holiday allowance added.'
    direct('account-manager','nl','nl','am',W%'account managers'); direct('pre-sales-consultant','nl','nl','se',W%'sales engineers')
    for s,k,w in [('export-manager','gex','export managers'),('import-export-clerk','ace','assistants in foreign trade'),('customs-broker','dea','customs brokers'),('logistics-coordinator','clo','logistics coordinators'),('purchasing-officer','cpr2','buyers'),('warehouse-manager','gar','warehouse managers'),('production-planner','ppr','production planners'),('supply-chain-manager','gsp','supply managers')]: spec(s,'br','br',k,N(w))
    spec('purchasing-officer','nl','nl','ti',W%'technical and operational buyers')
    spec('production-planner','us','us','7','Federal scale, grade 7, the lowest of specialised production controllers, general area.')
    spec('warehouse-manager','us','us','9','Federal scale, grade 9, the lowest of managers of storage and distribution, general area.')
