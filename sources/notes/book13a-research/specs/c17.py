import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Product designer','https://www.prospects.ac.uk/job-profiles/product-designer'),
'UK-NCS':('National Careers Service (England), job profile, Product designer','https://nationalcareers.service.gov.uk/job-profiles/product-designer'),
'US-ONET':('O*NET OnLine, summary report 27-1021.00, Commercial and Industrial Designers','https://www.onetonline.org/link/summary/27-1021.00'),
}
R_=[
('uk-npay','United Kingdom, state careers service: beginner; experienced','26000; 46000','GBP a year','UK-NCS'),
('uk-tasks','United Kingdom, duties: brief with the client, sketches, 3D models and computer-aided design, detailed drawings with parts lists and costs, materials within the budget, manufacturing process, prototype, tests, feedback of users, work with engineers, manufacturers and marketing, budgets and deadlines, presentations, study of rivals, durable materials, 3D printing','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; with experience; senior and principal, or more','22000--30000; 30000--45000; 50000--80000','GBP a year','UK-PROSP'),
('uk-payd','United Kingdom: pay depends on sector, size and type of the employer, and is higher in London','text','text','UK-PROSP'),
('uk-hours','United Kingdom: about 37 hours a week, Monday to Friday, longer before deadlines, not normally at weekends; office, studio or workshop, sometimes near the production floor; visits to factories','37','hours a week','UK-PROSP'),
('uk-route','United Kingdom: usually a degree, foundation degree or HND in product design; entry without one is unlikely; portfolio with sketches, models and CAD; placements, competitions; competition for posts can be strong; a master is an advantage in some sectors','text','text','UK-PROSP'),
('uk-app','United Kingdom: apprenticeship at degree level, product design and development engineer, up to five years; also model making','5','years','UK-NCS'),
('uk-ncs','United Kingdom: beginner; experienced; hours a week, some evenings and weekends','26000; 46000; 40--42','GBP a year; hours','UK-NCS'),
('uk-emp','United Kingdom: in-house teams of large manufacturers, design consultancies small and large, freelance; consultancies mostly in the large cities','text','text','UK-PROSP'),
('uk-free','United Kingdom: self-employment is common with experience and contacts','text','text','UK-PROSP'),
('uk-women','United Kingdom: fewer women than men in the profession','text','text','UK-PROSP'),
('uk-lead','United Kingdom: senior designer or team leader, creative director, business development, own company; small firms offer few steps, a change of employer is often needed; chartered designer as a title of the professional body','text','text','UK-PROSP'),
('us-tasks','United States, tasks: sketches and blueprints, working models, feasibility, safety and cost, talks with engineering, marketing, production and sales, factory procedures watched, market research, models in paper, wood, glass, fabric, plastic or metal, packaging graphics','17','tasks','US-ONET'),
('us-cont','United States, share of industrial designers: talks in person every day 100; work in a group extremely important 77; more than 40 hours a week 75; telephone every day 70; exactness extremely important 58; sitting almost all the time 50','100; 77; 75; 70; 58; 50','%','US-ONET'),
('pt-year','Portugal, calculation: level 6 of the agreement of Aveiro (artapay:pt-aveiro, 1351.02 a month) times 14','18914.28','EUR a year','PT-BTE23'),
]
from more11 import MORE; R_+=MORE.get('product-designer',[])
from pay12 import PAY12; pay=PAY12['product-designer']
career('product-designer','proddes','product-designer (prefix `proddes`), Book 13 no. 17, written 2026-12-23',S,R_,pay)
