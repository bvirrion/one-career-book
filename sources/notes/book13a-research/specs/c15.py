import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-NCS':('National Careers Service, job profile, computer games developer','https://nationalcareers.service.gov.uk/job-profiles/computer-games-developer'),
'UK-PROSP':('Prospects (Jisc), job profile, Game designer','https://www.prospects.ac.uk/job-profiles/game-designer'),
'US-ONET':('O*NET OnLine, summary report 15-1255.01, Video Game Designers','https://www.onetonline.org/link/summary/15-1255.01'),
}
R_=[
('uk-tasks','United Kingdom, duties: setting, rules, story, props, modes of play; concept document to convince the team; market research on the players; scripts and storyboards; playable prototype with developers and artists; changes to the specification; training of testers; experience of the player','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior or intern; with experience; senior, over; tester, average; level designer, up to','18000--32000; 41000--47000; 50000; 25000; 37000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: 30 to 40 hours a week, often much more; weekends and evenings when the deadline comes (crunch time); studio, in teams of developers, artists and technicians','30--40','hours a week','UK-PROSP'),
('uk-route','United Kingdom: a degree is not needed, but most people in the industry are graduates; game courses, science, technology, also arts and humanities; online portfolio of finished projects; higher apprenticeship; fierce competition for posts and internships','text','text','UK-PROSP'),
('uk-own','United Kingdom: the best experience is to design an own game with storyboard, prototype and demonstration that an employer can try; game jams of one or two days','1--2','days','UK-PROSP'),
('uk-code','United Kingdom: programming languages and scripting for game engines are useful; writing and speaking to put ideas across; problem-solving with mathematics and analysis','text','text','UK-PROSP'),
('uk-lead','United Kingdom: start as tester (graduate or intern), then level or game designer, senior and lead after several years; the lead post is more management than creation; consultant, lecturer, own studio; self-employment rare','text','text','UK-PROSP'),
('uk-emp','United Kingdom: most employers are small independent studios, some are multinational; games also for health, fitness and education','text','text','UK-PROSP'),
('uk-payd','United Kingdom: pay depends on skills and experience, size of the company, type of game and place','text','text','UK-PROSP'),
('esprog','Spain 2025, staff of game studios: programmers; without formal training','24; 3','%','ES-DEV-25'),
('uk-spec','United Kingdom: internships are advertised occasionally and applications are fierce; most employers welcome applications on the off chance','text','text','UK-PROSP'),
('us-tasks','United States, tasks: balance of the game, missions, puzzles, story lines and characters, documents with flow charts and sample menus, prototypes, reviews, play tests, game text and dialogue, study of rival games, films and music','20','tasks','US-ONET'),
('us-cont','United States, share of video game designers: more than 40 hours a week 100; sitting almost all the time 84; work in a group extremely important 80; talks in person every day 70; extremely competitive 60','100; 84; 80; 70; 60','%','US-ONET'),
('fr-tasks','France, reference book of the industry, game designer: rules and mechanics, design document, camera and controls, difficulty and learning curves, balance by setting the values of the elements, tests, coordination of the teams; engines, languages, ergonomics; from level design or testing, on to lead designer or producer; neighbouring posts of narrative designer and economic game designer','text','text','FR-SNJV-24'),
]
from more11 import MORE; R_+=MORE.get('game-designer',[])
from pay12 import PAY12; pay=PAY12['game-designer']
career('game-designer','gamedes','game-designer (prefix `gamedes`), Book 13 no. 15, written 2026-12-23',S,R_,pay)
