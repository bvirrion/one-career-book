import sys; sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book12b/scripts')
from mk import *
c=C('ux-researcher','uxres','UX researcher',26,'Shared pay rows: `study-sciences-pay.md` (scipay), `study-13b-pay.md` (artapay), `study-13b-schools.md` (artasch), `ux-and-ui-designer.md` (uxdes, Book 13), `software-developer.md` (dev, Book 7), `study-12b-schools.md` (humbsch), `social-researcher.md` (socires).')
c.src(('UK-GDD-UR','Government Digital and Data Profession Capability Framework, User researcher','https://ddat-capability-framework.service.gov.uk/role/user-researcher'),
('UK-GDS-UR','Government Digital Service, User Researcher, GOV.UK, 2026 (Manchester Digital)','https://www.manchesterdigital.com/job/cabinet-office/user-researcher-17'),
('NL-DUO-UX','DUO, UX onderzoeker, Groningen, July 2026 (Magnet.me)','https://magnet.me/nl-NL/vacature/1060890/ux-onderzoeker'),
('NL-POL-UX','Politie Nederland, UX-researcher, Programma Vernieuwend Registreren, 2026 (Magnet.me)','https://magnet.me/nl-NL/vacature/1051808/ux-researcher---programma-vernieuwend-registreren'),
('NL-NEDAP','Nedap, UX Researcher, Groenlo, 2026 (Magnet.me)','https://magnet.me/nl-NL/vacature/1010660/ux-researcher'),
('US-PA-UX','Commonwealth of Pennsylvania, Senior User Experience Researcher, 2026 (DiversityJobs)','https://diversityjobs.com/career/16906260/Senior-User-Experience-Researcher-Information-Technology-Executive-1-Pennsylvania-Harrisburg'),
('UI-SAL26','User Interviews, UX salary report, salaries of 2023 to 2025','https://www.userinterviews.com/ux-salary-report'),
('FR-LICORNE','Licorne Society, fiche métier UX researcher','https://www.licornesociety.com/metiers-startup/ux-researcher'),
('SA-UXLABS','UXLabs, UX researcher, Riyadh, one-year project','https://uxlabs.factorialhr.com/job_posting/ux-researcher-saudi-national-riyadh-based-1-year-project-269310'),
('SA-BUPA','Bupa Arabia, Tamheer UX researcher','https://careers.bupa.com.sa/en/saudi-arabia/jobs/tamheer-ux-researcher-1100083387/'),
('ES-CONS25','BOE-A-2025-7766, XIX agreement for consultancies, information technology and market and public opinion studies','https://www.boe.es/boe/dias/2025/04/16/pdfs/BOE-A-2025-7766.pdf'),
('US-ONET-WEB','O*NET OnLine, 15-1255.00 Web and Digital Interface Designers','https://www.onetonline.org/link/details/15-1255.00'))
r=c.row
r('uk-role','United Kingdom, government: user researchers plan, design and carry out research with the users of a service, so that policy, content and interaction design work for them; six levels from associate to head','6','levels','UK-GDD-UR')
r('uk-lev','United Kingdom, government: associate is a trainee who needs guidance; the junior sits in a team of several professions and uses basic methods; the user researcher works independently; the senior plans and leads research in larger teams and on complex services; then lead and head','list','text','UK-GDD-UR')
r('uk-incl','United Kingdom, government: research includes many kinds of users, so that services can be used by everyone; research must fit into the agile workflow of the team; explains decisions to stakeholders with evidence and speaks up for the user','list','text','UK-GDD-UR')
r('uk-gds','GOV.UK 2026, two user researchers: whole studies from the plan and the choice of participants to the report; work with product managers, designers and developers; 42,893 to 45,653 outside London, base of the grade 42,382','42893; 45653; 42382','GBP a year','UK-GDS-UR')
r('uk-gdssel','The same: video interview of 75 minutes with a panel, then a practical research exercise of 120 minutes by video; possibly a telephone interview before; office 40 to 60 % of the time','75; 120; 40--60','minutes; %','UK-GDS-UR')
r('nl-duo','Netherlands, education agency DUO 2026: studies with students and schools: interviews, focus groups, card sorting, journeys of a customer, tests of prototypes on the spot in a school, search for participants; tests of first versions for ease of use, guidance for teams that run user tests; new laws and what people can cope with; difficult stakeholders are named as part of the job; 4,132 to 6,275 a month and 16.5 % personal budget','4132; 6275; 16.5','EUR a month; %','NL-DUO-UX')
r('nl-duoreq','DUO: finished degree of a professional or research university such as psychology or behavioural science; experience in setting up UX research alone and in leading group sessions','list','text','NL-DUO-UX')
r('nl-pol','Dutch police 2026: research on an application for reports by officers that replaces 12 old systems: research plans, interviews, observation, card sorting, questionnaires, user data and A/B tests, usability tests with eye tracking, advice to management and teams, asked and unasked; often on location; more than 65 UX staff; 3,661 to 5,767 a month, personal budget 17.86 %','12; 65; 3661; 5767; 17.86','systems; people; EUR a month; %','NL-POL-UX')
r('nl-polreq','Dutch police: professional bachelor in psychology, human-computer interaction, industrial design, communication and multimedia design or the like; preferably five years as a UX researcher','5','years','NL-POL-UX')
r('nl-nedap','Netherlands, Nedap, software for care homes: usability tests and interviews on how users move between applications, roles and devices; user flows; with two designers and a lead; several years of experience; 32 to 38 hours; 4,000 to 5,100 a month with a thirteenth month','4000; 5100; 32--38','EUR a month; hours','NL-NEDAP')
r('us-pa','State of Pennsylvania 2026, senior UX researcher in the office of digital experience: interviews, usability tests, field studies; reports, journey maps, service blueprints; workshops with agencies; home office inside the state; 8.30 to 16.30; 88,235 to 134,162 a year','88235; 134162','USD a year','US-PA-UX')
r('us-pareq','Pennsylvania: bachelor\'s degree and six years of professional experience in information technology, or ten years without a degree','6; 10','years','US-PA-UX')
r('sv-n','Survey of salaries 2023 to 2025 by a firm for the recruitment of test persons with a pay website: nearly 20,000 UX staff, 3,760 of them researchers, 2,062 researchers in the United States, two thirds of whom earn over 100,000 USD; design and research are paid alike','20000; 3760; 2062','people','UI-SAL26')
r('sv-eu','The same survey, median a year, under 7 years of experience; 7 years or more and managers: France 49,000; 69,000; Netherlands 54,000; 84,000; Spain 39,000; 56,000; United Kingdom, all, 66,000 GBP','49000; 69000; 54000; 84000; 39000; 56000; 66000','EUR a year; GBP a year','UI-SAL26')
r('sv-br','The same survey, Brazil, median a year: under 7 years 97,000; 7 years or more and managers 167,000; India, all, 2,133,000 INR (1,520 people)','97000; 167000; 2133000','BRL a year; INR a year','UI-SAL26')
r('sv-free','The same survey, freelance researchers and designers, median a year: United States 125,000; elsewhere 39,000','125000; 39000','USD a year','UI-SAL26')
r('fr-guide','France, recruitment firm for start-ups, UX researcher, fixed pay a year, regions to Paris: up to 2 years 34,000 to 45,000; 2 to 5 years 41,000 to 58,000; senior and lead 51,000 to 75,000','34000; 45000; 41000; 58000; 51000; 75000','EUR a year','FR-LICORNE')
r('fr-task','France, the same: turns a question of the product team into a study with the right method and sample; interviews and tests, surveys, web analytics, A/B tests; personas and journeys; findings for designers and product managers; in small teams the designer or product manager does this work, a post of its own exists in mature teams','list','text','FR-LICORNE')
r('fr-route','France, the same: human and social sciences (psychology, sociology, ergonomics, cognitive science) or a master\'s in UX design; what makes the difference is a portfolio of whole studies; moves: lead, head of research, product designer, product manager','list','text','FR-LICORNE')
r('sa-lab','Saudi Arabia, research firm in Riyadh: one-year project for a Saudi national: scripts, interviews, usability tests, focus groups, card sorting, accessibility checks, choice of participants, personas; at least two years of experience, fluent Arabic; present for the sessions','2; 1','years','SA-UXLABS')
r('sa-bupa','Saudi Arabia, health insurer Bupa in Jeddah, place for a beginner under the Tamheer training scheme: helps senior researchers to plan studies and find participants, notes problems in tests; portfolio or student projects','list','text','SA-BUPA')
r('es-conv','Spain, agreement for consultancies, area 4 consulting, 2026, a year: group C3 24,409.33; C2 27,076.93; C1 28,970.97; B2 29,949.83','24409.33; 27076.93; 28970.97; 29949.83','EUR a year','ES-CONS25')
r('us-onet','United States, web and digital interface designers: user research to find what a design needs, analysis of the feedback of users, tests of websites, work with developers','list','text','US-ONET-WEB')
c.cell('fr','0',34000,45000,period='year',kind='G',ids='uxres:fr-guide',note='Guide of a recruitment firm for start-ups, from the regions to Paris, fixed pay.')
c.cell('fr','2-3',41000,58000,period='year',kind='G',ids='uxres:fr-guide')
c.cell('fr','5',41000,58000,period='year',kind='G',ids='uxres:fr-guide')
c.cell('fr','10',51000,75000,period='year',kind='G',ids='uxres:fr-guide')
c.scale('nl',[3661,4132,(4818.39,5171.91),(5767,6275)],'12','S','uxres:nl-pol uxres:nl-duo scipay:nl-rijk','Scales of the police and of the state agency DUO, bottom to top; personal budget of 16.5 to 17.9 per cent on top.')
c.cell('es','0',24409.33,period='year',kind='A',ids='uxres:es-conv',note='Agreement for consultancies, then the medians of a survey of UX staff below and above seven years of experience.')
c.cell('es','2-3',39000,period='year',year=2025,kind='R',ids='uxres:sv-eu')
c.cell('es','5',39000,period='year',year=2025,kind='R',ids='uxres:sv-eu')
c.cell('es','10',56000,period='year',year=2025,kind='R',ids='uxres:sv-eu')
c.scale('pt',[1499.15,1499.15,1499.15,1762.31],'14','E','scipay:pt-ts','Degree career of the public service.','first and second positions of the degree career assumed',src='DGAEP-SRAP')
c.cell('br','0',2500,period='month',per=13,ids='artapay:br-cg-prod',src='BR-CAGED',note='Wages at hiring of product designers, then the medians of a survey of UX staff.',method='lowest quarter of the wages at hiring of product designers')
c.cell('br','2-3',97000,period='year',year=2025,kind='R',ids='uxres:sv-br')
c.cell('br','5',97000,period='year',year=2025,kind='R',ids='uxres:sv-br')
c.cell('br','10',167000,period='year',year=2025,kind='R',ids='uxres:sv-br')
c.scale('in',[44900,(47600,49000),52000,60400],'12','E','scipay:in-l7','Level 7 of the central pay matrix, one step a year.','level 7 of the central matrix assumed',src='IN-7CPC-RULES')
c.cell('id','0',5729876,7500000,period='month',per=12,ids='artapay:id-kk-ux minw:id-ump',src='ID-KK',note='Guide of an HR software firm for UI and UX designers, whose tasks include research.',method='first band of the guide, raised to the legal minimum of Jakarta')
c.cell('id','2-3',7500000,9000000,period='month',per=12,ids='artapay:id-kk-ux',src='ID-KK',method='between the first and the second band of the guide')
c.cell('id','5',9000000,15000000,period='month',per=12,kind='G',ids='artapay:id-kk-ux')
c.cell('id','10',16000000,30000000,period='month',per=12,kind='G',ids='artapay:id-kk-ux')
c.scale('sa',[(9600,14400),(9600,14400),(14400,22400),(19120,29760)],'12','E','dev:sa-g-0 dev:sa-g-5 dev:sa-est-10 artapay:id-kk-ux artapay:id-kk-fe','Placements of a technology staffing firm, software developers, times 0.8.','pay of software developers times 0.8, the ratio of UX to front-end staff in the Indonesian guide',src='ID-KK')
c.cell('us','0',53750,period='year',year=2025,ids='artapay:us-lw-web',src='US-LW-WEB',note='Official survey of web and digital interface designers; after ten years a post of the State of Pennsylvania.',method='lowest tenth of all ages')
c.cell('us','2-3',73290,period='year',year=2025,ids='artapay:us-lw-web',src='US-LW-WEB',method='lowest quarter of all ages')
c.cell('us','5',104000,period='year',year=2025,ids='artapay:us-lw-web',src='US-LW-WEB',method='median of all ages')
c.cell('us','10',88235,134162,period='year',kind='S',ids='uxres:us-pa uxres:us-pareq')
c.cell('uk','0',29000,38000,period='year',kind='G',ids='uxdes:uk-pay',note='Guide of the university careers service for UX staff; from two years on the pay of GOV.UK.')
c.cell('uk','2-3',42893,45653,period='year',kind='S',ids='uxres:uk-gds')
c.cell('uk','5',45653,period='year',kind='S',ids='uxres:uk-gds')
c.cell('uk','10',61000,period='year',kind='G',ids='uxdes:uk-pay')
c.write()
