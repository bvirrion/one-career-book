import re
def lines(p,f):
    t=open(p).read(); n=f(t); assert n!=t,p; open(p,'w').write(n)
def setsa(slug,new):
    def f(t):
        t2,n=re.subn(r"(?m)^'sa':\(.*\]\),$",lambda m:new,t); assert n==1,(slug,n); return t2
    lines(f'w/{slug}.py',f)
G="('E',12350,None,'finapay:sa-tad','graduate programme of the stock exchange group, bachelor')"
C="('E',15560,16290,'finapay:sa-ctrl','control staff of a bank, two to three years'),('E',17740,None,'finapay:sa-ctrl','control staff of a bank, five years'),('E',21400,None,'finapay:sa-ctrl finapay:sa-raj-avg','average of the control staff of a bank')"
setsa('company-secretary',"'sa':('month',12,2025,'Pay of a graduate programme, then the control staff of one bank; no open figure for the post was found.','FP-SA-RAJ',["+G+","+C+"]),")
setsa('regulatory-affairs-lawyer',"'sa':('month',12,2025,'Pay of a graduate programme, then the control staff of one bank; no open figure for lawyers was found.','FP-SA-RAJ',["+G+","+C+"]),")
setsa('contract-manager',"'sa':('month',12,2025,'Pay of a graduate programme, then procurement managers with 3 to 7 years of experience; years assumed.','SA-ZENHR',["+G+",('E',17175,None,'contman:sa-calc','half way to the median of a procurement manager'),('E',22000,None,'bizbpay:sa-zen-proc','median of a procurement manager with 3 to 7 years'),('E',33000,None,'bizbpay:sa-zen-proc','highest figure of a procurement manager')]),")
setsa('data-protection-officer',"'sa':('month',12,2025,'Pay of a graduate programme, then cybersecurity analysts with 3 to 7 years of experience; years assumed.','SA-ZENHR',["+G+",('E',15175,None,'dataoff:sa-half','half way to the median of a cybersecurity analyst'),('E',18000,None,'lawbpay:sa-zen-law','median of a cybersecurity analyst with 3 to 7 years'),('E',28000,None,'lawbpay:sa-zen-law','highest figure of a cybersecurity analyst')]),")
setsa('public-affairs-adviser',"'sa':('month',12,2025,'Pay of a graduate programme, then marketing managers with 3 to 7 years of experience; no open figure for public affairs was found.','SA-ZENHR',["+G+",('E',12350,18000,'finapay:sa-tad bizapay:sa-zen-mm','from the graduate programme to the median of a marketing manager'),('E',18000,None,'bizapay:sa-zen-mm','median of a marketing manager with 3 to 7 years'),('E',28000,None,'bizapay:sa-zen-mm','highest figure of a marketing manager')]),")
def rep(p,*prs):
    def f(t):
        for a,b in prs:
            assert t.count(a)==1,(p,t.count(a),a[:60]); t=t.replace(a,b)
        return t
    lines(p,f)
rep('w/contract-manager.py',("'17175','SAR a month','LAW-SA-MPG'","'17175','SAR a month','SA-ZENHR'"))
rep('w/data-protection-officer.py',("('sa-half','Calculation from finapay:sa-tad and lawbpay:sa-mpg: a quarter and half of the way from 12,350 to 30,000','16762; 21175','SAR a month','LAW-SA-MPG')","('sa-half','Calculation from finapay:sa-tad and lawbpay:sa-zen-law: half way between 12,350 and 18,000','15175','SAR a month','SA-ZENHR')"))
t=open('w/regulatory-affairs-lawyer.py').read(); t,n=re.subn(r"(?m)^\('sa-calc'.*\n",'',t); assert n==1; open('w/regulatory-affairs-lawyer.py','w').write(t)
rep('w/company-secretary.txt',("In France, Spain, Portugal and Saudi Arabia the figures are those of company lawyers.","In France, Spain and Portugal the figures are those of company lawyers, in Saudi Arabia those of the control staff of a bank."),
("**Saudi Arabia.** A recruiter's guide prints \\sar{30000} to \\sar{40000} a month for corporate and board secretaries, with a middle figure of \\sar{35000}. §lawbpay:sa-mpg","**Saudi Arabia.** No open figure for the post was found. The 1,200 people in control functions at one large bank earned \\sar{256800} each on average in 2025, or \\sar{21400} a month. §finapay:sa-raj,finapay:sa-raj-avg"))
rep('w/contract-manager.txt',("India and the later Portuguese and Saudi points come from building and property;","India and the later Portuguese points come from building and property, the Saudi ones from purchasing;"),
("**Saudi Arabia.** Commercial managers on the client side of building, who follow its contracts, are given \\sar{40000} to \\sar{60000} a month in a recruiter's guide. Procurement managers with three to seven years of experience have a median of \\sar{22000}. §lawbpay:sa-mpg,bizbpay:sa-zen-proc","**Saudi Arabia.** No open figure for contract managers was found. Procurement managers with three to seven years of experience earn \\sar{15000} to \\sar{33000} a month in a guide of 2025, with a median of \\sar{22000}. §bizbpay:sa-zen-proc"))
rep('w/data-protection-officer.txt',("**Saudi Arabia.** A recruiter's guide gives heads of data governance \\sar{70000} to \\sar{90000} a month. Managers for governance, risk and compliance in information security start at \\sar{30000}. §lawbpay:sa-mpg","**Saudi Arabia.** No open figure for the post was found. Cybersecurity analysts with three to seven years of experience earn \\sar{12000} to \\sar{28000} a month in a guide of 2025, with a median of \\sar{18000}. §lawbpay:sa-zen-law"))
rep('w/public-affairs-adviser.txt',("France and Saudi Arabia come from recruiters, Spain from a survey of 331 professionals.","France comes from a recruiter, Spain from a survey of 331 professionals, Saudi Arabia from the pay of marketing managers."),
("**Saudi Arabia.** A recruiter's guide gives \\sar{25000} to \\sar{35000} a month for a policy specialist and \\sar{40000} to \\sar{80000} for a policy manager. §lawbpay:sa-mpp","**Saudi Arabia.** No open figure for public affairs was found. Marketing managers with three to seven years of experience earn \\sar{12000} to \\sar{28000} a month in a guide of 2025, with a median of \\sar{18000}. §bizapay:sa-zen-mm"),
("to {{sa0}} (Saudi Arabia) at the start; ten years on, {{id10r}} and {{sa10}}. §bizapay:id-kk-pr,lawbpay:sa-mpp","to {{fr0r}} (France) at the start; ten years on, {{id10r}} and {{fr10r}}. §bizapay:id-kk-pr,lawbpay:fr-mpa"))
rep('w/regulatory-affairs-lawyer.txt',("France, Spain and Saudi Arabia show companies and law firms.","France and Spain show companies and law firms, Saudi Arabia the control staff of a bank."),
("**Saudi Arabia.** A recruiter's guide gives legal counsel in companies \\sar{30000} to \\sar{50000} a month, senior legal counsel \\sar{40000} to \\sar{70000}. §lawapay:sa-mp-counsel,lawapay:sa-mp-senior","**Saudi Arabia.** No open figure for these lawyers was found. The 1,200 people in control functions at one large bank earned \\sar{256800} each on average in 2025, or \\sar{21400} a month. §finapay:sa-raj,finapay:sa-raj-avg"))
p='scripts/mk_shared.py'; t=open(p).read()
t=re.sub(r'(?m)^\("LAW-SA-MPG".*\n','("SA-ZENHR","ZenHR (personnel software), Saudi Arabia Salary Guide 2025 (monthly gross pay, middle level)","https://www.zenhr.com/en/salary-guide-ksa"),\n',t)
t=re.sub(r'(?m)^\("sa-mpg".*\n','("sa-zen-law","Saudi Arabia 2025, middle level of 3 to 7 years, minimum; median; maximum: cybersecurity analyst 12,000; 18,000; 28,000; internal auditor 9,000; 14,000; 20,000","12000; 18000; 28000; 9000; 14000; 20000","SAR a month","SA-ZENHR"),\n',t)
t=re.sub(r'(?m)^\("sa-mpp".*\n','',t); assert 'MPG' not in t; open(p,'w').write(t)
