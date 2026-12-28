import sys,re;sys.path.insert(0,'sources/notes/book9-closing');from ed import *
P='product-controller';F='financial-analyst'
run([
(P,'the controller close to the risk department, and some change sides\n(\\cref{ch:risk-manager})','the controller close to the work of a risk manager\n(\\cref{ch:risk-manager})'),
(P,'\\textbf{Month end:} journals, balance sheet and general ledger are prepared and reconciled.','\\textbf{Month end:} journals are entered and reconciled with the general ledger.'),
(P,'a daily report shows the positions and new transactions.','in some posts a daily report shows the positions and the market risk.'),
(P,'Degree in economics, finance or accounting; an accountancy qualification for senior posts.','Degree in economics, finance or accounting, then a first post as analyst or trainee.'),
(P,'None named in the sources read; some employers ask for a qualified accountant.','None named in the vacancies read.'),
(P,'Employee of a bank, a broker or a firm that trades energy.','Employee of a bank or of a firm that trades energy.'),
(P,'{Controller, often\\\\ a qualified\\\\ accountant}','{Product\\\\ controller}'),
(P,'United Kingdom & bachelor, then ACCA, CIMA or ACA & 3 years and more & A levels','United Kingdom & bachelor in finance, economics or accounting & 3 years & A levels'),
(P,'The figures below concern the accountancy examinations\nand the degrees that vacancies name.','The figures below concern the accountancy examinations\nand the degrees of the kind that vacancies name.'),
(P,'Controllers test new systems and improve processes beside the daily work.','Controllers help with new systems and improve processes beside the daily work.'),
(F,'\\item \\textbf{Investment firms.} Junior analysts in the investment industry often work long hours. % ledger: finaanal:cfa-work\n',''),
(F,'United States & CFA, Level I (worldwide) & 43~\\% passed (August 2026)','United States & CPA examination, business analysis & 43.88~\\% passed (2026)'),
])
B={'prodcon:uk-cba','prodcon:us-clear','prodcon:ca-cap','finaanal:cfa-work','finaanal:cfa-l1','finaanal:cfa-l3'}
for s in (P,F):
    p=f'parts/book9/careers/{s}.tex';o=[]
    for l in open(p,encoding='utf8'):
        m=re.search(r'% ledger:(.*)$',l)
        if m:
            ids=[x.strip() for x in m[1].split(',')]
            if set(ids)&B:
                k=[x for x in ids if x not in B]
                if 'CPA examination, business' in l: k=['finbsch:us-cpa']
                if not k: print('EMPTY',s,l.strip()[:200])
                l=l[:m.start()]+'% ledger: '+', '.join(k)+'\n'
        o.append(l)
    open(p,'w',encoding='utf8').writelines(o)
    p=f'sources/ledger/{s}.md';o=[]
    for l in open(p,encoding='utf8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if c[0] in B or c[0] in ('CBA-LON','CLEAR','CAPITAL','CFA-FA','CFA-L1','CFA-L3'): print('row out',c[0]);continue
        o.append(l)
    open(p,'w',encoding='utf8').writelines(o)
