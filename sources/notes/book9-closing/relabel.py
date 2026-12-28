"""Labels of pay cells (ruling of 2026-12-23): a neighbouring job's printed pay, or an assumed grade, is E. One est row a country."""
import csv,glob,re,sys,os
A=('0','2-3','5','10')
T=[ # slug, cc, points, method
('mortgage-adviser','fr',A,'pay of bank advisers for private customers, the nearest post in the guide'),
('mortgage-adviser','pt',A[:3],'grade of a client manager in the agreement of the banks, which does not name the adviser for home loans'),
('mortgage-adviser','es',('5',),'level 8 of the agreement, assumed for specialised commercial staff'),
('personal-banker','es',('5',),'level 8 of the agreement, assumed for specialised commercial staff'),
('loan-officer','es',('5',),'level 8 of the agreement, assumed for specialised commercial staff'),
('relationship-manager','es',('5',),'level 8 of the agreement, assumed for specialised commercial staff'),
('financial-planner','in',A[:2],'officer scale I of the public banks, assumed for this work'),
('private-banker','in',A[:1],'officer scale I of the public banks, assumed for the years before the first contract post'),
('financial-crime-analyst','fr',A,'pay of compliance officers, the nearest post in the guide'),
('financial-crime-analyst','id',A,'pay of compliance officers, the nearest post in the guide'),
('financial-crime-analyst','es',A[2:],'pay of anti-money-laundering staff, the nearest post in the guide'),
('equity-research-analyst','in',A[:2],'officer scale I of the public banks, assumed for this work'),
('institutional-salesperson','in',A[:1],'officer scale I of the public banks, assumed for this work'),
('institutional-salesperson','in',A[1:],'highest fixed pay in posts for sales to wealthy private clients, a neighbouring job'),
('trader','in',A,'officer scale I of the public banks, assumed for their dealers'),
('portfolio-manager','in',A[:2],'pay of analysts at a pension trust, the step before this post'),
('portfolio-manager','id',('5',),'pay offered for investment research at a fund company, a neighbouring job'),
('private-equity-associate','uk',('0','5'),'pay of corporate investment bankers, from whom the funds recruit'),
('private-equity-associate','id',('0','5'),'pay offered by an advisory firm and by a fund company, neighbouring jobs'),
('venture-capitalist','id',('0','5'),'pay offered by an advisory firm and by a fund company, neighbouring jobs'),
('mergers-and-acquisitions-analyst','in',A[:2],'pay of analysts at a pension trust, a neighbouring job'),
('real-estate-investment-analyst','id',('0','5'),'pay offered to analysts of other investments'),
('credit-rating-analyst','nl',A,'pay of credit and risk staff of two banks, the nearest work'),
('credit-rating-analyst','es',A[:2],'agreement of the banks, which does not cover rating agencies'),
('credit-rating-analyst','pt',A[:2],'agreement of the banks, which does not cover rating agencies'),
('credit-rating-analyst','br',('0','10'),'pay of risk analysts, the nearest work'),
('credit-rating-analyst','in',A,'pay of credit analysts in public banks, the nearest work'),
('credit-rating-analyst','us',A,'pay of a pension fund and of a federal supervisor of banks, the nearest work'),
('credit-rating-analyst','uk',A,'pay of credit analysts of banks, the nearest post in the guide'),
('investor-relations-manager','nl',A,'pay of finance staff of banks, since none was found for this title'),
('investor-relations-manager','in',A[:3],'contract posts for analysts and investment officers, neighbouring jobs'),
('investor-relations-manager','id',('0','5'),'pay offered for corporate finance and investment research, neighbouring jobs'),
('investor-relations-manager','us',A,'pay scales of the debt office of one state, which deals with buyers of bonds'),
('fund-administrator','id',A[1:],'pay of accounting staff, the nearest job in the guide'),
('fund-administrator','sa',('5',),'pay of accountants, the nearest job in the guide'),
('investment-operations-analyst','sa',('5',),'pay of financial analysts, the nearest job in the guide'),
('product-controller','es',A,'pay of market risk control staff, the nearest control job in the guide'),
('product-controller','id',A[1:],'pay of accountants, the nearest job in the guide'),
('regulatory-reporting-analyst','es',A,'pay of compliance staff, the nearest control job in the guide'),
('regulatory-reporting-analyst','id',A,'pay of compliance officers, the nearest job in the guide'),
('settlements-analyst','id',A[1:],'pay of finance staff, the nearest job in the guide'),
('bookkeeper','id',('2-3','5'),'pay of accountants, the nearest job in the guide'),
('payroll-administrator','id',A[1:],'pay of accounting staff, the nearest job in the guide'),
('it-auditor','in',A[2:],'pay of internal auditors of banks, the nearest job in the guide'),
('financial-controller','id',A,'pay of finance managers, the nearest post in the guide'),
('external-auditor','sa',('5',),'pay of accountants, the nearest job in the guide'),
('financial-planning-and-analysis-analyst','sa',('5',),'pay of financial analysts, the nearest job in the guide'),
('reinsurance-broker','in',A,'officers of the state reinsurer, the other side of the contract'),
('mortgage-underwriter','uk',('5',),'the offer for two years or more kept, since no later pay is printed'),
('fraud-investigator','pt',A,'grades of technician and manager in the agreement of agents and brokers, assumed for this work'),
]
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom');CN['in']='India'
CUR=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP');CUR['in']='INR'
rows={};src={}
for f in glob.glob('sources/ledger/*.md'):
    sec=''
    for l in open(f,encoding='utf8'):
        if l.startswith('## '):sec=l[3:].strip().lower()
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('|') and sec=='sources' and len(c)>2: src.setdefault(c[0],l)
        if l.startswith('|') and sec=='rows' and ':' in c[0]: rows[c[0]]=c
def addrow(s,rid,q,v,u,key):
    p=f'sources/ledger/{s}.md';t=open(p,encoding='utf8').read()
    if f'| {rid} |' in t: return
    i=t.index('## Rows') if '## Rows' in t else t.lower().index('## rows'); j=t.lower().index('## sources')
    head,sc=(t[:j],t[j:]) if j>i else (t[i:],None)
    if j>i: A_=t[i:j]; pre=t[:i]; S_=t[j:]
    else: S_=t[j:i]; pre=t[:j]; A_=t[i:]
    if f'| {key} |' not in S_: S_=S_.rstrip('\n')+'\n'+src[key].rstrip('\n')+'\n\n'
    A_=A_.rstrip('\n')+f'\n| {rid} | {q} | {v} | {u} | {key} | 2026-12-23 |\n\n'
    open(p,'w',encoding='utf8').write((pre+A_+S_ if j>i else pre+S_+A_).rstrip('\n')+'\n')
def prefix(s):
    import collections
    ids=[x for x in re.findall(r'^\| ([a-z0-9]+):',open(f'sources/ledger/{s}.md',encoding='utf8').read(),re.M)]
    return collections.Counter(ids).most_common(1)[0][0]
if __name__=='__main__':
  done=0
  for s,cc,pts,m in T:
    p=f'data/pay/{s}.csv';R=list(csv.reader(open(p,encoding='utf8')));h=R[0];P=prefix(s)
    vals=[];ids=[];per='year'
    for r in R[1:]:
        if r[0]==cc and r[1] in pts:
            d=dict(zip(h,r))
            if d['kind']=='E': print('already E',s,cc,r[1]);continue
            r[h.index('kind')]='E';r[h.index('method')]=m;done+=1
            vals.append((d['low']+('--'+d['high'] if d['high']!=d['low'] else '')));per=d['period']
            base=[x for x in d['ledger'].split()]
            for x in base:
                if x not in ids and '-est' not in x: ids.append(x)
            rid=f'{P}:{cc}-est-near'+('b' if s=='institutional-salesperson' and pts==A[1:] else '')
            r[h.index('ledger')]=d['ledger']+' '+rid
    if vals:
        key=rows[ids[0]][-2]
        pt=', '.join({'0':'start','2-3':'2 to 3','5':'5','10':'10 years'}[x] for x in pts)
        addrow(s,rid,f'Estimate, {CN[cc]} ({pt}): {m} (from {", ".join(ids)})','; '.join(vals),f'{CUR[cc]} a {per}',key)
        with open(p,'w',encoding='utf8',newline='') as f: csv.writer(f,lineterminator='\n').writerows(R)
  print(done,'cells relabelled')
