import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-NCS':('National Careers Service, job profile, advertising art director','https://nationalcareers.service.gov.uk/job-profiles/advertising-art-director'),
'UK-PROSP':('Prospects (Jisc), job profile, Advertising art director','https://www.prospects.ac.uk/job-profiles/advertising-art-director'),
'US-ONET':('O*NET OnLine, summary report 27-1011.00, Art Directors','https://www.onetonline.org/link/summary/27-1011.00'),
}
R_=[
('uk-npay','United Kingdom, state careers service: beginner; experienced','30000; 60000','GBP a year','UK-NCS'),
('uk-tasks','United Kingdom, duties: campaign from the beginning, ideas together with a copywriter, storyboards and rough sketches, target audience, meetings with creative director and account managers, orders to photographers, artists and film-makers, visits to locations, editing rooms, advice to new creatives','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; middleweight; senior, up to','25000--27000; 28000--45000; 70000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: 9 to 5 with evenings and weekends before deadlines and on location; busy periods can be very stressful; office, sometimes on location; relaxed dress','text','text','UK-PROSP'),
('uk-free','United Kingdom: freelance is more flexible and less secure, and suits those with a reputation and contacts','text','text','UK-PROSP'),
('uk-route','United Kingdom: open to all graduates, a degree in art, design, advertising or similar helps; portfolio with ideas essential, best made with a copywriter; agencies sometimes hire the pair; several placements before a first job; the first job may take long; student competitions','text','text','UK-PROSP'),
('uk-lead','United Kingdom: junior team on smaller campaigns, middleweight after about four years, less with prizes; senior, creative director; own agency, directing advertisements, television or film','4','years','UK-PROSP'),
('uk-emp','United Kingdom: mostly advertising agencies, some large companies with their own creative teams; the large agencies are in London and other big cities','text','text','UK-PROSP'),
('uk-compet','United Kingdom: advertising is a very competitive industry','text','text','UK-PROSP'),
('uk-abroad','United Kingdom: posts exist abroad as well; large agencies work world-wide','text','text','UK-PROSP'),
('us-tasks','United States, tasks: talks with clients on aims, budget and style; layout, type, photographs, film and sound chosen; approval of the work of others; photo and printing sessions; hiring, training and directing of staff; storyboards; trends; prices with printers','18','tasks','US-ONET'),
('us-cont','United States, share of art directors: talks in person every day 100; sitting almost all the time 89; work in a group extremely important 85; time pressure every day 76; more than 40 hours a week 62; a lot of freedom in decisions 53','100; 89; 85; 76; 62; 53','%','US-ONET'),
('fr-tasks','France, reference book of the game industry, art director: on top of the lead artist and the artists, answers for the look of the game; French pay data only for posts from five years of experience on','5','years','FR-SNJV-24'),
('us-year','United States, calculation: union scale of Los Angeles for an animation art director (artapay:us-tag-ad, 3015.20 a week) times 52','156790.40','USD a year','US-TAG839'),
('es-year','Spain, calculation: art director, television programmes (artbpay:es-av, 2437.45 a month) and cinema films (artbpay:es-cine, 4989.14) times 12','29249.40; 59869.68','EUR a year','ES-AUD-25'),
('fr-year','France, calculation: monthly minimum of an art director in animated film (artapay:fr-an-dir, 3227.63) times 12','38731.56','EUR a year','FR-ANIM-21'),
]
from more11 import MORE; R_+=MORE.get('art-director',[])
from pay12 import PAY12; pay=PAY12['art-director']
career('art-director','artdir','art-director (prefix `artdir`), Book 13 no. 16, written 2026-12-23',S,R_,pay)
