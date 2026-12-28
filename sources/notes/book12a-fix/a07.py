from fx import *
S('physical-education-teacher'); us('25-2022.00',note_='National wages of all middle school teachers.'); sa2()
fr('teach:fr-insee',['2-3','5','10'],note_='Same scale as the other secondary teachers, with the allowances every teacher has; then the usual pay band of the profession by age (27 to 34, then 35 to 38, for a first post at about 25).'); cells('fr',['0'],basis='total')
w('The teacher answers for the safety of the pupils and may have to explain a decision in court. When a Dutch girl broke her leg over a hurdle, the judges looked at the plan of the teachers. The hurdles were padded, stood further apart and were jumped in a fixed order from easy to hard, so the school was not liable.','The teacher answers for the safety of the pupils, chooses exercises that fit their age and strength and puts them in order from easy to hard. After an accident a court may judge whether the teachers planned and supervised the lesson well.')
w('A combined course of five years also gives the qualification for primary schools;','A combined course of five years also makes a class teacher in primary schools;')
w('In the Netherlands the right to teach in primary schools can be gained in the same course.','In the Netherlands a combined course also gives the right to teach all subjects in primary schools.')
para(r'\paragraph{England.} \num{1346}',r'\paragraph{England.} \num{1346} people began postgraduate training for the subject in 2026/27.')
w(' A sports coach on a contract for one school year gets \\inr{21250}.','')
w('Private schools pay less than the public ones: \\usd{60220} and \\usd{61810}.','Private middle schools pay a median of \\usd{60220} and private secondary schools \\usd{61810}, less than the public ones.') if False else None
x('The Dutch and Spanish rows show specialists in primary schools.','The Dutch and Spanish rows show specialists in primary schools, the Spanish one on the scale of Castile and León.')
x('The French cells after the first are the usual pay band by age, the Brazilian ones add steps of a tenth, and the American ones climb from the lowest tenth to the median.','The French cells after the first are the official pay band by age, the Brazilian ones add a tenth after five and again after ten years, and the American ones are '+USQ+'. The Dutch holiday and year-end pay, the Indian allowances and the Indonesian allowance for certified teachers are left out.')
para(r'\item \textbf{Place.} Gym',r'\item \textbf{Place.} Gym, field and pool.','phystea:pt-ipp, phystea:id-kl')
sel('United Kingdom','\\num{1346} beginners (2026/27)','phystea:uk-itt')
nosel('United States'); fin(); done()
