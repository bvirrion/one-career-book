import sys; sys.argv=['x']
exec(open('/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book9b-research/respec.py').read().split("band=lambda")[0])
sub('bookkeeper','us',"us_wa([('fiscal-technician-2','A'),('fiscal-technician-3','A'),('fiscal-specialist-1','A'),('fiscal-specialist-2','AL')], 'Pay scale of the State of Washington: fiscal technicians 2 and 3, then fiscal specialists 1 and 2, the staff who keep the financial records of a state office.')")
sub('accounting-technician','us',"manual('us', [(39024,49968,'S',''),(41463,55054,'E','a quarter of the way up the two ranges'),(43902,60139,'E','the middles of the two ranges'),(48780,70310,'S','')], 'year', '', 2026, 'US-GJA', 'USD a year', f'{P}:us-cities', 'Pay ranges of two cities for this job title, Columbia (South Carolina) and Sacramento (California): lower ends at the start, upper ends at ten years.')")
sub('pension-administrator','nl',"manual('nl', [(2545,2545,'S',''),(2911,2911,'E','a quarter of the way up the two scales'),(3278,3278,'E','middle of the two scales'),(4010,4010,'S','')], 'month', 13.96, 2026, 'NL-PGGM', 'EUR a month', f'{P}:nl-pay', 'Two scales printed for this post by one large pension administrator, with 8 % holiday pay and a thirteenth month, for 36 hours a week: start, then end of the scales.')")
sub('chartered-accountant','us',"us_wa([('fiscal-analyst-2','A'),('fiscal-analyst-3','A'),('fiscal-analyst-4','A'),('fiscal-analyst-5','AL')], 'Pay scale of the State of Washington, fiscal analysts 2 to 5, accountants with a degree and one to five years of work before the grade.')")
p=S+'pension-administrator.py'; t=open(p).read(); a="[(5905.79,5905.79,'E','starting pay named in the call of 2022, up to this amount')"; assert a in t; open(p,'w').write(t.replace(a,"[(5905.79,5905.79,'S','')"))
for s,job in [('bookkeeper','x'),('chartered-accountant','x')]:
    p=S+s+'.py'; t=open(p).read().split('\n'); out=[]
    for l in t:
        if l.startswith("manual('id'") or l.startswith('id_aniday('):
            if s=='chartered-accountant': out.append("row('id-guide', 'Indonesia, salary guide 2026, pay a month: accountant with 2 to 5 years 6 to 10 million; professional services, entry level 5 to 8 million, senior level 16 to 30 million', '6000000--30000000', 'IDR a month', 'ID-ANIDAY')")
            z={"bookkeeper":"(12500000,16000000,'E','upper half of the middle band of professional services')","chartered-accountant":"(16000000,30000000,'E','senior band of professional services')"}[s]
            out.append("manual('id', [(5729876,5729876,'E','legal minimum of Jakarta, assumed for a beginner'),(6000000,10000000,'G',''),(6000000,10000000,'G',''),"+z+"], 'month', 13, 2026, 'ID-ANIDAY', 'IDR a month', f'{P}:id-guide minw:id-ump', 'Salary guide, accountants with 2 to 5 years; the first and the last point are estimates.')")
        else: out.append(l)
    open(p,'w').write('\n'.join(out))
