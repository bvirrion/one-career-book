import re,glob,os,sys
R='/home/bvirrion/repositories/one-course/one-career-book/'; D='2026-12-23'
import html
def tx(f):
    t=open(f,errors='replace').read(); t=re.sub(r'(?s)<(script|style)\b.*?</\1>',' ',t); return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
rows=[]
def short(k):
    return re.sub(r'^(accounting|financial-leadership|audit|tax|treasury|financial-planning-and-analysis|finance-accounting-investments-funds)-','',k).replace('operations-investments-funds-','').replace('-private-equity-listed-equities-hedge-funds','').replace('finance-manager','finance-manager'+('-fund' if 'investments' in k else '')).replace('financial-controller','financial-controller-fund').replace('cfo','cfo-fund' if 'investments' in k else 'cfo').replace('finance-director','finance-director'+('-fund' if 'investments' in k else ''))
for f in sorted(glob.glob('num/*.html')):
    s=os.path.basename(f)[:-5]
    if s in('idx','auditor','analista-financeiro'): continue
    t=tx(f); 
    if 'Percentil 10' not in t: continue
    g=lambda p: re.search(p+r' R\$ ([\d.]+)',t)
    v=[g(r'Piso \(P10\)'),g(r'1° Quartil \(P25\)'),g(r'Mediana \(P50\)'),g(r'3° Quartil \(P75\)'),g(r'Teto \(P90\)')]
    if not all(v): print('?',s); continue
    v=[x[1].replace('.','') for x in v]; n=re.search(r'([\d.]+) registros',t); cbo=re.search(r'CBO: (\d+)',t)
    rows.append((s,v,n[1].replace('.','') if n else '?',cbo[1] if cbo else '?')); print(s,v,rows[-1][2],rows[-1][3])
sa={}
for f in sorted(glob.glob('mpsa/j_*.txt')):
    m=re.findall(r'SAR ([\d.]+)',open(f).read())[:3]; sa[os.path.basename(f)[2:-4]]=[x.replace('.','') for x in m]
KK=[('acc','accounting staff','gaji-accounting-staff','0--2, 3--5, over 5 years; whole range in banking and finance','4.5-6.5; 7-12; 13-22; 7-14'),
('akt','accountant (akuntan)','gaji-akuntan','0--2, 3--5, over 5 years; whole range in banking and finance','4-6.5; 7-12; 13-25; 8-18'),
('aud','auditor','gaji-auditor','0--2, 3--5, over 5 years; whole range in banking and finance','5-7.5; 9-16; 17-30; 9-23'),
('fin','finance staff','gaji-finance-staff','0--2, 2--5, 3--5 and more years; whole range in banking and finance','4-6; 6-9; 9-15; 6.5-12'),
('fm','finance manager','gaji-finance-manager','3--5, 5--10, over 10 years','15-22; 23-35; 36-60'),
('tax','tax consultant','gaji-tax-consultant','0--2, 2--5, over 5 years','4-8; 8-15; 15-30'),
('com','compliance officer','gaji-compliance-officer','0--2, 3--5, over 5 years; whole range in banking and finance','6-8.5; 11-18; 20-35; 11-26'),
('bank','bank staff, general figures: staff or officer in credit, operations and analysis; assistant manager; manager','gaji-banker','by level, no years','6-12; 11-15; 15-30')]
if len(sys.argv)>1:
    o=['# Ledger --- pay by job title in finance (prefix `finbpay`), Book 9, half B, written 2026-12-23','',
    'Indonesia: pay guides of a software firm by job and years of experience. Saudi Arabia: a recruiter\'s guide without years; its pages say yearly, the amounts can only be monthly (rule bizbpay:place-samp). Brazil: register of new formal contracts, shares and no years (rule bizapay:num-place). Terms of the three hosts read by the writers of half 10A and 10B: no ban on automated reading or AI.','','## Sources','','| key | source | URL |','|---|---|---|',
    '| ID-KK | KantorKu HRIS, pay guides by job for Indonesia, 2026 (page of each job: /blog/gaji-<job>/) | https://kantorku.id/blog/ |',
    '| SA-MP27 | Michael Page (recruiter), Saudi Arabia Salary Guide 2027, page of each job (low, medium, high) | https://www.michaelpage.ae/salary-guide-sa/sa |',
    '| BR-CAGED | Numerando, wages of new formal contracts by occupation, October 2026, from the register Novo CAGED of the Ministry of Labour (page of each occupation: /salarios/<occupation>) | https://numerando.com.br/salarios |',
    '','## Rows','','| id | quantity | value | unit | source | accessed |','|---|---|---|---|---|---|']
    for k,t,p,y,v in KK: o.append(f'| finbpay:id-kk-{k} | Indonesia 2026, pay guide of an HR software firm, {t}: {y} (page {p}) | {v} | million IDR a month | ID-KK | {D} |')
    for k,v in sa.items():
        if len(v)==3 and v[1]!='215000': o.append(f'| finbpay:sa-mp-{short(k)} | Saudi Arabia, recruiter\'s guide 2027, page {k}: low; medium; high; no years stated | {"; ".join(v)} | SAR a month | SA-MP27 | {D} |')
    for s,v,n,c in rows: o.append(f'| finbpay:br-cg-{s} | Brazil, October 2026, monthly wage at hiring, formal contracts, CBO {c} (page {s}), {n} contracts: lowest tenth; lowest quarter; median; highest quarter; highest tenth | {"; ".join(v)} | BRL a month | BR-CAGED | {D} |')
    open(R+'sources/ledger/study-9b-pay.md','w').write('\n'.join(o)+'\n'); print(len(o))
