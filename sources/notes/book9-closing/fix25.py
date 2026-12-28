import re
def f(s,L):
    p=f'parts/book9/careers/{s}.tex';t=open(p,encoding='utf8').read()
    for o,n in L:
        assert t.count(o)==1,(s,o[:50],t.count(o));t=t.replace(o,n)
    open(p,'w',encoding='utf8').write(t)
f('portfolio-manager',[("\n\n\\paragraph{Character.} The French association names","\nThe French association names"),
("\n\n\\paragraph{Investment director.} In the Paris region","\nIn the Paris region"),
(" US fund managers already hire and judge staff as part of their work."," US fund managers already hire and judge staff."),
("The schedule itself is regular for almost all of them.","The schedule is regular for almost all.")])
f('private-equity-associate',[("\n\n\\paragraph{Size of firms.} The Swedish firm manages 270 billion euros and works in more than 25 countries. Its teams cover companies, infrastructure and property.","\nThe Swedish firm works in more than 25 countries and manages 270 billion euros."),
(" The associate knows the figures of companies that the public does not know."," The associate knows figures that the public does not.")])
f('sales-trader',[("Brazil uses the pay that sales traders gave in their CVs on a career portal.","Brazil uses the pay stated in CVs on a career portal."),("official statistics for a group of similar occupations","official statistics for similar occupations")])
f('chief-financial-officer',[("so the first column is not the pay of a beginner","so the first column is not a beginner's pay"),("India: a recruiter's guide for large companies, its smallest group of firms.","India: the smallest group of firms in a recruiter's guide for large companies."),("Portugal: a guide without years. Saudi Arabia: a guide\nfor the middle level.","Portugal: a guide without years. Saudi Arabia: a guide, middle level."),("Spain and United\nKingdom: guides by years in the post.","Spain and United\nKingdom: guides by years."),("Netherlands: pay offered by two employers.","Netherlands: two employers.")])
