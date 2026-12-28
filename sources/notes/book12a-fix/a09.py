from fx import *
HA='The Dutch row leaves out holiday and year-end pay.'; HO='The Dutch row leaves out holiday pay.'
IA='The Indonesian row is basic pay without allowances.'
for s in 'school-counsellor school-head education-inspector instructional-designer education-researcher university-lecturer special-educational-needs-coordinator editor journalist broadcast-journalist court-interpreter speechwriter publisher foreign-correspondent sports-scientist athletic-trainer sports-development-officer'.split(): S(s); how(HA)
for s in 'school-librarian proofreader technical-writer copywriter'.split(): S(s); how(HO)
S('sports-coach'); how('The Dutch row includes holiday and year-end pay.')
for s in 'teaching-assistant school-counsellor school-head education-inspector instructional-designer school-librarian sports-scientist sports-development-officer'.split(): S(s); how(IA)
for s in ('education-researcher','university-lecturer'): S(s); how('The Indonesian row, unlike that of the teachers, counts the allowances announced for the post.')
S('athletic-trainer'); w('Teams in professional sport pay most, but few trainers work there. % ledger: ','Teams in professional sport pay most, but few trainers work there. % ledger: spt:us-where, ')
done()
