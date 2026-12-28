"""Writes the rows of sources/ledger/study-9a-guides.md (prefix finagui). python3 sources/notes/book9a-research/guides.py"""
o=[]
def r(i,q,v,u,k): o.append(f"| finagui:{i} | {q} | {v} | {u} | {k} | 2026-12-23 |")
fr={'part':('adviser for private customers (conseiller clientèle particuliers)','32000--35000; 35000--40000; 38000--44000; above 45000'),
'cgp':('wealth adviser in a branch network (conseiller en gestion de patrimoine)','38000--42000; 42000--46000; 46000--52000; 50000--60000'),
'prof':('adviser for professional customers (conseiller clientèle professionnels)','40000--44000; 44000--50000; 50000--58000; 55000--60000'),
'agence':("branch manager, 7 to 12 people (directeur d'agence)",'44000--48000; 46000--50000; 50000--60000; above 60000'),
'credoc':('documentary credit officer (gestionnaire crédits documentaires)','38000--42000; 42000--48000; 48000--55000; 55000--60000'),
'cred':('credit analyst (analyste crédit)','40000--45000; 44000--50000; 48000--60000; 60000--75000'),
'caff':("business banker for firms (chargé d'affaires entreprises)",'42000--45000; 45000--50000; 55000--60000; above 60000'),
'cagr':("business banker for large firms (chargé d'affaires grandes entreprises)",'55000--60000; 60000--65000; 65000--70000; above 70000'),
'dca':("head of a business centre (directeur centre d'affaires)",'60000--65000; 65000--70000; 68000--75000; above 75000'),
'assbp':('assistant private banker','45000--50000; 50000--60000; 55000--65000; above 65000'),
'bp':('private banker (banquier privé)','55000--65000; 60000--75000; 75000--95000; above 100000'),
'assger':('assistant fund manager (assistant gérant)','50000--55000; 55000--60000; 58000--65000; above 60000'),
'ger':('fund manager (gérant)','55000--60000; 60000--70000; 70000--100000; above 100000'),
'dirinv':("investment or fund director (directeur d'investissement, de fonds)",'100000--120000; 120000--150000; 150000--180000; above 180000'),
'ma':('mergers and acquisitions, equity and debt capital markets (M\\&A, ECM, DCM)','55000--65000; 70000--95000; 100000--150000; above 150000'),
'cover':('coverage analyst','45000--55000; 50000--70000; 70000--100000; above 100000'),
'struct':('structurer of financial products (structureur)','55000--75000; 75000--100000; 100000--120000; above 120000'),
'rm':('relationship manager of an investment bank','40000--50000; 50000--60000; 60000--75000; 75000--90000'),
'marche':('market analyst, buy side and sell side (analyste marché)','40000--50000; 50000--75000; 70000--80000; 80000--95000'),
'comp':('compliance officer','40000--45000; 45000--55000; 55000--70000; 70000--95000'),
'kyc':('KYC and anti-money-laundering officer (gestionnaire KYC, LAB)','37000--45000; 40000--48000; 45000--55000; 55000--70000'),
'risq':('risk analyst (analyste risques)','40000--45000; 45000--55000; 55000--70000; 70000--80000'),
'drisq':('head of risk (directeur des risques)','90000--110000; 100000--130000; 130000--150000; above 150000'),
'alm':('analyst of assets and liabilities (ALM)','45000--52000; 52000--60000; 60000--80000; 80000--100000'),
'ir':('officer for financial communication and investor relations','40000--45000; 45000--60000; 60000--80000; 80000--120000'),
'maent':('analyst of mergers and acquisitions in a firm (analyste M\\&A)','45000--50000; 50000--60000; 70000--100000; 100000--150000'),
'reinv':('investment manager in a property company','42000--48000; 48000--80000; 75000--95000; 95000--115000'),
'reana':('analyst or valuer in a property company','38000--42000; 42000--52000; 52000--65000; 65000--75000')}
for k,(n,v) in fr.items(): r('fr-'+k,f"France, Paris region, a recruiter's guide for 2026, {n}: fixed gross pay a year with 0--2 / 2--5 / 5--10 / 10--15 or more years of experience",v,'EUR a year','FG-FR-MP')
r('fr-esg',"France, the same guide, ESG analyst (analyste ESG), with 0--6 / 6--15 / 15 or more years",'38000--50000; 50000--80000; 80000--100000','EUR a year','FG-FR-MP')
r('fr-irdir',"France, the same guide, director of investor relations, with 5--10 / 10--15 / 15 or more years",'80000--110000; 90000--150000; 120000--300000','EUR a year','FG-FR-MP')
r('fr-place',"France, the same guide: the values stand for the Paris region; the regions are 5 to 20 \\% lower",'5--20','\\%','FG-FR-MP')
es={'sales':('sales in asset management','25000--40000; 45000--70000; 70000--100000; 100000--150000'),'pm':('portfolio management','30000--45000; 50000--70000; 70000--90000; 90000--120000'),
'pbn':('private banker, national banks and boutiques','25000--40000; 60000--70000; 75000--85000; 90000--120000'),'pbi':('private banker, international banks','30000--50000; 50000--70000; 80000--150000; 150000--220000'),
'crm':('relationship manager in corporate banking','25000--35000; 35000--60000; 60000--90000; 90000--150000'),'man':('mergers and acquisitions, national banks and boutiques','45000--50000; 55000--70000; 75000--100000; 120000--150000'),
'mai':('mergers and acquisitions, international banks','50000--65000; 75000--100000; 130000--160000; 180000--200000'),'pe':('private equity','35000--55000; 55000--75000; 75000--110000; 110000--180000'),
'comp':('compliance','25000--40000; 35000--50000; 50000--80000; 85000--120000'),'aml':('anti-money-laundering (AML)','25000--40000; 45000--60000; 60000--80000; 85000--120000')}
for k,(n,v) in es.items(): r('es-'+k,f"Spain, a recruiter's guide for 2026, {n}: fixed gross pay a year by rank, analyst / associate / vice-president / director (no years given)",v,'EUR a year','FG-ES-MP')
for k,n,v in (('branch','commercial banking, head of a branch (director)','40000--55000; 55000--75000'),('firms','commercial banking, manager for firms (gerente de empresas)','25000--40000; 35000--50000'),('crisk','control functions, credit risk','30000--45000; 40000--70000'),('mrisk','control functions, market risk and operational risk','30000--45000; 45000--70000')):
    r('es-'+k,f"Spain, the same guide, {n}, junior / senior",v,'EUR a year','FG-ES-MP')
for k,n,v in (('mam','mergers and acquisitions, international banks','5500000--9000000; 10000000--15000000; 16000000--22000000; 25000000--40000000'),('mad','mergers and acquisitions, Indian banks and firms','2800000--4500000; 4500000--8500000; 8000000--10500000; 11000000--20000000'),
 ('pb','private banker, Indian banks','1000000--2000000; 2000000--6000000; 6000000--9000000; 10000000--15000000'),('peg','private equity and venture capital, global funds','6000000--12000000; 13000000--20000000; 18500000--40000000; 40000000--60000000'),
 ('pes','private equity and venture capital, the smallest funds','3000000--5000000; 5000000--8000000; 7500000--12000000; 12000000--20000000')):
    r('in-'+k,f"India, a recruiter's guide for 2025, {n}: base pay a year by rank, associate / vice-president / director / managing director (no years given)",v,'INR a year','FG-IN-MP')
r('in-cf',"India, the same guide, corporate finance in firms (mergers, investor relations, raising of funds), with 3--5 / 5--10 / 10--15 / 15 or more years",'2200000--3000000; 2800000--7000000; 5000000--12000000; 7500000--20000000','INR a year','FG-IN-MP')
for k,n,v in (('branch','branch manager (diretor de agência)','35000--60000'),('part','manager of private customers','35000--45000'),('firms','manager of business customers','35000--55000'),('spb','senior private banker','42000--70000'),('pb','private banker','30000--50000'),
 ('adv','financial adviser','28000--55000'),('wc','wealth management consultant','28000--45000'),('swm','senior wealth management','45000--85000'),('hrisk','head of risk','75000--110000'),('risk','risk manager','40000--80000'),('riska','risk analyst','24000--50000'),
 ('scred','senior credit analyst','35000--60000'),('cred','credit analyst','25000--40000'),('cap','manager, capital markets','40000--65000'),('dcm','debt capital markets','25000--42000'),('smia','senior market information analyst','40000--70000'),('mia','market information analyst','25000--42000'),
 ('hib','head of investment banking or corporate finance','80000--160000'),('mcf','manager, corporate finance','55000--90000'),('scf','senior consultant, corporate finance','35000--50000'),('cf','consultant, corporate finance','25000--35000'),
 ('im','investment manager','60000--100000'),('isa','senior investment analyst or associate','30000--55000'),('ia','investment analyst or associate','28000--55000'),('sir','investor relations, senior','38000--55000'),('ir','investor relations','28000--40000'),
 ('pm','portfolio manager','30800--70000'),('am','asset manager','55000--80000'),('ama','asset management analyst','23000--35000'),('compm','compliance manager','35000--80000'),('comp','compliance officer','23000--35000')):
    r('pt-'+k,f"Portugal, Lisbon, a recruiter's guide for 2026, {n}: lowest and highest gross pay a year (no years given)",v,'EUR a year','FG-PT-AD')
for k,n,v in (('iba','investment banking, analyst','30000; 35000; 40000'),('ibas','investment banking, associate','35000; 45000; 55000'),('ibvp','investment banking, vice-president','65000; 75000; 90000'),('ibd','investment banking, director','75000; 90000; 100000'),
 ('isas','institutional sales, associate','30000; 40000; 55000'),('isvp','institutional sales, vice-president','60000; 75000; 85000'),('isd','institutional sales, director','75000; 90000; 110000'),
 ('pea','private equity, analyst','30000; 35000; 40000'),('peas','private equity, associate','40000; 50000; 60000'),('pesa','private equity, senior associate','50000; 60000; 70000'),('pevp','private equity, vice-president or director','70000; 80000; 100000'),
 ('vca','venture capital, analyst','25000; 30000; 35000'),('vcas','venture capital, associate','35000; 40000; 50000'),('vcsa','venture capital, senior associate','45000; 50000; 60000'),('vcvp','venture capital, vice-president or director','60000; 75000; 90000'),
 ('ra','risk analyst','22000; 25000; 30000'),('rsa','senior risk analyst','25000; 30000; 35000'),('rm','risk manager','35000; 45000; 55000'),('rh','head of risk','60000; 80000; 100000')):
    r('sa-'+k,f"Saudi Arabia, a recruiter's guide for 2027, {n}: low / medium / high pay a month (the page calls the amounts yearly, which would lie below the lowest pay of the public service; read as monthly)",v,'SAR a month','FG-SA-MP')
r('id-comp',"Indonesia, guide of a payroll firm for 2026, compliance officer (anti-money-laundering named as a specialism), pay a month with 0--2 / 3--5 / more than 5 years",'6000000--8500000; 11000000--18000000; 20000000--35000000','IDR a month','FG-ID-COMP')
r('id-compf',"Indonesia, the same guide, compliance officers in finance, the best-paid sector",'11000000--26000000','IDR a month','FG-ID-COMP')
for k,n,v in (('pb','personal banker at the largest private bank','7000000--10000000'),('rm','relationship manager at two state banks','9000000--16000000'),('ca','credit or risk analyst at a state bank','10000000--18000000'),('cap','credit analyst at a private bank','9000000--15000000'),('ro','relationship officer at a private bank','6000000--9000000'),('bm','branch manager at a state bank','30000000--55000000'),('bmp','branch manager at a private bank','25000000--45000000')):
    r('id-'+k,f"Indonesia, survey of bank pay by a payroll firm, March 2026, {n}: estimated range a month (no years given)",v,'IDR a month','FG-ID-BANK')
r('uk-cib','United Kingdom, graduate careers service, corporate investment banker: typical start; with three to five years; senior bankers and directors, base pay, or more','40000--70000; 70000--120000; 150000','GBP a year','FG-UK-CIB')
r('uk-tra',"United Kingdom, the same, financial trader: entry in London (25,000 to 40,000 elsewhere); with a few years' experience; senior traders up to, or more; bonuses come on top",'30000--50000; 60000--120000; 250000','GBP a year','FG-UK-TRA')
r('uk-inv','United Kingdom, the same, investment analyst: trainees in London; trainees elsewhere; with experience; senior level above','32000--40000; 28000--33000; 65000--100000; 110000','GBP a year','FG-UK-INV')
r('uk-ret','United Kingdom, the same, retail banker: start in customer-facing posts; graduate programmes; experienced; branch managers; area managers from','25000--28000; 34000--42000; 28000--40000; 35000--50000; 70000','GBP a year','FG-UK-RET')
r('uk-adv','United Kingdom, the same, financial adviser: junior; with experience; senior; wealth managers may earn more than','30000--45000; 35000--60000; 55000--100000; 100000','GBP a year','FG-UK-ADV')
r('uk-rsk','United Kingdom, the same, risk manager: risk analysts at the start; managers; experienced managers; senior managers','28000--33000; 35000--45000; 50000--75000; 75000--100000','GBP a year','FG-UK-RSK')
r('uk-fra','United Kingdom, the same, financial risk analyst: technicians; up to five years; senior, with seven to ten years','25000--30000; 35000--50000; 55000--90000','GBP a year','FG-UK-FRA')
r('uk-sto','United Kingdom, the same, stockbroker: juniors in a large bank; in some London firms; base pay with experience','25000; 40000; 100000--150000','GBP a year','FG-UK-STO')
r('nl-branch','Netherlands, one bank, director of a local office, 2026, gross pay a month for 40 hours','6502--10003','EUR a month','FG-NL-HB')
r('pt-bdp','Portugal, Banco de Portugal, agreement of the central bank, base pay a month, table of 2024, by level: 8 1,239.61; 9 1,368.37; 10 1,491.42; 11 1,667.48; 12 1,810.20; 13 1,976.71; 14 2,177.98; 18 3,079.20 (highest step 4,907.71)','1239.61; 1368.37; 1491.42; 1667.48; 1810.20; 1976.71; 2177.98; 3079.20--4907.71','EUR a month','FG-PT-BDP')
p='sources/ledger/study-9a-guides.md'
t=open(p,encoding='utf8').read()
h=t.split('## Rows')[0].replace('https://static.ie.edu/CMC/Career%20Education/Career%20Website/MARKET%20OVERVIEW/ |','https://static.ie.edu/CMC/Career%20Education/Career%20Website/MARKET%20OVERVIEW/India%20Salary%20guide%202025%20(Michael%20Page).pdf |')
open(p,'w',encoding='utf8').write(h+'## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n'+'\n'.join(o)+'\n')
