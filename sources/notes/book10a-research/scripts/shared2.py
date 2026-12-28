import subprocess
p='sources/ledger/study-10a-pay.md'; s=open(p).read()
assert 'bizapay:id-kk-adm' not in s
D='2026-12-23'; rows=[]
src=["| ID-KK | KantorKu HRIS, pay guides by job for Indonesia, 2026 (page of each job: /blog/gaji-<job>/) | https://kantorku.id/blog/ |",
"| BR-CAGED | Numerando, wages of new formal contracts by occupation, October 2026, from the register Novo CAGED of the Ministry of Labour (page of each occupation: /salarios/<occupation>) | https://numerando.com.br/salarios |",
"| IN-MP25 | Michael Page India, Salary Guide 2025 (base pay by function and years of experience), copy published by the careers service of IE University | https://static.ie.edu/CMC/Career%20Education/Career%20Website/MARKET%20OVERVIEW/India%20Salary%20guide%202025%20(Michael%20Page).pdf |"]
def R(i,c,v,u,k): rows.append(f"| bizapay:{i} | {c} | {v} | {u} | {k} | {D} |")
kk=[("adm","office administrator","0--1, 1--2, 3--5, over 5 years","3-5; 4-6; 5.5-8; 7-10","admin"),
("cs","customer service","fresh graduate, junior, middle, senior, lead (no years given)","3-4.5; 4-6; 5.5-8; 7-10; 10-15","customer-service"),
("sec","secretary; over 5 years: executive secretary","0--2, 2--5, over 5 years","3.5-5; 5-8; 8-12","sekretaris"),
("hrd","HR staff, specialist, assistant manager, head of HR","0--1, 2--4, 5--8, over 10 years","4.5-6; 7-10; 12-20; 30","hrd"),
("rec","recruiter: junior; recruitment officer; senior; head of recruitment","no years; senior over 5","5-6.5; 6.5-10; 10-15; 15","recruiter"),
("hra","HR assistant; recruitment staff","no years","3-7; 3-5","recruiter"),
("ta","talent acquisition","under 2, 3--5, over 5 years; managers","5-7.5; 8.5-13; 15; 18-30","talent-acquisition"),
("hrg","HR generalist: fresh graduate, junior, middle; HR manager","no years","4-6; 6-9; 9-14; 15-30","hr-generalist"),
("sm","social media specialist","0--2, 3--5, over 5 years","4.5-6; 7-11; 12-20","social-media-specialist"),
("dm","digital marketing","0--2, 3--5, over 5 years; managers","4.5-7.5; 8-14; 15-30; 18-35","digital-marketing"),
("cw","content writer","0--2, 3--5, over 5 years","4-5.5; 6.5-10; 11-18","content-writer"),
("pr","public relations; over 5 years: PR manager","0--1, 1--3, 3--5, over 5 years","3-7; 5-9; 8-15; 15-30","public-relations"),
("cop","copywriter","0--2, 3--5, over 5 years","4-5.5; 6.5-10; 11-18","copywriter")]
for a,n,y,v,g in kk: R("id-kk-"+a,f"Indonesia 2026, pay guide of an HR software firm, {n}: {y} (page gaji-{g})",v,"million IDR a month","ID-KK")
nm={"recepcionista-em-geral":("rec","receptionist"),"digitador":("dig","typist, data entry"),"recepcionista-de-consultorio-medico-ou-dentario":("recm","receptionist of a medical or dental practice"),"operador-de-telemarketing-receptivo":("tmr","telephone operator, incoming calls"),"operador-de-telemarketing-tecnico":("tmt","telephone operator, technical support"),"supervisor-de-telemarketing-e-atendimento":("tms","supervisor of telephone service"),"secretario-executivo":("sec","executive secretary"),"supervisor-administrativo":("sad","administrative supervisor"),"gerente-administrativo":("gad","administrative manager"),"arquivista":("arq","archivist"),"arquivista-de-documentos":("arqd","records clerk"),"auxiliar-de-pessoal":("aup","personnel assistant"),"gerente-de-recursos-humanos":("grh","HR manager"),"diretor-de-recursos-humanos":("drh","HR director"),"gerente-de-marketing":("gmk","marketing manager"),"diretor-de-marketing":("dmk","marketing director"),"analista-de-marketing":("amk","marketing analyst"),"analista-de-pesquisa-de-mercado":("apm","market research analyst"),"relacoes-publicas":("rp","public relations"),"assessor-de-imprensa":("imp","press officer"),"gerente-de-comunicacao":("gco","communications manager"),"publicitario":("pub","advertising professional"),"redator-de-publicidade":("red","advertising copywriter"),"corretor-de-imoveis":("cor","estate agent with a contract of employment"),"administrador-de-edificios":("aed","building manager"),"avaliador-de-imoveis":("ava","property valuer"),"designer-educacional":("ded","instructional designer")}
out=subprocess.run(['python3','-I','/tmp/claude-1000/s/970553487341/scratchpad/book10a/scripts/num.py'],capture_output=True,text=True).stdout
for l in out.splitlines():
    f=[x.strip() for x in l.split('|')]
    if f[0] in nm:
        k,e=nm[f[0]]; R("br-cg-"+k,f"Brazil, October 2026, monthly wage at hiring, formal contracts, {e} (page {f[0]}), {f[2]} contracts: lowest tenth; lowest quarter; median; highest quarter; highest tenth",f[4],"BRL a month","BR-CAGED")
L="large and middle firms; small firms"
hr=[("hrh","head of HR, small and middle-sized firms","-; 35-60; 65-95; 80-200","-; 25-45; 35-65; 50-100"),("hrhl","head of HR, large firms","-; -; 90-130; 120-300","-; -; 50-80; 60-150"),("hrbp","HR generalist and business partner","-; 25-55; 45-85; 60-120","-; 20-40; 30-55; 45-80"),("ld","learning and development","-; 20-40; 40-60; 60-120","-; 20-35; 30-45; 40-70"),("cb","compensation and benefits","-; 35-65; 55-90; 80-150","-; 25-45; 35-60; 55-90"),("ta","talent acquisition","-; 30-50; 50-75; 65-120","-; 20-40; 30-50; 40-70"),("ir","industrial relations","-; 25-45; 40-70; 60-120","-; 20-35; 30-45; 40-65"),("ops","HR operations and payroll","-; 20-40; 35-60; 50-90","-; 18-35; 30-50; 45-70")]
for k,e,a,b in hr: R("in-mp-"+k,f"India 2025, base pay, {e}, industry and commerce, {L}: 3--5, 5--10, 10--15, 15 years or more",f"{a} / {b}","lakh INR a year","IN-MP25")
pr=[("pmk","marketing, property and construction","15-25; 15-40; 45-75; 60-150; 100-250"),("lea","leasing, property","10-30; 20-45; 40-100; 60-120; 100-250"),("bd","business development and land acquisition, property","-; 15-40; 30-75; 60-140; 100-250"),("pam","property and asset management","10-30; 25-50; 45-100; 80-225; 100-300"),("ea","executive assistant, property firms","15-25; 25-40; 40-50; -; -"),("fm","facilities management","15-25; 20-30; 35-50; 40-150; 60-180"),("pcrm","customer relationship management, property","15-25; 15-25; 25-50; 35-80; 45-200"),("psal","sales, property","8-15; 15-32; 30-60; 50-80; 70-130"),("phm","marketing, medicines","10-28; 12-35; 20-50; 40-90; 60-100"),("phd","digital marketing, medicines","10-18; 15-30; 20-50; 40-70; 65-120"),("com","communications and social responsibility, medicines","15-25; 20-45; 30-60; 50-70; 60-150"),("comd","communications and social responsibility, medical devices","10-15; 10-25; 25-40; 40-65; 60-100")]
for k,e,a in pr: R("in-mp-"+k,f"India 2025, base pay, {e}: 3--5, 5--10, 10--15, 15--25, 25 years or more",a,"lakh INR a year","IN-MP25")
R("num-place","Method for the Brazilian register of new contracts, which gives shares and no years: entry = the lowest tenth or the legal minimum when higher; 2--3 years = the lowest quarter; 5 years = the median; 10 years = the highest quarter","rule","text","BR-CAGED")
i=s.index('\n## Rows'); s=s[:i].rstrip('\n')+'\n'+'\n'.join(src)+'\n'+s[i:]
s=s.rstrip('\n')+'\n'+'\n'.join(rows)+'\n'; open(p,'w').write(s); print(len(rows))
