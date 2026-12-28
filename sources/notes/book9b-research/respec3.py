exec(open('/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book9b-research/respec.py').read().split("band=lambda")[0])
sub('chartered-accountant','uk',"uk_mm('financial accountant in smaller firms', [(50,60),(55,65),(65,75)], 'Recruiter\\'s guide, London, financial accountants in small and medium firms, a post for qualified accountants.', 'accounting-finance')")
p=S+'settlements-analyst.py'; t=open(p).read(); a="(85500,85500,'E','middle of the range of one investment bank'),"; assert a in t; open(p,'w').write(t.replace(a,"(64000,107000,'S',''),"))
