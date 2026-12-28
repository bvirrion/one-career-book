from fx import *
P=lambda n: r'\paragraph{'+n+'}'
I=lambda n: r'\item \textbf{'+n+'}'
def cut(*a):
    for q in a: para(q,None)
# trend sentences (H8)
S('teaching-assistant'); r(r'in 2025/26, 33~\% more than in 2011/12.','in 2025/26.')
S('special-educational-needs-coordinator'); w(r'The number of plans rose by 11.6~\% in one year.','')
S('school-librarian'); w(r'In the Netherlands school libraries with a librarian fell from 709 in 2012 to 427 in 2022, which is 27~\% of the secondary schools.',r'In the Netherlands 427 school libraries had a librarian in 2022, which is 27~\% of the secondary schools.')
cut(P('Teaching.'),I('One class to teach.')); w(' A Dutch recruiter in Harlingen looked for an adviser on reading and media, a post between library and school.','')
S('interpreter'); w(r'an hour in 2026, two euros more than the year before.','an hour in 2026.')
S('localisation-specialist'); w('The campus is changing hands, and the new owner continues the course from autumn 2027.','')
S('sign-language-interpreter'); cut(I('Shortage.'))
S('copywriter'); w('It had been 11.457 four years earlier.',''); cut(P('Head of copy.'),I('Place.'))
S('court-interpreter'); w(r'in 2025, 12~\% more than the year before.','in 2025.'); cut(P('Rare languages.'),P('Sworn translator.'),I('Waiting.'))
S('publisher'); w(r', 0.6~\% less than the year before. They brought out 19.2~\% fewer new titles than in 2019, so as not to flood the shops.','.')
cut(P('Larger or smaller house.'),I('Hours.'))
S('foreign-correspondent'); w('Posts are few, and their number has fallen in some capitals.','Posts are few.')
# last pages
S('journalist'); cut(P('Freelance writer.'),I('Extra pay.'),I('Correspondents in the districts.')); 
S('broadcast-journalist'); cut(P('Own programmes.'),P('Head writer.'),I('Outside.'),I('Night work.'))
S('speechwriter'); cut(P('Training others.'),P('Independence.')); w('In doubtful cases the writer in the lower scale asks a senior colleague, and all of them discuss their texts with the speechwriters of other ministries.','')
S('physical-education-teacher'); cut(I('Load.'),I('School day.'),P('Second subject.')); w('teaches other subjects at the same schools, under the same rules.','teaches other subjects at the same schools.')
S('sports-scientist'); cut(P('Own practice.')); w('There is no fixed ladder: progress depends on accreditation, a specialisation and the person\'s own initiative.','')
S('sports-development-officer'); r(r'From the first project to the direction of a sports department (solid) and moves to neighbouring fields (dashed).',r'From the first project to the head of a department (solid) and moves to neighbouring fields (dashed).')
S('university-lecturer'); cut(P('Outside the university.'),P('India.'),I('Places.'),I('Term and vacation.')); w(r'In California the scale of professors begins at \usd{121300}.','')
S('adult-education-tutor'); cut(P('Guidance.'),P('Freelance work.'),I('Several places.'))
S('private-tutor'); cut(P('Material.'),P('School.'),I('Sitting.'))
S('translator'); cut(P('An agency.'),P('Teaching.'),I('Secrecy.'),P('Share of the income.'))
# measure boxes that spill one or two lines
S('teacher'); w(r'A tax-free bursary of \gbp{29000} is paid in physics, for example.',''); w(r'Universities and the state have contracted \num{14476} places in teaching master\'s up to 2029/30.'.replace("\\'","'"),'')
S('special-needs-teacher'); x('That row is a federal school, which pays more than the national floor shown for primary and secondary teachers, so it does not compare with theirs.','A federal school pays more than the national floor shown for primary and secondary teachers.')
S('language-teacher'); x(', trainers and teachers of adults in all subjects.','.')
S('education-inspector'); x('as an inspector; most have ten to twenty years in schools behind them.','as an inspector.'); x('with the supplement of the post in Spain and Saudi Arabia; for the United States the nearest occupation.','with the supplement of the post in Spain and Saudi Arabia.'); x('The Dutch row leaves out holiday and year-end pay. The Indonesian row is basic pay without allowances.','Dutch holiday and year-end pay and Indonesian allowances are left out.')
S('instructional-designer'); x('Public scales and notices in most countries, where the same scale covers many other jobs; percentiles of the nearest occupation in the United States; the careers service in the United Kingdom.','Public scales and notices in most countries, where the same scale covers many other jobs.'); x('the British ones in equal parts from the starter to the experienced designer.','the British ones climb in equal parts between the two figures of the careers service.'); x('The Dutch row leaves out holiday and year-end pay. The Indonesian row is basic pay without allowances.','Dutch holiday and year-end pay and Indonesian allowances are left out.')
S('proofreader'); x('the figures of a Dutch site for the self-employed.','the figures of a Dutch site for the self-employed, without holiday pay.'); x('The Dutch row leaves out holiday pay.','')
S('technical-writer'); x('The Spanish agreement for information technology does not name the job, and the levels are our choice; Portugal','The levels of the Spanish agreement for information technology are our choice; Portugal'); x('The Dutch firms ask for practice, so','The Dutch cells are without holiday pay. The firms ask for practice, so'); x('The Dutch row leaves out holiday pay.','')
done()
