"""Pay rows of neighbouring careers of Book 12 side by side, country by country, in national currency a year (thousands). family12.py [family]"""
import csv,sys
F=dict(teach='teaching-assistant early-years-teacher primary-school-teacher teacher special-needs-teacher vocational-teacher language-teacher physical-education-teacher private-tutor adult-education-tutor special-educational-needs-coordinator school-librarian school-counsellor school-head education-inspector instructional-designer education-researcher university-lecturer',
lang='proofreader translator interpreter court-interpreter sign-language-interpreter localisation-specialist technical-writer copywriter editor publisher journalist broadcast-journalist foreign-correspondent speechwriter',
psy='psychologist clinical-psychologist counselling-psychologist educational-psychologist occupational-psychologist neuropsychologist health-psychologist forensic-psychologist sports-psychologist psychotherapist counsellor addiction-counsellor',
social='mental-health-support-worker family-support-worker victim-support-worker refugee-caseworker community-worker youth-worker social-worker housing-officer employment-adviser careers-adviser probation-officer social-care-manager',
sci='social-researcher ux-researcher sociologist anthropologist demographer criminologist geographer political-scientist linguist philosopher historian',
museum='archivist librarian school-librarian museum-curator museum-educator heritage-officer archaeologist historian',
sport='sports-coach physical-education-teacher sports-scientist sports-psychologist professional-athlete sports-referee athletic-trainer sports-development-officer')
MN=dict(month=12,year=1,week=52,day=220,hour=1800)
def fmt(r):
    f=float(r['per_year'] or MN.get(r['period'],1)) if r['period']!='year' else 1
    a,b=float(r['low'])*f/1000,float(r['high'])*f/1000; k=1000 if r['cc']=='id' else 1
    a/=k;b/=k; return (f'{a:.0f}' if abs(a-b)<.5 else f'{a:.0f}-{b:.0f}')+r['kind']
if __name__=='__main__':
    for fam in sys.argv[1:] or F:
        D={s:list(csv.DictReader(open(f'data/pay/{s}.csv'))) for s in F[fam].split()}
        for cc in 'fr nl es pt br in id sa us uk'.split():
            print(f'== {fam} {cc}')
            for s,R in D.items():
                v=[r for r in R if r['cc']==cc]
                print(f'{s[:26]:27}'+' '.join(f'{fmt(r):>10}' for r in v)+'  | '+next((r['note'] for r in v if r['note']),'')[:95])
