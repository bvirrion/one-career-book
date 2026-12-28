import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, VFX artist','https://www.prospects.ac.uk/job-profiles/vfx-artist'),
'UK-SE902':('Skills England, apprenticeship standard ST0902, VFX artist or technical director, level 6','https://skillsengland.education.gov.uk/apprenticeships/st0902-v1-0'),
'UK-ANIM':('Prospects (Jisc), job profile, Animator','https://www.prospects.ac.uk/job-profiles/animator'),
'UK-NCSA':('National Careers Service, job profile, animator','https://nationalcareers.service.gov.uk/job-profiles/animator'),
'US-ONET':('O*NET OnLine, summary report 27-1014.00, Special Effects Artists and Animators','https://www.onetonline.org/link/summary/27-1014.00'),
}
R_=[
('uk-pay','United Kingdom, guide of the careers service of the universities: start; median; senior, or more','20000--25000; 47000; 75000','GBP a year','UK-PROSP'),
('uk-what','United Kingdom, visual effects: any imagery created, altered or enhanced for moving media; live-action film and computer pictures are joined into images that look real but would be dangerous, costly or impossible to film; clients in film (the largest part), television, advertising, games; companies of every size','text','text','UK-SE902'),
('uk-who','United Kingdom: typically a combination of an artist and a programmer; needs science, technology, engineering, art and mathematics, computer skills and coding','text','text','UK-SE902'),
('uk-spec','United Kingdom, four specialities: simulation (crowds, hair, cloth, muscle, rain, fire, explosions, dust, magic); rigging (skeletons and controls of figures); lighting, shading and look; environments (models, painted backgrounds, textures, light)','4','options','UK-SE902'),
('uk-proc','United Kingdom, processes: sculpting, simulation, rendering, painting, compositing','text','text','UK-SE902'),
('uk-daily','United Kingdom: daily showing of the work and answers to the comments; work with animators, lead, supervisor, production and clients; estimates of time and tracking of progress; technical problems solved, tools written for the other artists','text','text','UK-SE902'),
('uk-hours','United Kingdom: may include work out of hours or irregular patterns on international projects','text','text','UK-SE902'),
('uk-paused','United Kingdom: starts on this apprenticeship are paused because no organisation offers the final assessment','text','rule','UK-SE902'),
('uk-learn','United Kingdom: continuous self-learning to keep up with technical change','text','text','UK-SE902'),
('uk-reel','United Kingdom, animation and effects: highly competitive; a short film of the best work is essential, many decisions fall within the first minute; start as runner or junior','1','minute','UK-ANIM'),
('uk-deg','United Kingdom: degrees in visual effects, animation, games; college courses in games, animation and effects; apprenticeships as junior effects artist (level 4)','4','level','UK-NCSA'),
('uk-world','United Kingdom, animation: world-wide trade; the United States are home to major animation and effects studios; many people look for work abroad','text','text','UK-ANIM'),
('estfx','France, Lycée Estienne, DN MADE animation, 3D animated film: programs for 3D and special effects are a strong base of the course','text','text','PS-ANIM-EST'),
('us-tasks','United States, tasks: light, colour, texture, shadow and transparency make objects seem real; optical scanning of real objects; models that simulate behaviour; storyboards; tight deadlines','13','tasks','US-ONET'),
('us-cont','United States, share of effects artists and animators: talks in person every day 73; exactness extremely important 72; sitting almost all the time 69; more than 40 hours a week 60','73; 72; 69; 60','%','US-ONET'),
('fr-year','France, calculation: monthly minimum (artapay:fr-an-vfx) times 12: assistant; confirmed; chief; director','22852.32; 31081.20; 35104.20; 37966.68','EUR a year','FR-ANIM-21'),
('us-year','United States, calculation: union scale of Los Angeles for a computer animator and modeller, class 1 (artapay:us-tag-cgi, 2597.60 a week) times 52','135075.20','USD a year','US-TAG839'),
]
from more11 import MORE; R_+=MORE.get('visual-effects-artist',[])
from pay12 import PAY12; pay=PAY12['visual-effects-artist']
career('visual-effects-artist','visuart','visual-effects-artist (prefix `visuart`), Book 13 no. 13, written 2026-12-23',S,R_,pay)
