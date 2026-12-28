import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'IN-MANUU':('Maulana Azad National Urdu University, Hyderabad, annexure with the job descriptions of animators and other media staff, November 2024 (PDF)','https://manuu.edu.in/sites/default/files/MoreNotifications/2024-11/Annexure-I14112024.pdf'),
'UK-PROSP':('Prospects (Jisc), job profile, Animator','https://www.prospects.ac.uk/job-profiles/animator'),
'UK-NCS':('National Careers Service, job profile, animator','https://nationalcareers.service.gov.uk/job-profiles/animator'),
'US-ONET':('O*NET OnLine, summary report 27-1014.00, Special Effects Artists and Animators','https://www.onetonline.org/link/summary/27-1014.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: talks with clients, storyboards, sketches in two dimensions, models, backgrounds, characters, materials such as clay, plaster and paint, timing of movements to sound, animation programs, frame-by-frame work, recording of dialogue, layers put together with editors, funding','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: entry; experienced; senior with over ten years, or more','18000--22000; 25000--35000; 40000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: around 40 hours a week, overtime and weekends before a deadline; informal places; long hours at a computer, teamwork and much work alone; experienced freelancers at home','40','hours a week','UK-PROSP'),
('uk-route','United Kingdom: open to all graduates; animation, art, design and similar degrees help; entry without higher education is unusual but not impossible; drawing counts as much as computer skills','text','text','UK-PROSP'),
('uk-reel','United Kingdom: highly competitive; a short film of the best work is essential, many decisions are made within the first minute; festivals and competitions','1','minute','UK-PROSP'),
('uk-lead','United Kingdom: start as studio runner or junior animator; in two dimensions inbetweener, then key frame artist; in three dimensions junior, senior, then design manager or art director','text','text','UK-PROSP'),
('uk-world','United Kingdom: known for stop-motion and children\'s films; a world-wide trade, with major studios in the United States and much two-dimensional work in East Asia; some move abroad for a speciality; versatility across puppets, modelling, drawing and digital work increases the options','text','text','UK-PROSP'),
('uk-markets','United Kingdom: television, advertising, film, games; independent film-makers with their own short films; teaching','text','text','UK-PROSP'),
('uk-learn','United Kingdom: mostly learning on the job, with short courses in drawing, modelling or programs','text','text','UK-PROSP'),
('uk-contact','United Kingdom: regular contact with production companies keeps a freelancer on their lists','text','text','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: pay variable, 35 to 40 hours; degree, college course, apprenticeship as junior animator, or a start as animation runner, then digital painter, assistant animator, animator','35--40','hours a week','UK-NCS'),
('uk-nday','United Kingdom, tasks: instructions from storyboard artist and director, characters and scenes by hand or program, motion capture for faces and movements, stop-motion with real models, layers combined','text','text','UK-NCS'),
('uk-next','United Kingdom: lead animator, animation director, freelance, own studio','text','text','UK-NCS'),
('us-tasks','United States, tasks: moving pictures in two and three dimensions, light, colour, shadow and transparency that make objects seem alive, storyboards, animated scenes under tight deadlines, models that simulate behaviour','13','tasks','US-ONET'),
('us-cont','United States, share of effects artists and animators: talks in person every day 73; exactness extremely important 72; sitting almost all the time 69; more than 40 hours a week 60','73; 72; 69; 60','%','US-ONET'),
('fr-est3d','France, Lycée Estienne, DN MADE animation, speciality 3D animated film: from the script to the finished film; characters, sets, moods and storyboard are first made by traditional means; the diploma rests on a film','3','years','PS-ANIM-EST'),
('fr-year','France, calculation: monthly minimum of the confirmed animator (artapay:fr-an-anima) times 12; of the chief animator times 12','29684.28; 35104.20','EUR a year','FR-ANIM-21'),
('us-year','United States, calculation: union scale of Los Angeles, journey animator (artapay:us-tag-anim, 2597.60 a week) times 52','135075.20','USD a year','US-TAG839'),
]
from more11 import MORE; R_+=MORE.get('animator',[])
from pay12 import PAY12; pay=PAY12['animator']
career('animator','animat','animator (prefix `animat`), Book 13 no. 12, written 2026-12-23',S,R_,pay)
