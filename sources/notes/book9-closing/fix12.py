import re
R=[('accounting-technician','In a large team they have colleagues of the same training, and in a small firm the technician may be the only trained person in finance.'),
('branch-manager','The banks hired 200 in that year.'),
('central-banker','During the programme the assistants work beside economists with a doctorate.'),
('central-banker','The bank can also move its supervisors from one post to another.'),
('central-banker','The British graduate programme pays \\gbp{37250} in London and \\gbp{33525} in Leeds.'),
('chartered-accountant','Others set up financial systems or work for charities and public bodies.'),
('external-auditor','The office in the State of Washington has nearly 500 employees and more than a dozen regional offices. More than three quarters of the staff are auditors.'),
('financial-planner','At the end of 2025 the country had 2,908 of them. Others work as independent planners.'),
('fraud-investigator','Their cases include stolen identities and agents who keep the premiums of their customers.'),
('fraud-investigator','The first class asks for one year of experience, for example with claims, and the fourth for several years as an investigator.'),
('loss-adjuster','Beginners work beside experienced experts.'),('loss-adjuster','It deals with roads, tunnels, dams, ports and energy plants.'),
('loss-adjuster','In the Netherlands a client may choose a counter-expert after a fire or a car accident.'),
('mortgage-underwriter','The employer asks for two years of study in banking and finance and experience in credit analysis.'),
('internal-auditor','Others leave audit for the information technology, finance, sales or marketing department.')]
for s,a in R:
    p=f'parts/book9/careers/{s}.tex';t=open(p,encoding='utf8').read();r=re.escape(a).replace('\\ ',r'\s+');t,n=re.subn(r'\s*\n?'+r+r'\s*(?=% ledger|\n)','\n',t,1)
    print(s,n);t=re.sub(r'\n(% ledger:)',r' \1',t) if False else t
    open(p,'w',encoding='utf8').write(t)
