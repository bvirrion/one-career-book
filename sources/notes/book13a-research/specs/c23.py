import sys; sys.path.insert(0,'../scripts'); from mk import *
from pay12 import *
S={
'FR-CIDJ':('CIDJ (Info Jeunes), fiche métier, Modeleur 3D','https://www.cidj.com/metiers/modeleur-3d'),
'US-RIT-3D':('Rochester Institute of Technology, 3D Digital Design BFA','https://www.rit.edu/study/3d-digital-design-bfa'),
'UK-RAV-GA':('Ravensbourne University London, BA (Hons) Games Art','https://www.ravensbourne.ac.uk/study/undergraduate/ba-hons-games-art'),
'UK-NCS-MM':('National Careers Service, job profile, model maker','https://nationalcareers.service.gov.uk/job-profiles/model-maker'),
'ES-TODOFP':('TodoFP, Ministerio de Educación, Formación Profesional y Deportes, Técnico Superior en Animaciones 3D, Juegos y Entornos Interactivos','https://www.todofp.es/que-estudiar/familias-profesionales/imagen-sonido/animaciones3d-juegos-entornos-interactivos.html'),
'US-ONET':('O*NET OnLine, summary report 27-1014.00, Special Effects Artists and Animators','https://www.onetonline.org/link/summary/27-1014.00'),
'UK-GAART':('Prospects (Jisc), job profile, Game artist','https://www.prospects.ac.uk/job-profiles/game-artist'),
}
R_=[
('fr-what','France, information service for young people, 3D modeller: makes models in three dimensions of figures, objects and scenery as digital sculptures; the work lies between the still pictures of graphic artists and computer programming; appearance and feasibility are checked first','text','text','FR-CIDJ'),
('fr-use','France, the same page: the files serve for computer images, animated films, augmented and immersive simulation, and for parts made by numerically controlled machines','text','text','FR-CIDJ'),
('fr-know','France, the same page: complex programs, and knowledge of the branch: anatomy, history of art, architecture, physics; constant watch over new techniques','text','text','FR-CIDJ'),
('fr-where','France, the same page, branches: aircraft and car industry, architecture, medical imaging, video games, luxury goods, sport and leisure; research and development departments, game studios, design agencies, industrial subcontractors','text','text','FR-CIDJ'),
('fr-voice','France, the same page, a modeller of a film school: works from a drawing, the concept; shapes in Maya or ZBrush; surfaces with Substance; a model must be able to move, take light and be computed without slowing the production; detail in animated film, a limit of polygons in games','text','text','FR-CIDJ'),
('fr-school','France, the same page, a film and game school: first year with drawing, sculpture in clay and photography before any 3D; then team projects for a film and a game','1','year','FR-CIDJ'),
('fr-study','France, the same page, studies: BTS in audiovisual work (two years); BUT in computing with digital images or a vocational degree (three years); school of design or game school (up to five years)','2; 3; 5','years','FR-CIDJ'),
('fr-start','France, the same page: gross pay of a beginner a month, from the legal minimum to','2000','EUR a month','FR-CIDJ'),
('fr-next','France, the same page: with further training in art a modeller can become a 3D animator','text','text','FR-CIDJ'),
('fr-steps','France, reference book of the game industry, 3D artist, job names modeller and texture artist: study of the engine and its memory; modelling of scenery, objects and figures; materials and textures laid on the surface by UV coordinates; several layers for colour, shine and relief; export of files; progress told to the superior','text','text','FR-SNJV-24'),
('fr-skill','France, the same book, qualities: rigour, tenacity, analysis, creative sense, teamwork; reading of architectural plans; anatomy of people and animals; basics of architecture and history of art; 3ds Max, Maya, Photoshop','text','text','FR-SNJV-24'),
('fr-path','France, the same book: two to five years after the baccalauréat; reports to the lead artist and the art director; next job lead artist','2--5','years','FR-SNJV-24'),
('us-prog','United States, Rochester Institute of Technology, bachelor in 3D digital design, two options: game arts, and 3D visualisation of places and objects for virtual spaces; software from the first day; motion, light, rendering, compositing; work with engineers, scientists and medical staff; portfolio and studio art required','2','options','US-RIT-3D'),
('us-jobs','United States, the same course, jobs of its field: architectural modeller, character artist, digital sculptor, environment designer, forensic artist, texture artist, rigger, visualisation artist','text','text','US-RIT-3D'),
('us-coop','United States, the same course: paid work periods or internships with companies strongly encouraged','text','text','US-RIT-3D'),
('uk-rav','United Kingdom, Ravensbourne University London, bachelor in games art: three A levels at BBC or 112 points; Maya, Unreal Engine and Substance Painter; art basics, models and worlds, character modelling, digital sculpture, a simulated studio, portfolio','112','points','UK-RAV-GA'),
('uk-laptop','United Kingdom, the same course: own laptop recommended, budget','800--1500','GBP','UK-RAV-GA'),
('uk-mm','United Kingdom, model maker of physical models: scale or full-size models in clay, wood, fibreglass and silicone, prototypes by 3D printing and computer-aided manufacture, hand and power tools','text','text','UK-NCS-MM'),
('uk-gpay','United Kingdom, guide of the careers service of the universities, game artists, 3D artists among them: start; experienced and senior; lead artist','22000--30000; 35000--50000; 50000--70000','GBP a year','UK-GAART'),
('uk-ghours','United Kingdom, the same guide: 35 to 40 hours a week, more near a deadline; mostly full-time employment, some fixed-term contracts, freelance with experience','35--40','hours','UK-GAART'),
('uk-groute','United Kingdom, the same guide: no degree needed; experience and portfolio decide; strong competition for first posts; competitions and game jams','text','text','UK-GAART'),
('es-fp','Spain, higher vocational diploma in 3D animation, games and interactive places: 2,000 hours; the 3D project runs through design and modelling, setup, textures, light, animation and rendering; entry with the Bachillerato, a middle diploma or an access test; a further course in games and virtual reality','2000','hours','ES-TODOFP'),
('us-tasks','United States, tasks of effects artists and animators: light, colour, texture, shadow and transparency make objects seem real; optical scanning of real objects; models that simulate behaviour','text','text','US-ONET'),
('us-cont','United States, share of effects artists and animators: sitting almost all the time 69; exactness extremely important 72; talks in person every day 73; more than 40 hours a week 60','69; 72; 73; 60','%','US-ONET'),
('fr-year','France, calculation: monthly minimum of the modelling artist in animated film (artapay:fr-an-model) times 12: assistant; confirmed; chief','22852.32; 25196.64; 33179.40','EUR a year','FR-ANIM-21'),
('us-year','United States, calculation: weekly union scale of Los Angeles for a computer animator or modeller (artapay:us-tag-cgi) times 52: class 1; class 4, journey','135075.20; 97780.80','USD a year','US-TAG839'),
]
MD=2099.72/2473.69
W2='the American ratio of animators to graphic designers, and the ratio of modeller to animator in the French agreement'
I2=A+'us-lw-anim '+A+'us-lw-graph '+A+'fr-an-model '+A+'fr-an-anima'
pay=[
 P('fr','A',[1904.36,2099.72,2099.72,2764.95],A+'fr-an-model',period='month',per=12,note='Agreement of animated film production, minimum for 35 hours: assistant modeller, confirmed modeller, chief modeller.'),
 sk('nl',[38000,43000,(43000,62000),62000],A+'sk-nl','all games jobs in the Netherlands',extra='; read off a chart'),
 sk('es',[35000,49000,(49000,59500),59500],A+'sk-es','all games jobs in Spain',extra='; read off a chart'),
 P('pt','E',[1378,(1442,1511),1659,2016],A+'pt-rtp-scen',period='month',per=14,src='PT-BTE43',note='Agreement of the public broadcaster RTP, scenography technician, steps placed by this book.',method='scenography technician of the public broadcaster assumed',q='scenography technician of the public broadcaster RTP (artapay:pt-rtp-scen) assumed for a 3D modeller'),
 P('br','E',[1621,1955,2289,4125],A+'br-cg-mm',period='month',per=13,src='BR-CAGED',note='Wages at hiring in the official job register, multimedia developers; the 3D modeller has no line of its own there.',method=['lowest quarter at hiring, multimedia developers','halfway from the lowest quarter to the median','median at hiring, multimedia developers','highest quarter at hiring, multimedia developers'],q=['wages at hiring of multimedia developers (artapay:br-cg-mm), %s, assumed for a 3D modeller'%l for l in ['lowest quarter','halfway from the lowest quarter to the median','median','highest quarter']]),
 inn('',[35400,44900,60000,70500],['E']*4,['scipay:in-l6',A+'in-srfti',A+'in-becil-ex',A+'in-pb-cd '+A+'us-lw-fine '+A+'us-lw-graph'],'Public pay table and contract posts of public bodies: animator with a certificate in 3D, designer of exhibition stalls in three dimensions, creative designer.',[m6,'pay of an animator with a certificate in 3D assumed','pay of a designer of stalls with 3D models assumed','creative designer with eight years of experience, times 0.88'],[L6%'a beginner','post of the animator of the film institute of Kolkata (artapay:in-srfti), which asks for a certificate in 3D animation, assumed','post of a designer of exhibition stalls with modelling in three dimensions (artapay:in-becil-ex), assumed after five years','creative designer with eight years (artapay:in-pb-cd, 80000) times 0.88, the American ratio of fine artists to graphic designers (artapay:us-lw-fine, artapay:us-lw-graph)']),
 idr('anim','a 3D modeller',rat('anim')*MD,W2,I2), sar('anim','a 3D modeller',rat('anim')*MD,W2,I2),
 usr('anim','special effects artists and animators'),
 P('uk',['E','E','G','G'],[(FL,30000),(30000,35000),(35000,50000),(50000,70000)],['indpay:uk-floor dmod:uk-gpay','dmod:uk-gpay','dmod:uk-gpay','dmod:uk-gpay'],year=2026,src='UK-GAART',note='Guide of the careers service of the universities for game artists, 3D artists among them: start, experienced and senior, lead artist.',method=['from the legal minimum for a full week to the top of the entry range','from the entry range to the experienced range','',''],q=['legal minimum for a full-time year (indpay:uk-floor) to the top of the entry range of the guide (dmod:uk-gpay)','from the top of the entry range to the start of the experienced range (dmod:uk-gpay)','','']),
]
career('3d-modeller','dmod','3d-modeller (prefix `dmod`), Book 13 no. 23, written 2026-12-23',S,R_,pay)
