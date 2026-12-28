import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Lighting technician, broadcasting/film/video','https://www.prospects.ac.uk/job-profiles/lighting-technician-broadcasting-film-video'),
'US-BERK':('Berklee College of Music, Careers, Lighting Designer','https://www.berklee.edu/careers/roles/lighting-designer'),
'US-MNM':('My Next Move (U.S. Department of Labor), Lighting Technicians','https://www.mynextmove.org/profile/summary/27-4015.00'),
'US-TCU':('Texas Christian University, Architectural Lighting Design','https://finearts.tcu.edu/design/academics/architectural-lighting-design.php'),
'US-CLD':('CLD Commission, Certified Lighting Designer','https://cld.global/'),
'US-ONET-L':('O*NET OnLine, summary report 27-4015.00, Lighting Technicians','https://www.onetonline.org/link/summary/27-4015.00'),
'US-ONET':('O*NET OnLine, summary report 27-1027.00, Set and Exhibit Designers','https://www.onetonline.org/link/summary/27-1027.00'),
'FR-ENSATT':('ENSATT, Lyon, Concours 2027, parcours Conception lumière (PDF)','https://www.ensatt.fr/wp-content/uploads/2026/12/fiche-concours-lum-2027-v2.pdf'),
'FR-ENSATT-F':('ENSATT, Lyon, course page, Conception lumière','https://www.ensatt.fr/formation/conception-lumiere/'),
}
R_=[
('us-berk','United States, the job: light for theatre, ballet, opera, concerts, tours; supports the story, guides the eyes of the audience, sets the mood; works with the whole creative team; for a resident show finished on the opening night, on tour the programme is adapted at every new venue','text','text','US-BERK'),
('us-path','United States, usual path: stagehand or member of the lighting crew, then spotlight operator, electrician, console operator, programmer, crew chief, then own designs; most work freelance and jobs come by word of mouth','text','text','US-BERK'),
('us-fee','United States, fee per show: union rate on Broadway, from; to; other shows from; to','8500--16500; 100--5000','USD a show','US-BERK'),
('us-pay','United States, lighting technicians, pay a year: lowest tenth below; median; highest tenth above','42310; 68060; 130760','USD a year','US-MNM'),
('us-tech','United States, tasks: consults with the lighting director about what is needed; checks wiring for risk of fire or shock; fixtures, filters, consoles, rigging, scaffolding','text','text','US-MNM'),
('us-set','United States, set designers work with those in charge of light and sound so that the parts of a production fit','text','text','US-ONET'),
('us-tcu','United States, a university course in architectural lighting: daylight and artificial light for shops, theatre sets and buildings; an examination after six foundation courses decides who may take the major; graduates go to design, engineering and sales firms','6','courses','US-TCU'),
('us-cld','Certified Lighting Designer, architecture: at least three years as lead designer, written answers, portfolio, letters of attestation; no test and no course','3','years','US-CLD'),
('uk-tasks','United Kingdom, senior posts: visits to locations, meetings before the production, translation of the vision of the director of photography into light, budget, size of the crew, hire of equipment, risk assessment; focus at rehearsals, positions, colours, consoles','text','text','UK-PROSP'),
('uk-day','United Kingdom, day rates recommended by the trade union for lighting technicians in television drama, ten hours: band 1; band 4; feature films, shooting day','324.70; 368.11; 416.55','GBP a day','UK-PROSP'),
('uk-pay','United Kingdom, lighting technicians: apprentice or trainee about; experienced about','16000; 40000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: long and irregular hours, a television day of about 10 hours plus lunch, starting between 7 and 10; work on ladders, scaffolding and walkways; away from home, sometimes for months','10','hours a day','UK-PROSP'),
('uk-route','United Kingdom: no degree needed; lighting courses at drama schools, or an electrical qualification at level 3, or an apprenticeship as production technician; beginners also from hire firms, amateur theatre and student films','text','text','UK-PROSP'),
('uk-lead','United Kingdom: progress depends on reputation and word of mouth; moves to sound, special effects, production design, events, training others','text','text','UK-PROSP'),
('fr-lum','France, theatre school in Lyon (ENSATT), lighting design, competition of 2027: at most 6 places; three years, the first preparatory; baccalauréat and two years of higher study','6; 3; 2','places; years; years','FR-ENSATT'),
('fr-exam','France, the same competition: a paper sent in; multiple choice on technique and culture 45 minutes; analysis of a play 1 hour; analysis of pictures 1 hour; practical test, building states of light on a theme 3 hours, no special knowledge needed; interview about 20 minutes','45; 1; 1; 3; 20','minutes; hours; hours; hours; minutes','FR-ENSATT'),
('fr-job','France, the same school: the graduate designs the light of a show, supervises how it is set up and looks after it on the stage','text','text','FR-ENSATT-F'),
('nl-year','Netherlands, calculation: scale VI of the theatres (artbpay:nl-td), start and after ten years, times 12','36924; 50328','EUR a year','NL-TD-26'),
('es-year','Spain, calculation: director of photography or lighting designer in television (artbpay:es-av, artapay:es-aud-tv) times 12','25508.28','EUR a year','ES-AVT-26'),
]
from more11 import MORE; R_+=MORE.get('lighting-designer',[]); from pay11 import PAY; pay=PAY['lighting-designer']
career('lighting-designer','lighdes','lighting-designer (prefix `lighdes`), Book 13 no. 7, written 2026-12-23\n\nNot readable: screenskills.com (403), ucl.ac.uk (403), iald.org page (404), prospects.ac.uk/job-profiles/lighting-designer (404). Get Into Theatre has the job only as a blog post: not used.',S,R_,pay)
