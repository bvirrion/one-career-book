import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Exhibition designer','https://www.prospects.ac.uk/job-profiles/exhibition-designer'),
'UK-NCS':('National Careers Service, job profile, exhibition designer','https://nationalcareers.service.gov.uk/job-profiles/exhibition-designer'),
'UK-RMG':('Association for Science and Discovery Centres, vacancy, Exhibition and Spatial Designer, Royal Museums Greenwich, 2025','https://www.sciencecentres.org.uk/jobs/exhibition-and-spatial-designer-royal-museums-greenwich/'),
'US-ONET':('O*NET OnLine, summary report 27-1027.00, Set and Exhibit Designers','https://www.onetonline.org/link/summary/27-1027.00'),
'US-MNM':('My Next Move (U.S. Department of Labor), Set and Exhibit Designers','https://www.mynextmove.org/profile/summary/27-1027.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: brief of the client, sketches, mood boards, computer views, models and prototypes, floor plans, technical drawings, suppliers, contractors, audio-visual equipment, supervision of assembly and dismantling, budget and deadline, safety rules','text','text','UK-PROSP'),
('uk-mus','United Kingdom, museums: work with the curator and with education, marketing and conservation staff; light, humidity and secure display cases; travelling exhibitions; specialists for graphics, audio-visual and interactive parts','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; two to four years of experience; lead or head designer, more than','20000--26000; 29000--45000; 60000','GBP a year','UK-PROSP'),
('uk-free','United Kingdom: freelancers are paid by the exhibition or by the day, and need long experience and contacts','text','text','UK-PROSP'),
('uk-hours','United Kingdom: 9 to 5 in general, evenings and weekends before an opening; nights away from home common, trade shows abroad; several projects at once','9--5','hours','UK-PROSP'),
('uk-route','United Kingdom: degree in art and design, interior or spatial design; postgraduate course useful for museums; entry as junior or assistant with drawing-program skills; portfolio needed; driving licence usually needed','text','text','UK-PROSP'),
('uk-emp','United Kingdom: design consultancies and agencies, design-and-build firms, museums, galleries, science centres, event companies, architects','text','text','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: 25000 to 45000 GBP a year; 39 to 41 hours a week; 2 to 3 A levels for a degree; volunteers help to set up exhibitions at festivals, galleries, libraries','39--41','hours a week','UK-NCS'),
('uk-app','United Kingdom: apprenticeships as scenic construction technician or, in museums, collections technician','2','apprenticeships','UK-NCS'),
('uk-lead','United Kingdom: team leader, senior designer, own firm, set design for theatre, television and film','text','text','UK-NCS'),
('uk-rmg','United Kingdom, national museum in Greenwich, vacancy of 2025 for an exhibition and spatial designer','42000','GBP a year','UK-RMG'),
('uk-paydep','United Kingdom: pay depends on type and size of the firm, place, skills and experience','text','text','UK-PROSP'),
('uk-leadt','United Kingdom, experienced and lead designers: several projects from briefing to opening, team meetings, budget, technical accuracy of juniors and freelancers','text','text','UK-PROSP'),
('us-educ',"United States: a bachelor's or a master's degree is usually needed",'text','text','US-MNM'),
('us-tasks','United States, tasks: examine the objects, exhibition space and themes, plans with materials and special effects, traffic flow of visitors, safety, security systems, humidity and light with conservators, inspection of the finished exhibition, removal','27','tasks','US-ONET'),
('us-cont','United States, share of set and exhibit designers: more than 40 hours a week 90; e-mail every day 86; time pressure at least weekly 52; hands on objects or tools more than half of the time 38','90; 86; 52; 38','%','US-ONET'),
('us-pay','United States, set and exhibit designers, pay a year: lowest tenth below; median; highest tenth above','41750; 75240; 135410','USD a year','US-MNM'),
('nl-year','Netherlands, calculation: group 9 of the museums (artapay:nl-mus), step 0 and step 10, times 12','42804; 54432','EUR a year','NL-MUS-26'),
]
from more11 import MORE; R_+=MORE.get('exhibition-designer',[]); from pay11 import PAY; pay=PAY['exhibition-designer']
career('exhibition-designer','exhides','exhibition-designer (prefix `exhides`), Book 13 no. 6, written 2026-12-23\n\nNot readable: rmo.nl copy of the museum agreement (robots; the text of the museum association was used instead).',S,R_,pay)
