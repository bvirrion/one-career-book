import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Fashion designer','https://www.prospects.ac.uk/job-profiles/fashion-designer'),
'UK-NCS':('National Careers Service (England), job profile, Fashion designer','https://nationalcareers.service.gov.uk/job-profiles/fashion-designer'),
'US-ONET':('O*NET OnLine, summary report 27-1022.00, Fashion Designers','https://www.onetonline.org/link/summary/27-1022.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: designs by hand or computer, mood boards, ranges after a theme or season, briefs with buyers and merchandisers, sales and production, patterns and specifications, trade shows, fabrics and trims, existing designs changed for mass production, sample garments with fittings and changes, quality and dates, suppliers, fashion shows, trends','text','text','UK-PROSP'),
('uk-size','United Kingdom: in larger companies the designer designs and specialists cut patterns and sew samples; in small ones the designer does more of it all','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: design assistant; junior designer; designer; senior designer','18000--24000; 25000--30000; 30000--45000; 50000--60000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: regular extra hours, short dates before launches and shows; office or small studio, freelance from home','text','text','UK-PROSP'),
('uk-ncs','United Kingdom: beginner; experienced; hours a week','25000; 45000; 40--42','GBP a year; hours','UK-NCS'),
('uk-route','United Kingdom: usually a degree, foundation degree or HND; apprenticeships; without a degree a strong portfolio and much experience; internships essential; degree shows; work in a shop useful; a further degree not needed, but useful for menswear, footwear, durable fashion or management; competition intense, above all in womenswear and with famous names','text','text','UK-PROSP'),
('uk-emp','United Kingdom: high-street retailers, large brands with teams for mass production, design studios for couture and ready-to-wear; the top houses are a small market; London and the South East, North West, Scotland, Midlands','text','text','UK-PROSP'),
('uk-free','United Kingdom: freelance collections for several clients; an own label asks for experience, business sense, contacts and money','text','text','UK-PROSP'),
('uk-lead','United Kingdom: assistant, designer, after several years senior, head designer, creative director; slow at first; people change jobs often; also homeware and gifts','text','text','UK-PROSP'),
('uk-payd','United Kingdom: pay depends on the kind of fashion (ready-to-wear, haute couture, fast fashion), experience, place, type and size of the employer; freelance pay may be higher and less certain','text','text','UK-PROSP'),
('uk-port','United Kingdom: portfolio with mood boards, designs, technical drawings and finished pieces','text','text','UK-NCS'),
('uk-travel','United Kingdom: travel to suppliers, trade and fashion shows, at home or abroad; some work overseas','text','text','UK-PROSP'),
('uk-related','United Kingdom: related areas with experience, costume design, teaching and research, photography, styling, writing, production development, retail buying','text','text','UK-PROSP'),
('us-tasks','United States, tasks: rough and detailed drawings with colours, materials and construction, sample garments examined on and off models, patterns, sewing of trial pieces, materials, sample shows for sales people, target groups, tests for care labels, custom clothing, costumes','20','tasks','US-ONET'),
('us-cont','United States, share of fashion designers: e-mail every day 82; more than 40 hours a week 49; in deadlines once a week or more 48; talks in person every day 42; limited freedom of decision 40; highly competitive 34','82; 49; 48; 42; 40; 34','%','US-ONET'),
('pt-year','Portugal, calculation: level 6 of the agreement of Aveiro (artapay:pt-aveiro, 1351.02 a month) times 14','18914.28','EUR a year','PT-BTE23'),
]
from more11 import MORE; R_+=MORE.get('fashion-designer',[])
from pay12 import PAY12; pay=PAY12['fashion-designer']
career('fashion-designer','fashdes','fashion-designer (prefix `fashdes`), Book 13 no. 18, written 2026-12-23',S,R_,pay)
