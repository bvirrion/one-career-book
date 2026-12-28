def f(s,L):
    p=f'parts/book9/careers/{s}.tex';t=open(p,encoding='utf8').read()
    for o,n in L:
        assert t.count(o)==1,(s,o[:50],t.count(o));t=t.replace(o,n)
    open(p,'w',encoding='utf8').write(t)
f('portfolio-manager',[("\n\n\\paragraph{How many hold it.} About 4,000 people had earned the Brazilian CGA","\nAbout 4,000 people had earned the CGA"),
("first two levels of investment officers in California, then a portfolio manager in New Jersey and, as an estimate, one at the pension fund of California's teachers.","two levels of a Californian fund, then a manager in New Jersey and, as an estimate, one at a fund for teachers.")])
f('equity-research-analyst',[(" Financial analysts have six months to pass the AMF exam or the employer's own test. % ledger: finafr:omb-marche, finalic:fr-amf"," % ledger: finafr:omb-marche"),
("that need the examination of the AMF or an internal test.","that need the examination of the AMF or an internal test within six months."),
("\n\n\\paragraph{Knowledge of an industry.} Some British posts","\nSome posts")])
f('sales-trader',[("The bonus can be a large part of income in this job, so the table shows only the secure part.","The bonus can be a large part of income."),
("Indonesia and Saudi Arabia are estimates from nearby posts. 27 cells","Indonesia and Saudi Arabia rest on nearby posts. 27 cells")])
f('mergers-and-acquisitions-analyst',[(" The advertisement did not name a certificate.%","%"),
(", whose last value is the pay of senior bankers and directors. France",", at the end for senior bankers and directors. France"),
("The Netherlands uses two advertisements, one of January 2025 and one without a date.","The Netherlands uses two advertisements."),
("The United States shows all financial and investment analysts, and firms that advise on mergers can pay more.","The United States shows all financial and investment analysts; advisers on mergers can earn more.")])
