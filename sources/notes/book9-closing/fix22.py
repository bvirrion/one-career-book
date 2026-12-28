import re
def f(s,L):
    p=f'parts/book9/careers/{s}.tex';t=open(p,encoding='utf8').read()
    for o,n in L:
        assert t.count(o)==1,(s,o[:50],t.count(o));t=t.replace(o,n)
    open(p,'w',encoding='utf8').write(t)
f('investment-analyst',[("lead a team or change to a neighbouring trade.%","lead a team or change to a neighbouring trade. Experienced analysts also guide trainees.%"),
("\\paragraph{Training others.} Experienced analysts guide trainees and junior colleagues beside their own work.% ledger: finainv:uk-tasks\n\n",""),
])
f('private-equity-associate',[("\n\n\\paragraph{Investment director in France.} In the Paris region the director of a fund starts","\nIn the Paris region the director of a fund starts"),
(" Juniors and the middle level support this person."," Juniors support this person.")])
f('product-controller',[("\\item \\textbf{Management accountant} (\\cref{ch:management-accountant}): prepares budgets and reports for managers.\n",""),
("Energy traders employ product controllers as well. The post in London offers","Energy traders employ product controllers as well. A post in London offers"),
(" Spanish guides list both kinds of post among the control areas of a bank. % ledger: prodcon:uk-oil, prodcon:es-guide"," % ledger: prodcon:uk-oil")])
