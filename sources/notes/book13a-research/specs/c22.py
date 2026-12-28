import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'US-ONET':('O*NET OnLine, summary report 27-1014.00, Special Effects Artists and Animators','https://www.onetonline.org/link/summary/27-1014.00'),
'UK-RAV-CA':('Ravensbourne University London, BA (Hons) Character Design and Concept Art','https://www.ravensbourne.ac.uk/study/undergraduate/ba-hons-character-design-concept-art'),
'US-ARTC':('ArtCenter College of Design, Pasadena, Entertainment Design, overview','https://www.artcenter.edu/academics/undergraduate-degrees/entertainment-design/overview.html'),
'UK-TEES':('Teesside University, BA (Hons) Concept Art','https://www.tees.ac.uk/undergraduate_courses/animation_concept_art_&_visual_effects/ba_(hons)_concept_art.cfm'),
'UK-PROSP':('Prospects (Jisc), job profile, Concept artist','https://www.prospects.ac.uk/job-profiles/concept-artist'),
}
R_=[
('uk-tasks','United Kingdom, duties: quick and detailed drawings and paintings of environments, characters, buildings, vehicles and props, thumbnails, wireframes, mood boards, 2D and 3D, ideas explained to client and team, changes after comments, research, specification sheets with sizes and details for others','text','text','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: beginner; experienced; senior','17000--20000; 25000--40000; 55000--75000','GBP a year','UK-PROSP'),
('uk-freepay','United Kingdom: average rate of freelance concept artists','14','GBP an hour','UK-PROSP'),
('uk-hours','United Kingdom: mostly full time, flexible hours or time off in return, paid overtime uncommon; studio or home, relaxed and sociable; London is a centre','text','text','UK-PROSP'),
('uk-press','United Kingdom: frequent and short deadlines, stressful; work is criticised; the artist does not always have a say in which idea is chosen','text','text','UK-PROSP'),
('uk-route','United Kingdom: no formal way in, a degree is not needed; the portfolio is the main thing for an employer; art degrees with digital training an advantage; competition fierce','text','text','UK-PROSP'),
('uk-start','United Kingdom: rare to start as a concept artist, though a trainee or apprenticeship post is possible; studio runner, art department assistant, junior in a design agency, promotion often within a year','1','year','UK-PROSP'),
('uk-emp','United Kingdom: mostly private companies, above all video games; also animation, film and television studios, creative and design agencies, app developers, advertising, publishing houses','text','text','UK-PROSP'),
('uk-free','United Kingdom: freelance work common, contracts of two weeks to three months; more freedom, less security; found by contacts, agencies and online','2; 3','weeks; months','UK-PROSP'),
('uk-lead','United Kingdom: lead, senior or principal posts after 7 to 10 years, with leadership, project management and mentoring; others stay at their level for better known projects or move to pre- or post-production','7--10','years','UK-PROSP'),
('uk-learn','United Kingdom: constant learning, because programs and expectations change; the self-employed look after their own training','text','text','UK-PROSP'),
('fr-tasks','France, reference book of the game industry, concept artist: figures, creatures, vehicles, architecture and places from a specification or from real things, colours that carry the mood of the game, retouched photographs, library of visual elements; light, composition, colour, materials, limits of the game','text','text','FR-SNJV-24'),
('fr-route','France, the same book: five years after the baccalauréat at an art school or a game school; steps: lead artist, art director','5','years','FR-SNJV-24'),
('fr-story','France, calculation: monthly minimum of a background artist and of a matte painter in animated film (artapay:fr-an-decor confirmed 2133.72; artapay:fr-an-matte 2601.43) times 12','25604.64; 31217.16','EUR a year','FR-ANIM-21'),
('us-year','United States, calculation: union scale of Los Angeles for a visual development artist, journey (artapay:us-tag-vis, 2597.60 a week) times 52','135075.20','USD a year','US-TAG839'),
]
from more11 import MORE; R_+=MORE.get('concept-artist',[])
from pay12 import PAY12; pay=PAY12['concept-artist']
career('concept-artist','concart','concept-artist (prefix `concart`), Book 13 no. 22, written 2026-12-23',S,R_,pay)
