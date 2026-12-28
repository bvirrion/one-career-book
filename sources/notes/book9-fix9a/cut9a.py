"""Fixer 9A: paragraphs cut because they repeat, so that no chapter ends on a nearly empty page. Run once."""
import re
C={'investment-banker':['Contact.'],'trader':['Attention.','Losses.','Risk and compliance.'],
'investment-analyst':['California.@How selective','Skills.@How selective','Independence.','Rules.','Specialising.'],
'private-equity-associate':['Many files.','Confidence.','Judging funds.'],'venture-capitalist':['Public funds.','To larger deals.'],
'risk-manager':['Quiet and busy times.','Constant learning.'],'esg-analyst':['Quality of the data.','Risk departments.'],
'stockbroker':['Telephone and e-mail.'],'sales-trader':['Telephone and e-mail.'],'mergers-and-acquisitions-analyst':['Waiting.','Contacts.']}
for s,ps in C.items():
    p=f'parts/book9/careers/{s}.tex'; t=open(p).read()
    for q in ps:
        h,_,sec=q.partition('@'); a=t.index('\\section{'+(sec or 'Working conditions'))
        m=re.compile(r'\\paragraph\{'+re.escape(h)+r'\}.*?% ledger:[^\n]*\n\n?',re.S).search(t,a)
        assert m and m[0].count('\\paragraph')==1,(s,q)
        t=t[:m.start()]+t[m.end():]
    open(p,'w').write(t)
import glob
a='\\par\\smallskip{\\small Examples: exams and posts that belong to the job, and selective courses from which it can be entered. No school listed here is required.}'
b='\\par\\smallskip{\\small Examples of exams, posts and selective courses that can lead to the job. None is required.}'
n=0
for p in glob.glob('parts/book9/careers/*.tex'):
    t=open(p).read()
    if a in t: open(p,'w').write(t.replace(a,b)); n+=1
print(n)
