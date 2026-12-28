import re
def edit(s,subs):
    p=f'parts/book9/careers/{s}.tex'; t=open(p,encoding='utf8').read()
    for a,b in subs:
        if t.count(a)!=1: print('!!',s,t.count(a),a[:80]); continue
        t=t.replace(a,b)
    open(p,'w',encoding='utf8').write(t)
edit('anti-money-laundering-analyst',[("{Bachelor\\\\ in law,\\\\ criminology\\\\ or business}","{Degree in law\\\\ or business}"),("{Bank\\\\ or police\\\\ work}","{Bank or\\\\ police work}"),("{KYC\\\\ analyst:\\\\ customer\\\\ checks}","{Customer\\\\ checks (KYC)}"),("{Senior\\\\ analyst\\\\ or team\\\\ lead}","{Senior analyst\\\\ or team lead}")])
edit('institutional-salesperson',[("{Long\\\\ internship in\\\\ a market\\\\ room}","{Long\\\\ internship}")])
edit('loan-officer',[("The arithmetic travels better: a ratio of debt to income means the same in Lisbon and in Jakarta.","The ratio of debt to income is calculated in the same way everywhere.")])
edit('credit-analyst',[("\\paragraph{India.} State Bank of India asks credit","\\paragraph{Experience asked in India.} State Bank of India asks credit"),
("An analyst follows the industries of the borrowers. A new rule for lorries or a bad harvest changes the risk of many files on the same day.","An analyst follows the industries of the borrowers after the loan has been granted. The loss of a major contract, shrinking margins or a large rise in debts are warnings that a loan is getting worse, and such a borrower is watched more often."),
("\\paragraph{Desk work.} 85\\,\\% sit almost all day. Half call it extremely important to repeat the same tasks, and nine in ten call exactness very or extremely important. The schedule is regular for 95\\,\\%, and half work more than 40 hours a week. % ledger: credana:us-people, credana:us-work, credana:us-time\n\n","")])
edit('mortgage-adviser',[("The adviser explains this together with the yearly rate that contains all costs, which in France serves to compare offers. % ledger: mortadv:es-cuo, mortadv:fr-bdf","The adviser shows the customer how the debt shrinks over the years. % ledger: mortadv:es-cuo"),
("Customers are extremely important in the work of 84\\,\\% of the US group, and four in five talk with somebody face to face every day.","Customers are extremely important in the work of 84\\,\\% of the US group."),
("Dutch offices offer weeks of 32 to 40 hours, and advisers on assignment work partly from home. In the UK the week has 36 to 42 hours in a contact centre, an office or the customer's home. % ledger: mortadv:nl-shop, mortadv:nl-senior, mortadv:uk-time","Dutch offices offer weeks of 32 to 40 hours, and advisers on assignment work partly from home. % ledger: mortadv:nl-shop, mortadv:nl-senior"),("\\paragraph{Place and hours.}","\\paragraph{Weeks in the Netherlands.}")])
edit('personal-banker',[("Certificates for advice are national. The Dutch \\loc{Wft} diploma, the Brazilian \\loc{CPA} and the Saudi exams each test the rules of one country, so a banker who moves sits new ones. % ledger: finalic:nl-wft, finalic:br-cpa, finalic:sa-rbf","Certificates for advice are national. A Dutch \\loc{Wft} diploma stays valid with one exam in each period of three years. Of the Saudi exam for front-line staff 11\\,\\% is about Sharia principles, and only Saudis, citizens of the Gulf states and those treated like them can apply for it on their own. % ledger: finalic:nl-wft, finalic:sa-rbf, finalic:sa-rbfx"),
("\\paragraph{Expert or all-rounder.} The French guide of 2016 saw the job split in two. Some advisers become experts in one field, others answer for almost everything. % ledger: persban:fr-split\n\n",""),
("Wealth advisers get \\eur{38000} to \\eur{60000}. % ledger: finafr:mp-agence, finafr:mp-cgp","Wealth advisers get \\eur{38000} to \\eur{60000}. The French guide of 2016 saw two ways for the adviser of private customers: a specialist in one field, or a generalist for almost everything. % ledger: finafr:mp-agence, finafr:mp-cgp, persban:fr-split"),
("\\paragraph{A larger portfolio.}","\\paragraph{Pay of the next posts.}")])
for s in('relationship-manager','private-banker','branch-manager'):
    edit(s,[("Saudi Arabia starts from the average pay of those who take risks for one bank","Saudi Arabia starts from the average pay of specialist staff in the control functions of one bank")])
    p=f'parts/book9/careers/{s}.tex'; t=open(p).read().replace('finapay:sa-risk','finapay:sa-ctrl'); open(p,'w').write(t)
    p=f'data/pay/{s}.csv'; t=open(p).read()
    for a,b in (('18770,18770','14100,14100'),('20650,21580','15560,16290'),('23440,23440','17740,17740'),('28100,28100','21400,21400'),('Average pay of the staff who take risks for one bank at ten years.','Average pay of the staff in control functions of one bank at ten years.'),('steps of grade 10','steps of grade 8'),('finapay:sa-risk','finapay:sa-ctrl')): 
        assert a in t,(s,a); t=t.replace(a,b)
    open(p,'w').write(t)
    p=f'sources/ledger/{s}.md'; t=open(p).read(); print(s,'sa-risk in ledger:',t.count('sa-risk'))
p='data/pay/trader.csv'; t=open(p).read()
t=t.replace("sa,0,18770,18770,month,12,2025,E,base,finapay:sa-risk,\"Average pay of the staff who take risks for one bank, at ten years.\",the bank's average times the steps of the civil service","sa,0,12350,14000,month,12,2025,E,base,finapay:sa-tad,\"Graduate programme of the stock exchange group, then the average of the staff who take risks for one bank.\",the pay of the exchange group's graduate programme"); assert 'sa,0,12350' in t; open(p,'w').write(t)
edit('trader',[("Saudi Arabia the staff who take risks at one bank","Saudi Arabia the graduate programme of the stock exchange group and then the staff who take risks at one bank"),("trader:pt-gui, finapay:sa-risk,","trader:pt-gui, finapay:sa-tad, finapay:sa-risk,")])
