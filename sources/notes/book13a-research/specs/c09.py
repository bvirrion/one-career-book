import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Web designer','https://www.prospects.ac.uk/job-profiles/web-designer'),
'UK-NCS':('National Careers Service, job profile, web designer','https://nationalcareers.service.gov.uk/job-profiles/web-designer'),
'US-ONET':('O*NET OnLine, summary report 15-1255.00, Web and Digital Interface Designers','https://www.onetonline.org/link/summary/15-1255.00'),
'EU-EAA':('European Commission, European Accessibility Act','https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/european-accessibility-act-eaa_en'),
'W3C-WCAG':('W3C, Web Accessibility Initiative, WCAG 2 overview','https://www.w3.org/WAI/standards-guidelines/wcag/'),
}
R_=[
('uk-tasks','United Kingdom, duties: needs of the client, specification, sample pages with font, size and colours, graphics and animations, domain name and hosting, content management, search engines, accessibility and privacy law, statistics of visits, proofreading, repairing code, test, hand-over and training of the client','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: entry (average 22000); junior to middle; several years','18000--24000; 27500--31000; 40000--50000','GBP a year','UK-PROSP'),
('uk-payd','United Kingdom: pay is higher in London and the South East and for specialists; small companies often offer only a salary; freelancers earn more an hour, without guaranteed work, pension, holiday or sick pay','text','text','UK-PROSP'),
('uk-hours','United Kingdom: 37 to 42 hours, Monday to Friday, extra evenings before deadlines; some posts on call for unexpected problems; work from almost any place; hours at a screen strain eyes and back','37--42','hours a week','UK-PROSP'),
('uk-women','United Kingdom: share of women in the technology industry about','20','%','UK-PROSP'),
('uk-route','United Kingdom: a qualification is not always necessary; larger employers ask for a degree and two or more A levels; design or computing subjects; portfolio essential, a site for friends, a charity or a school club counts; self-taught designers are hired with a good portfolio','text','text','UK-PROSP'),
('uk-pg','United Kingdom: a postgraduate qualification is not necessary but can help where competition is high and for posts with management','text','text','UK-PROSP'),
('uk-learn','United Kingdom: keeping up with techniques, design ideas and trends is essential for the whole career','text','text','UK-PROSP'),
('uk-emp','United Kingdom: agencies with many clients and quick change; in-house teams with perhaps one large site; freelance with peaks and quiet months','text','text','UK-PROSP'),
('uk-lead','United Kingdom: four or five years to become senior designer; then large projects, teams, usability, a creative or a technical speciality, teaching','4--5','years','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: 28000 to 50000 GBP a year; degree, college course, apprenticeship or a start as web support assistant; 2 to 3 A levels for a degree','28000--50000','GBP a year','UK-NCS'),
('uk-next','United Kingdom: lead web designer, creative studio manager, freelance, own business, application development, online trade, social media','text','text','UK-NCS'),
('us-tasks','United States, tasks: design and build sites, supporting code, tests on browsers and devices, new visual concepts, research with users, checking of links, storyboards and time plans, style guide, site maps and page templates, manuals','20','tasks','US-ONET'),
('us-cont','United States, share of web and digital interface designers: e-mail every day 93; work in a group extremely important 81; sitting almost all the time 69; exactness extremely important 67; time pressure every day 53','93; 81; 69; 67; 53','%','US-ONET'),
('eu-eaa','European Union, accessibility act: common rules for products and services most important to persons with disabilities, among them online trade, banking services, e-books and transport services','text','rule','EU-EAA'),
('w3c','Web Content Accessibility Guidelines 2.2: guidelines; principles (perceivable, operable, understandable, robust); levels A, AA and AAA','13; 4; 3','number','W3C-WCAG'),
]
b=1392.67
from more11 import MORE; R_+=MORE.get('web-designer',[]); from pay11 import PAY; pay=PAY['web-designer']
career('web-designer','webdes','web-designer (prefix `webdes`), Book 13 no. 9, written 2026-12-23',S,R_,pay)
