import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Game artist','https://www.prospects.ac.uk/job-profiles/game-artist'),
'US-ONET':('O*NET OnLine, summary report 27-1014.00, Special Effects Artists and Animators','https://www.onetonline.org/link/summary/27-1014.00'),
}
R_=[
('uk-tasks','United Kingdom, duties: textures, characters, environments and objects in the agreed style of the game, work with other artists, designers, developers, animators and testers, changes after comments of the lead artist, progress reports, deadlines','text','text','UK-PROSP'),
('uk-types','United Kingdom, titles: 3D artist, environment artist, character artist, texture artist, lighting artist; 2D artists are sometimes called concept artists','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: start; experienced and senior; lead artist, or more','22000--30000; 35000--50000; 50000--70000','GBP a year','UK-PROSP'),
('uk-payd','United Kingdom: pay depends on type, size and place of the company, speciality and type of game; some firms share profits or pay bonuses','text','text','UK-PROSP'),
('uk-hours','United Kingdom: 35 to 40 hours a week, mornings, evenings and weekends when a deadline is near; long periods at the computer; mostly full-time employment, some fixed-term contracts, freelance with experience','35--40','hours a week','UK-PROSP'),
('uk-route','United Kingdom: no degree is needed, experience and portfolio decide, but many have a degree in games art, animation or similar; strong competition for first posts; competitions and game jams; entry also as a tester','text','text','UK-PROSP'),
('uk-lead','United Kingdom: junior or intern, game artist, senior after three to six years, lead after at least five years, later art director; freelance, own studio, game design, virtual reality, other media','3--6; 5','years','UK-PROSP'),
('uk-emp','United Kingdom: most companies are very small independent studios, some employ hundreds; games are also used outside entertainment; large industries in China, India, Germany, Japan and the United States','text','text','UK-PROSP'),
('uk-women','United Kingdom: women and ethnic minorities are under-represented','text','text','UK-PROSP'),
('uk-learn','United Kingdom: training on the job by colleagues; the field moves fast','text','text','UK-PROSP'),
('uk-jam','United Kingdom: game jams bring artists and developers together to make a game in a short time; competitions for graduates; placements and internships, mostly in larger companies','text','text','UK-PROSP'),
('uk-hidden','United Kingdom: posts, above all first ones, are not always advertised','text','text','UK-PROSP'),
('fr-range','France, survey of the game industry: pay given as an order of size, gross pay without variable parts; 70 % of the answers lie between the lower and the upper mark','70','%','FR-SNJV-24'),
('fr-tasks','France, reference book of the industry, 3D artist: scenes, objects and characters in line with the art direction and the limits of the engine; research, study of memory and platform, materials and textures, real-time light, export, reports; anatomy, architecture and history of art as base','text','text','FR-SNJV-24'),
('us-cont','United States, share of effects artists and animators, game artists among them: talks in person every day 73; exactness extremely important 72; sitting almost all the time 69; more than 40 hours a week 60','73; 72; 69; 60','%','US-ONET'),
]
from more11 import MORE; R_+=MORE.get('game-artist',[])
from pay12 import PAY12; pay=PAY12['game-artist']
career('game-artist','gameart','game-artist (prefix `gameart`), Book 13 no. 14, written 2026-12-23',S,R_,pay)
