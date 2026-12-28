import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'IN-DIC-MG':('Digital India Corporation, National e-Governance Division, notice for a video editor and motion graphics post','https://dic.gov.in/jobs/video-editor-motion-graphics/'),
'US-USU':('Utah State University, MA in Motion Design','https://artsci.usu.edu/art-design/areas-of-study/motion-design'),
'UK-RAV':('Ravensbourne University London, BA (Hons) Motion Graphics','https://www.ravensbourne.ac.uk/study/undergraduate/ba-hons-motion-graphics'),
'UK-PROSP':('Prospects (Jisc), job profile, Multimedia specialist','https://www.prospects.ac.uk/job-profiles/multimedia-specialist'),
'US-ONET':('O*NET OnLine, summary report 27-1014.00, Special Effects Artists and Animators','https://www.onetonline.org/link/summary/27-1014.00'),
}
R_=[
('uk-tasks','United Kingdom, multimedia specialists, whose tools include After Effects, Illustrator, Photoshop and Premiere: wishes of the client, proposal with dates and costs, drawings and sketches, work with writers, animators, film-makers and sound engineers, copyright cleared, finished work presented, files archived, web languages for some products, guidance and supervision of less experienced designers','text','text','UK-PROSP'),
('uk-pay','United Kingdom, multimedia specialists, guide of the careers service of the universities: start; with experience; senior, or more','21000--24000; 30000--35000; 40000--50000','GBP a year','UK-PROSP'),
('uk-payd','United Kingdom: pay depends on sector, employer, place, experience and contract; highest in London; freelance day rates may be higher','text','text','UK-PROSP'),
('uk-hours','United Kingdom: 9 to 5, sometimes evenings or weekends before deadlines; desk work, office, studio or home','text','text','UK-PROSP'),
('uk-route','United Kingdom: a degree or diploma, or a strong portfolio of experience; portfolio or show reel vital, own web site often expected; most training on the job, tools change fast; a further degree not needed','text','text','UK-PROSP'),
('uk-emp','United Kingdom: nearly all branches use multimedia: games and entertainment, education and training, engineering and manufacturing, government, companies in information technology','text','text','UK-PROSP'),
('uk-lead','United Kingdom: senior posts with supervision of others, consultant or fixed-term contracts, own company, work abroad','text','text','UK-PROSP'),
('uk-place','United Kingdom: paid or voluntary placements and projects build the portfolio; examples from courses, a placement or made at home','text','text','UK-PROSP'),
('us-tasks','United States, tasks of effects artists and animators: complex graphics and animation, objects made to look as if they moved, colour, light, texture and shadow, storyboards, briefings, scripts, plans and models, parts of moving images put together, sound joined with picture','14','tasks','US-ONET'),
('us-cont','United States, share of effects artists and animators, motion designers among them: talks in person every day 73; exactness extremely important 72; sitting almost all the time 69; more than 40 hours a week 60','73; 72; 69; 60','%','US-ONET'),
]
from more11 import MORE; R_+=MORE.get('motion-graphics-designer',[])
from pay12 import PAY12; pay=PAY12['motion-graphics-designer']
career('motion-graphics-designer','motides','motion-graphics-designer (prefix `motides`), Book 13 no. 21, written 2026-12-23',S,R_,pay)
