import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, UX designer','https://www.prospects.ac.uk/job-profiles/ux-designer'),
'UK-GDD':('UK government, Government Digital and Data Profession Capability Framework, Interaction designer','https://ddat-capability-framework.service.gov.uk/role/interaction-designer'),
'UK-GDD-R':('UK government, Government Digital and Data Profession Capability Framework, User researcher','https://ddat-capability-framework.service.gov.uk/role/user-researcher'),
'US-ONET':('O*NET OnLine, summary report 15-1255.00, Web and Digital Interface Designers','https://www.onetonline.org/link/summary/15-1255.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: talks with clients about needs, sketches on paper and screen, personas, user journeys, site maps, wireframes and prototypes, designs for telephone, tablet and computer, workshops, research and usability tests with real people on the spot and at a distance, reports, new versions of old sites and applications','text','text','UK-PROSP'),
('uk-senior','United Kingdom, senior duties: standards and guidelines, research projects, guiding juniors, explaining the work to the rest of the organisation','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: graduate or junior; experienced, over; senior, about; senior in London, up to almost','29000--38000; 49000; 61000; 80000','GBP a year','UK-PROSP'),
('uk-free','United Kingdom, freelance, a day: junior; senior','210; 700','GBP a day','UK-PROSP'),
('uk-freew','United Kingdom: freelance posts are common and the day rates attractive, the work is unpredictable','text','text','UK-PROSP'),
('uk-hours','United Kingdom: 37 to 39 hours, Monday to Friday, evenings and some weekends for events and deadlines; office or remote; visits to users','37--39','hours a week','UK-PROSP'),
('uk-route','United Kingdom: usually a degree (computing, digital or graphic design, digital marketing, human-computer interaction, media technology, product design, web design); less important for the self-taught with code and design programs; work experience vital in a competitive field; portfolio with sketches and prototypes; short courses, a master in human-computer interaction, a degree apprenticeship','text','text','UK-PROSP'),
('uk-courses','United Kingdom: research before a course is advised, to see that it fits the aims','text','text','UK-PROSP'),
('uk-tools','United Kingdom: designers keep up with new techniques and tools, generative artificial intelligence among them','text','text','UK-PROSP'),
('uk-abroad','United Kingdom: a worldwide career with opportunities to work overseas; readiness to move helps','text','text','UK-PROSP'),
('pt-year','Portugal, calculation: pay position of a new graduate in the public service (scipay:pt-ts, 1499.15) times 14','20988.10','EUR a year','DGAEP-SRAP'),
('uk-emp','United Kingdom: all sectors, private companies, central and local government, charities, digital and software agencies','text','text','UK-PROSP'),
('uk-lead','United Kingdom: start as junior, trainee, information architect or researcher; full UX designer within two years; after about five years senior or head; content strategist, creative director, UX manager; consultant','2; 5','years','UK-PROSP'),
('uk-gdd','United Kingdom, interaction designers in government: works out the best way to let users interact with services, in the overall flow and in single elements; six levels, from associate to head','6','levels','UK-GDD'),
('uk-gdd-j','United Kingdom, government: junior level is a graduate or a person with some relevant experience; the interaction designer develops designs based on evidence of what users need; the senior works with little support and guides others','text','text','UK-GDD'),
('uk-gdd-a','United Kingdom, government: designers explain the different access needs of users, and put their ideas as hypotheses to be tested','text','text','UK-GDD'),
('us-tasks','United States, tasks: research with users, analysis of their feedback, new visual concepts, storyboards, site maps and templates, tests on browsers and devices, style guide, work with developers, manuals and reports','20','tasks','US-ONET'),
('us-cont','United States, share of web and digital interface designers: e-mail every day 93; work in a group extremely important 81; sitting almost all the time 69; leading or coordinating others very important 52; time pressure every day 53','93; 81; 69; 52; 53','%','US-ONET'),
]
from more11 import MORE; R_+=MORE.get('ux-and-ui-designer',[]); from pay11 import PAY; pay=PAY['ux-and-ui-designer']
career('ux-and-ui-designer','uxdes','ux-and-ui-designer (prefix `uxdes`), Book 13 no. 10, written 2026-12-23',S,R_,pay)
