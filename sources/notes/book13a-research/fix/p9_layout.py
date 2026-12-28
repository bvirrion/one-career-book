import sys; sys.path.insert(0,'sources/notes/run-9-14-tools')
from lib13a import *
def item(title):
    t=e._get(); k=t.count('\\item \\textbf{'+title+'}')
    if k!=1: e.bad.append((e.cur,k,title)); print('!!item',e.cur,k,title); return
    a=t.index('\\item \\textbf{'+title+'}'); b=min(x for x in (t.find('\\item',a+5),t.find('\\end{itemize}',a)) if x>0); e._put(t[:a]+t[b:])
def items(s,*x):
    S(s); [item(i) for i in x]
def cut(*x): [w(i,'') for i in x]
def pdel(title):
    para(title,None)
items('graphic-designer','Team.','Competition.','Satisfaction.'); pdel('What changes the pay.')
items('visual-effects-artist','Comments.','Exactness.','Software developer'); pdel('Other countries and fields.')
items('game-artist','Who works there.','Software developer'); pdel('Abroad.')
items('game-designer','Freedom.','Body.','Pressure.','Web designer','Animator'); cut('Health, fitness and education also order games. Interface design is a near field.')
items('art-director','Body.','Company.','Photographer','Game artist'); cut('Posts also exist abroad, and large agencies work in many countries.','Busy periods can disturb private life.')
items('product-designer','Who works there.','Freedom.','3D modeller')
items('fashion-designer','Freedom.','Exactness.','Company.','Pressure.'); cut('People often change jobs.','Some designers move to homeware and gifts, others to buying, styling or teaching.')
items('textile-designer','Contracts.','Graphic designer'); cut('Several clients at once, advice and workshops make the income steadier.','Others make small series of hand-woven or knitted pieces.','A course in textile technology prepares for this field.')
items('concept-artist','Body.','Company.','Towns.','Animator'); cut('Storyboards, comics and book illustration ask for the same drawing skills.','Others move to other work before or after production.')
items('automotive-designer','Exactness.','Team.','Place.'); pdel('Teaching.'); pdel('Own company.')
items('ceramicist','Customers.'); cut('The Dutch industry makes mostly bricks and roof tiles.',"The British potters' association selects members for the quality of their work.",r'48~\% repeat the same movements more than half the time.'); pdel('Teaching.')
items('glassblower','Freedom.','Risk.','Travel.'); cut('In laboratory glass a mistake can be serious.')
items('art-conservator','Posture.','Team.','Ceramicist'); cut(r'Half have a lot of freedom in their decisions.') if False else None; pdel('Where the work is.')
items('writer','Judgement.','Competition.'); pdel('Stage, screen and games.'); cut("The group includes writers for magazines, advertising and firms, whose dates are closer than those of a novelist.")
items('fashion-model','Safety.'); pdel('More markets.'); cut('The French agreement also calls the career generally short.','Fittings mean standing still for a long time in front of several people.')
items('poet','At a desk.','In front of people.','Refusals.','Several incomes.'); pdel('Residencies.')
items('gallery-manager','Irregular sales.','Store manager')
done()
