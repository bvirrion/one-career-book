"""One-off of 2026-12-23: new pay rows after the correction (own figures of the occupation before estimates)."""
import re
S='/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book9b-research/specs/'
def sub(slug, cc, new):
    p=S+slug+'.py'; t=open(p).read().split('\n'); out=[]; done=False
    pat={'es':r"(manual\('es'|es_ine\(|es_mp3\()",'sa':r"(manual\('sa'|sa_zen\(|sa_ctrl\()",'us':r"(manual\('us'|us_bls\(|us\()",'in':r"manual\('in'",'nl':r"(manual\('nl'|nl_cbs\()",'br':r"(manual\('br'|br_catho\()",'uk':r"(uk_ashe\(|uk_mm\(|manual\('uk')"}[cc]
    for l in t:
        if re.match(pat,l): 
            if not done: out.append(new); done=True
        else: out.append(l)
    assert done,(slug,cc); open(p,'w').write('\n'.join(out))
def addsrc(slug, line):
    p=S+slug+'.py'; t=open(p).read()
    if line in t: return
    t=t.replace('SOURCES = {\n','SOURCES = {\n'+line+'\n',1); open(p,'w').write(t)
def addrow(slug, line):
    p=S+slug+'.py'; t=open(p).read()
    if line.split(',')[0] in t: return
    t=t.replace('ROWS = [\n','ROWS = [\n'+line+'\n',1); open(p,'w').write(t)
band=lambda a,b,c,d,n: f"manual('es', [({a},{b},'G',''),({a},{b},'G',''),({c},{d},'G',''),({c},{d},'G','')], 'year', '', 2026, 'ES-MP-2026', 'EUR a year', f'{{P}}:es-guide', '{n}')"
sub('fund-administrator','es',band(25000,40000,40000,60000,"Recruiter\\'s guide, accountants in the support services of banks and asset managers: junior band, then senior band from five years; bonus left out."))
sub('investment-operations-analyst','es',band(25000,40000,40000,60000,"Recruiter\\'s guide, control of operations in banks and asset managers: junior band, then senior band from five years; bonus left out."))
sub('product-controller','es',band(30000,45000,45000,70000,"Recruiter\\'s guide, market risk control in banks, the nearest control job in the guide: junior band, then senior band from five years; bonus left out."))
sub('settlements-analyst','es',band(25000,35000,35000,60000,"Recruiter\\'s guide, back office of banks and asset managers: junior band, then senior band from five years; bonus left out."))
sub('regulatory-reporting-analyst','es',"manual('es', [(25000,40000,'G',''),(25000,40000,'G',''),(35000,50000,'G',''),(50000,80000,'G','')], 'year', '', 2026, 'ES-MP-2026', 'EUR a year', f'{P}:es-guide', 'Recruiter\\'s guide, compliance in banks, the nearest control job in the guide: analyst, associate from five years, vice-president at ten; bonus left out.')")
# India: the guide's band at ten years is a published figure
for s,lo,hi in [('fund-administrator',1800000,3500000),('investment-operations-analyst',1800000,2800000),('product-controller',1800000,3500000),('settlements-analyst',1800000,2800000),('regulatory-reporting-analyst',2000000,3500000)]:
    p=S+s+'.py'; t=open(p).read(); l=[x for x in t.split('\n') if x.startswith("manual('in'")][0]
    n=re.sub(r"\(\d+,\d+,'E','(?:(?!\),\().)*?'\)\], 'year'", f"({lo},{hi},'G','')], 'year'", l)
    assert n!=l, s; open(p,'w').write(t.replace(l,n))
# United States
addsrc('investment-operations-analyst',"'US-OST': ('Oregon State Treasury, job advertisement, investment analyst 2 (operations)', 'https://wiiin.org/resources/Documents/Oregon%20Gov%20Investment%20Analyst%202%20-%20Job%20Advertisement%20%202.pdf'),")
addrow('investment-operations-analyst',"('us-ost', 'United States, Oregon State Treasury, investment analyst (operations): 59,484 to 87,108 a year; sends trades to counterparties, confirms and affirms them, solves exceptions, processes dividends, splits, mergers and offers each day, daily reconciliations of cash and positions, data from outside providers; degree and four years of experience, or an equal mix; three years in a middle or back office wanted; a division of more than 50 people that looks after about 100 billion dollars', '59484; 87108; 4; 50', 'USD a year; years; people', 'US-OST'),")
sub('investment-operations-analyst','us',"manual('us', [(50260,50260,'E','lowest tenth of brokerage clerks'),(57920,57920,'E','half way from the lowest tenth to the median of brokerage clerks'),(59484,87108,'S',''),(59484,87108,'S','')], 'year', '', 2025, 'MNM-BROK', 'USD a year', f'{P}:us-mnm {P}:us-ost', 'National wages of brokerage clerks for the first years, then the pay range of a state treasury for analysts with four years of experience.')")
sub('accounts-clerk','us',"us_wa([('fiscal-technician-1','A'),('fiscal-technician-2','A'),('fiscal-technician-3','A'),('fiscal-technician-3','L')], 'Pay scale of the State of Washington, fiscal technicians 1 to 3; the grades ask for no experience, one to two years, and two years as a technician.')")
sub('credit-controller','us',"us_wa([('financial-recovery-enforcement-officer-1','A'),('financial-recovery-enforcement-officer-2','A'),('financial-recovery-enforcement-officer-3','A'),('financial-recovery-enforcement-officer-3','L')], 'Pay scale of the State of Washington, financial recovery officers 1 to 3; each grade asks for one more year.')")
sub('payroll-administrator','us',"manual('us', [(39500,39500,'E','lowest tenth of payroll and timekeeping clerks'),(48880,48880,'E','half way from the lowest tenth to the median of payroll and timekeeping clerks'),(44040,57252,'S',''),(48324,63252,'S','')], 'year', '', 2025, 'US-MNM-PAY', 'USD a year', f'{P}:us-mnm finwa:payroll-coordinator finwa:payroll-supervisor', 'National wages of payroll clerks, then the pay ranges of a payroll coordinator (four years wanted) and of a payroll supervisor in the State of Washington.')")
sub('management-accountant','us',"us_wa([('fiscal-analyst-1','A'),('fiscal-analyst-2','A'),('budget-analyst-3','A'),('budget-analyst-4','AL')], 'Pay scale of the State of Washington: fiscal analysts 1 and 2, budget analyst 3 (five to six years wanted), budget analyst 4, the supervisor.')")
sub('external-auditor','us',"us_wa([('assistant-state-auditor-1','A'),('assistant-state-auditor-2','A'),('assistant-state-auditor-3','A'),('assistant-state-auditor-3','L')], 'Pay scale of the auditors of the State of Washington; the second grade asks for one year, the third is the fully qualified level.')")
# Spain
sub('accounts-clerk','es',"manual('es', [(17201.10,17201.10,'A',''),(17201.10,17697.40,'A',''),(18405.30,18405.30,'A',''),(19113.19,19113.19,'A','')], 'year', '', 2026, 'ES-OFI-MAD', 'EUR a year', f'bizapay:es-ofi8 bizapay:es-ofi6 bizapay:es-ofi-up {P}:es-calc', 'Collective agreement of the offices of the Madrid region, clerk of level 8, level 6 after three years, seniority of 4 % for every four years: lowest pay, not usual pay.')")
addrow('accounts-clerk',"('es-calc', 'Computed from the agreement of the offices of the Madrid region: level 6 (17,697.40) with one and with two seniority rises of 4 %', '18405.30; 19113.19', 'EUR a year', 'ES-OFI-MAD'),")
sub('bookkeeper','es',"es_mp3('accountant (contable)', [(25,35),(35,42),(42,48)], [(35,42),(42,45),(45,55)], 'Recruiter\\'s guide, contable in small and medium firms.', pick='sme')")
sub('chartered-accountant','es',"es_mp3('accountant (contable)', [(25,35),(35,42),(42,48)], [(35,42),(42,45),(45,55)], 'Recruiter\\'s guide, contable in large firms.', pick='big')")
sub('management-accountant','es',"es_mp3('financial controller (controller financiero)', [(38,40),(40,48),(48,55)], [(42,45),(45,62),(62,80)], 'Recruiter\\'s guide, financial controllers in small and large firms.')")
# Brazil
for s,job in [('accounting-technician','accounting technician'),('chartered-accountant','accountant (contador)'),('external-auditor','auditor')]:
    pass
sub('accounting-technician','br',"manual('br', [(3181.39,3181.39,'S',''),(3447.61,3588.97,'S',''),(3889.29,3889.29,'S',''),(4754.71,4754.71,'S','')], 'month', 13, 2026, 'BR-UFSCAR', 'BRL a month', f'scipay:br-pccd {P}:br-ufscar', 'National pay scale of the federal universities, class D, in which accounting technicians are hired; basic pay, one step a year.')")
addsrc('accounting-technician',"'BR-UFSCAR': ('Universidade Federal de São Carlos, call for technical-administrative staff, 2026', 'https://sistemas.institutoverbena.ufg.br/2026/concurso-ufscar-tae/sistema/arquivos/anexos/EDITAL_DE_ABERTURA_UFSCAR-TAE_CONSOLIDADO.pdf'),")
addrow('accounting-technician',"('br-ufscar', 'Brazil, Universidade Federal de São Carlos, 2026: two posts of accounting technician, 40 hours, upper secondary school and a technical course; general accounting (entries, reconciliation, first check of invoices for payment, taxes, helps the accountants), fixed assets, depreciation, stock of goods, cost accounting and reports, accounts of projects; 3,029.90 a month in the call, before the rise of April 2026', '2; 40; 3029.90', 'posts; hours; BRL a month', 'BR-UFSCAR'),")
sub('chartered-accountant','br',"manual('br', [(5215.39,5215.39,'S',''),(5651.82,5883.55,'S',''),(6375.89,6375.89,'S',''),(7794.61,7794.61,'S','')], 'month', 13, 2026, 'BR-UFSC', 'BRL a month', f'scipay:br-pcce {P}:br-ufsc', 'National pay scale of the federal universities, class E, in which registered accountants are hired; basic pay, one step a year.')")
addsrc('chartered-accountant',"'BR-UFSC': ('Universidade Federal de Santa Catarina, call 001/DDP/2026 for technical-administrative staff', 'https://001ddp2026.concursos.ufsc.br/files/2026/02/Edital-001DDP2026-TAE-Site.pdf'),")
addrow('chartered-accountant',"('br-ufsc', 'Brazil, Universidade Federal de Santa Catarina, 2026: accountant (contador), class E: degree in accounting and registration with the regional council; auditor, class E, is a separate post', '1', 'class', 'BR-UFSC'),")
# India
sub('credit-controller','in',"in_mp((24050*12,26730*12,'first to third step of the clerks\\' scale of the public banks'), [(7,20),(12,40),(25,75)], 'shared service centres, accounts receivable and order to cash', 'Clerks\\' scale of the public banks at the start, then a recruiter\\'s guide for shared service centres.', 'FP-IN-CSA', 'finapay:in-csa')")
sub('management-accountant','in',"in_mp((48480*12,50480*12,'first two steps of the officers\\' scale of the public banks, as a stand-in for a graduate'), [(10,25),(15,40),(30,75)], 'shared service centres, management information, decision support and planning', 'Officers\\' scale of the public banks at the start, then a recruiter\\'s guide for shared service centres.', 'FP-IN-PO', 'finapay:in-po')")
sub('external-auditor','in',"in_mp((1000000,1288000,'up to the average offer to newly qualified members in the campus programme of the institute'), [(15,25),(20,45),(40,90)], 'audit, controls and risk', 'Campus programme of the institute, then a recruiter\\'s guide for audit and controls; counted from the admission as chartered accountant.', 'IN-MP-2025', 'characc:in-campus')")
sub('chartered-accountant','in',"in_mp((1288000,1288000,'average offer to newly qualified members in the campus programme of the institute'), [(12,20),(22,40),(35,70)], 'financial accounting, consolidation and statutory reporting', 'The institute\\'s campus programme for the start, then a recruiter\\'s guide; counted from the admission.', 'IN-ICAI-CAMP', f'{P}:in-campus')")
for s in ['credit-controller','management-accountant','external-auditor','chartered-accountant']:
    p=S+s+'.py'; t=open(p).read(); t='\n'.join(l for l in t.split('\n') if not (l.startswith("row('in-guide'") or l.startswith("('in-guide'"))); open(p,'w').write(t)
for s in ['bookkeeper','accounts-clerk','chartered-accountant','management-accountant']:
    p=S+s+'.py'; t=open(p).read(); t='\n'.join(l for l in t.split('\n') if not (l.startswith("row('es-guide'") or l.startswith("('es-guide'"))); open(p,'w').write(t)
# Netherlands
addsrc('credit-controller',"'NL-MAAS': ('Municipality of Maassluis, vacancy, financial administration, debtors and creditors, on 8baan.nl', 'https://www.8baan.nl/vacature/financieel-administratief-medewerker-debiteuren-crediteuren'),")
addsrc('accounts-clerk',"'NL-MAAS': ('Municipality of Maassluis, vacancy, financial administration, debtors and creditors, on 8baan.nl', 'https://www.8baan.nl/vacature/financieel-administratief-medewerker-debiteuren-crediteuren'),")
addrow('credit-controller',"('nl-maas', 'Netherlands, municipality of Maassluis, financial administration, debtors and creditors, 32 to 36 hours a week: keeps the financial records, watches open invoices, reminders and forced collection, contact with residents and firms; vocational diploma of level 4 in finance plus a course for local tax officers; scale 7, up to 3,831 a month for 36 hours, scale 6 possible at the start; personal budget of 17.05 %', '3831; 7; 4; 17.05', 'EUR a month; scale; level; %', 'NL-MAAS'),")
addrow('accounts-clerk',"('nl-maas', 'Netherlands, municipality of Maassluis, financial administration, debtors and creditors, 32 to 36 hours a week: keeps the financial records, watches open invoices, reminders and forced collection, contact with residents and firms; vocational diploma of level 4 in finance plus a course for local tax officers; scale 7, up to 3,831 a month for 36 hours, scale 6 possible at the start; personal budget of 17.05 %', '3831; 7; 4; 17.05', 'EUR a month; scale; level; %', 'NL-MAAS'),")
sub('credit-controller','nl',"nl_scale(GEM, '7', f'{P}:nl-maas', 'Pay scale 7 of the towns, in which a town hires for its debtors and creditors administration; without the personal budget of 17.05 %.')")
sub('accounts-clerk','nl',"nl_scale(GEM, '7', f'{P}:nl-maas', 'Pay scale 7 of the towns, in which a town hires for its creditors and debtors administration; without the personal budget of 17.05 %.')")
# UK
sub('accounts-clerk','uk',"uk_mm('accounts assistant in large corporations', [(25,28),(28,32),(32,37)], 'Recruiter\\'s guide, London, accounts assistants in large corporations.', 'accounting-finance')")
print('ok')
