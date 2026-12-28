import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Illustrator','https://www.prospects.ac.uk/job-profiles/illustrator'),
'UK-NCS':('National Careers Service, job profile, illustrator','https://nationalcareers.service.gov.uk/job-profiles/illustrator'),
'US-ONET':('O*NET OnLine, summary report 27-1013.00, Fine Artists, Including Painters, Sculptors, and Illustrators','https://www.onetonline.org/link/summary/27-1013.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: talks with clients, editors and authors, reading the text to be illustrated, research of sources and styles, drawing and painting by hand and with programs, changes after comments, keeping deadlines, running and promoting the own business, approaching new clients, exhibitions','text','text','UK-PROSP'),
('uk-free','United Kingdom: most illustrators are freelance, salaried posts are not common (games, fashion trends); prices depend on client and use of the picture; some keep a part-time job while the list of clients grows','text','text','UK-PROSP'),
('uk-agent','United Kingdom, commission of illustration agencies; of literary agents','25--35; 15','%','UK-PROSP'),
('uk-hours','United Kingdom: 39 to 41 hours a week, variable; long hours, evenings and weekends before a deadline, otherwise free choice of hours','39--41','hours a week','UK-NCS'),
('uk-long','United Kingdom: keeping deadlines can mean long hours, weekends and evenings; freelancers choose their hours','text','text','UK-PROSP'),
('uk-route','United Kingdom: open to all graduates, entry without a degree is possible; talent, promotion and the ideas in the portfolio count more than the subject; a master helps those who want to teach','text','text','UK-PROSP'),
('uk-markets','United Kingdom: advertising, design consultancies, corporate communication, children\'s books, magazines, animated films, government information; children\'s books pay well for those who also write','text','text','UK-PROSP'),
('uk-promote','United Kingdom: orders come from showing a chosen portfolio to art directors, publishing editors and design studio managers; directories of publishers','text','text','UK-PROSP'),
('uk-place','United Kingdom: creative studio, home or the business of a client','text','text','UK-NCS'),
('uk-courses','United Kingdom: evening classes, online courses, competitions and workshops keep the portfolio up to date and varied and can give exposure','text','text','UK-PROSP'),
('fr-aa-sal','France 2023, average yearly gross pay from a private employer of the illustrators who had one (their artistic income: artapay:fr-aa-illu, mean 9600)','17000','EUR a year','FR-DEPS-AA23'),
('uk-ncs','United Kingdom, state careers service: pay variable; degree or higher diploma with 1 to 3 A levels, college course, apprenticeship as a junior animator, or direct approach with examples of work','1--3','A levels','UK-NCS'),
('uk-next','United Kingdom: medical or scientific illustration, teaching; art director; illustration together with other paid work','text','text','UK-NCS'),
('uk-lead','United Kingdom: many live from a reputation, others combine illustration with teaching; some become art director','text','text','UK-PROSP'),
('us-tasks','United States, tasks: ink, water colour, charcoal, oil or computer, talks with editors, writers and art directors, portfolio, marketing, reference photographs, sketches for approval, cartoon characters, artwork that explains written messages','20','tasks','US-ONET'),
('us-cont','United States, share of fine artists and illustrators: a lot of freedom in decisions 86; hands at work almost all the time 84; time pressure once a year or more but not every month 32','86; 84; 32','%','US-ONET'),
]
from more11 import MORE; R_+=MORE.get('illustrator',[]); from pay11 import PAY; pay=PAY['illustrator']
career('illustrator','illust','illustrator (prefix `illust`), Book 13 no. 11, written 2026-12-23',S,R_,pay)
