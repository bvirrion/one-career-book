import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Graphic designer','https://www.prospects.ac.uk/job-profiles/graphic-designer'),
'UK-NCS':('National Careers Service, job profile, graphic designer','https://nationalcareers.service.gov.uk/job-profiles/graphic-designer'),
'US-ONET':('O*NET OnLine, summary report 27-1024.00, Graphic Designers','https://www.onetonline.org/link/summary/27-1024.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: meetings with clients or account managers, time and price, ideas, presentation, sketches and layouts ready for print, proofreading, orders to illustrators and photographers, work with printers, copywriters and web developers','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; middle level; senior or creative lead; creative director about','20000--25000; 29000--35000; 35000--50000; 67000','GBP a year','UK-PROSP'),
('uk-free','United Kingdom, freelance, a day','150--350','GBP a day','UK-PROSP'),
('uk-hours','United Kingdom: 37 to 40 hours from Monday to Friday, extra hours before deadlines; shared studio, long periods at the computer','37--40','hours a week','UK-PROSP'),
('uk-route','United Kingdom: a visual-arts degree is the standard; without one a strong portfolio can be enough, though progress is difficult; internship very useful; a mix of commercial and own projects, print and digital','text','text','UK-PROSP'),
('uk-paydep','United Kingdom: pay depends on employer, sector, place, experience and reputation; the best paid jobs are in London and other large cities','text','text','UK-PROSP'),
('uk-like','United Kingdom: satisfaction comes from good work, from seeing designs in use, and from a reputation','text','text','UK-PROSP'),
('uk-emp','United Kingdom: most vacancies in agencies for advertising design, brands and corporate communication; also in-house teams','text','text','UK-PROSP'),
('uk-lead','United Kingdom: junior, designer, senior who leads projects and guides juniors, studio manager; people usually change employer to move up; self-employment with contacts and reputation','text','text','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: 25000 to 40000 GBP a year; 2 to 3 A levels for a degree; also a college course and a start as design assistant','25000--40000','GBP a year','UK-NCS'),
('uk-next','United Kingdom: creative director, project or studio manager, freelance, own agency, advertising, marketing, illustration, web design, teaching','text','text','UK-NCS'),
('us-tasks','United States, tasks: size and place of pictures and text, style and size of type, logos, product pictures, web sites, charts, research on the target group, archive of images, instructions for the printer, moving graphics for television news','17','tasks','US-ONET'),
('us-cont','United States, share of graphic designers: sitting almost all the time 79; time pressure every day 70; e-mail every day 90; more than 40 hours a week 55; highly competitive 53; the same movement almost all the time 53','79; 70; 90; 55; 53; 53','%','US-ONET'),
('pt-year','Portugal, calculation: level 6 of the agreement of Aveiro (artapay:pt-aveiro) times 14','18914.28','EUR a year','PT-BTE23'),
('in-year','India, calculation: contract of the national arts centre (artapay:in-ignca) times 12','480000','INR a year','IN-IGNCA'),
('br-year','Brazil, calculation: class E, first step (scipay:br-pcce) times 13','67800.07','BRL a year','MGI-T91'),
]
from more11 import MORE; R_+=MORE.get('graphic-designer',[]); from pay11 import PAY; pay=PAY['graphic-designer']
career('graphic-designer','grapdes','graphic-designer (prefix `grapdes`), Book 13 no. 8, written 2026-12-23',S,R_,pay)
