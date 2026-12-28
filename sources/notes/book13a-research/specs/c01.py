import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Interior and spatial designer','https://www.prospects.ac.uk/job-profiles/interior-and-spatial-designer'),
'UK-NCS':('National Careers Service, job profile, interior designer','https://nationalcareers.service.gov.uk/job-profiles/interior-designer'),
'US-ONET':('O*NET OnLine, summary report 27-1025.00, Interior Designers (updated 2026)','https://www.onetonline.org/link/summary/27-1025.00'),
'US-CIDQ-P':('Council for Interior Design Qualification, NCIDQ exam eligibility pathways','https://www.cidq.org/paths'),
'US-CIDQ-A':('Council for Interior Design Qualification, About the exams, pass rates','https://www.cidq.org/?p=429'),
'FR-RNCP37648':("France compétences, RNCP 37648, Architecte d'intérieur - designer",'https://www.francecompetences.fr/recherche/rncp/37648/'),
'FR-RNCP42978':("France compétences, RNCP 42978, interior architecture title",'https://www.francecompetences.fr/recherche/rncp/42978/'),
'BR-L13369':('Câmara dos Deputados, Lei 13.369 of 12 December 2016, designer de interiores e ambientes','https://www2.camara.leg.br/legin/fed/lei/2016/lei-13369-12-dezembro-2016-784016-publicacaooriginal-151539-pl.html'),
'MW-ID-UMP':('see study-minimum-wage','see study-minimum-wage'),
}
del S['MW-ID-UMP']
R_=[
('uk-tasks','United Kingdom, duties: discuss the brief, feasibility studies and site surveys, mood boards, 2D and 3D plans and models, budgets and fees, samples of furniture and finishes, supervise trades on site, walk-through at the end','text','text','UK-PROSP'),
('uk-types','United Kingdom, specialisms: offices, healthcare, hotels and leisure, kitchens and bathrooms, yachts and cruise liners, private jets, homes, shops, schools, transport','13','fields','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; midweight; senior and manager','23000--34000; 34000--48000; 48000--85000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: regular extra hours, evening and weekend work to be expected; part-time work possible, self-employment common, work in studios or from home','text','text','UK-PROSP'),
('uk-route','United Kingdom: degree, foundation degree or HND in interior design, interior architecture or spatial design preferred; entry without one possible with experience; drawing, CAD and model-making','text','text','UK-PROSP'),
('uk-comp','United Kingdom: strong competition, selection by portfolio; few graduates are offered work from their degree show','text','text','UK-PROSP'),
('uk-emp','United Kingdom: architects, design consultancies, firms with a design department, councils, retailers, theatre and film; business of one\'s own seldom without experience','text','text','UK-PROSP'),
('uk-lead','United Kingdom: five to ten years before a senior role; then a specialism','5--10','years','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: 23000 to 45000 GBP a year; 37 to 42 hours a week, evenings and weekends; degree with 2 to 3 A levels, college course, or apprenticeship as furniture design technician','37--42','hours a week','UK-NCS'),
('uk-ncs-next','United Kingdom, neighbouring fields named by the state careers service: set design, visual merchandising, exhibition design, lighting design, furniture design','5','fields','UK-NCS'),
('us-tasks','United States, tasks: plans that are safe and usable with a disability, construction documents by computer, safety codes, budget, shop drawings, inspection of the works, purchase of furnishings, sustainable materials','16','tasks','US-ONET'),
('us-cont','United States, share of designers: e-mail every day 96; telephone every day 88; indoors every day 78; more than 40 hours a week 52; highly competitive 42; sitting more than half of the time 60; time pressure at least weekly 44','96; 88; 78; 52; 42; 60; 44','%','US-ONET'),
('us-ncidq','United States, the NCIDQ exam of interior designers: three sections, at least 60 credit hours of interior design education, supervised work experience; all three within 10 exam sessions','3; 60; 10','sections; credit hours; sessions','US-CIDQ-P'),
('us-pass','United States, NCIDQ pass rates in autumn 2026: fundamentals 53; professional 73; practice section 74','53; 73; 74','%','US-CIDQ-A'),
('fr-tasks',"France, the architecte d'intérieur designer: brief, survey with measures and photographs, sketches, plans and sections, 2D and 3D, cost estimate, site meetings, custom furniture",'text','text','FR-RNCP37648'),
('fr-title','France: a private title registered at level 7 (master level); the holder may also run a firm, with insurance and recruitment among the skills','7','level','FR-RNCP37648'),
('fr-permit','France, title of interior architecture: prepares the building declaration or permit and the safety file, calls for tenders, runs the site and receives the works','text','text','FR-RNCP42978'),
('br-law','Brazil: the profession of interior designer is recognised by law since 2016; the article that would have reserved it to certain graduates was vetoed; tasks that the law gives to other professions stay with them','2016','year','BR-L13369'),
('sa-year','Saudi Arabia, calculation: average monthly packages of the Riyadh guide (artapay:sa-besp-int) times 12: interior designer with some experience; senior','228000; 396000','SAR a year','BESPOKE-RUH'),
('uk-payf','United Kingdom: pay varies with the place, the sector, the size of the employer, the project and the reputation; prestige projects can bring high earnings','text','text','UK-PROSP'),
('uk-ncs-crit','United Kingdom: ability to accept criticism and to work well under pressure','text','text','UK-NCS'),
('us-boat','United States: some plan the inside of boats, planes, buses and trains','text','text','US-ONET'),
]
A='artapay:'
from more11 import MORE; R_+=MORE.get('interior-designer',[]); from pay11 import PAY; pay=PAY['interior-designer']
career('interior-designer','intedes','interior-designer (prefix `intedes`), Book 13 no. 1, written 2026-12-23\n\nShared rows: artapay, artasch (study-13a-*). larioja.org opened for one PDF; the CFAI and BNI home pages hold no figure.',S,R_,pay)
