import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Production designer, theatre/television/film','https://www.prospects.ac.uk/job-profiles/production-designer-theatre-television-film'),
'UK-NCS':('National Careers Service, job profile, set designer','https://nationalcareers.service.gov.uk/job-profiles/set-designer'),
'US-ONET':('O*NET OnLine, summary report 27-1027.00, Set and Exhibit Designers','https://www.onetonline.org/link/summary/27-1027.00'),
'US-MNM':('My Next Move (U.S. Department of Labor), Set and Exhibit Designers','https://www.mynextmove.org/profile/summary/27-1027.00'),
'FR-ENSATT':('ENSATT, Lyon, Concours 2027, parcours Scénographie (PDF)','https://www.ensatt.fr/wp-content/uploads/2026/12/fiche-concours-sce-2027.pdf'),
}
R_=[
('uk-tasks','United Kingdom, duties: fee and timescale, script, visual style, meetings with director and producer, research in art history and politics, budget, scale drawings and models, studios and locations, materials, list of props, team, workshops and scene painters, rehearsals and filming','text','text','UK-PROSP'),
('uk-pay','United Kingdom: most posts freelance; the highest weekly rates, after long experience, can pass 3,000 GBP; a few earn a share of the box office','3000','GBP a week','UK-PROSP'),
('uk-hours','United Kingdom: more than 40 hours a week to be expected, unsocial hours and weekends; busy periods, then none; away from home, sometimes at short notice','40','hours a week','UK-PROSP'),
('uk-route','United Kingdom: no set path; degrees in theatre design, architecture, fine art, interior design; without a degree by way of a craft job and an excellent portfolio; starts as runner, assistant, model-maker or draughtsperson','text','text','UK-PROSP'),
('uk-train','United Kingdom: a trainee scheme of one year places beginners in film and television productions','1','year','UK-PROSP'),
('uk-start','United Kingdom: irregular contracts and low wages at the start; competition fierce; some add teaching, model-making or exhibition design','text','text','UK-PROSP'),
('uk-emp','United Kingdom: national and regional theatres, opera and dance companies, production companies, broadcasters; resident posts are rare','text','text','UK-PROSP'),
('uk-lead','United Kingdom: art department assistant, art director, production designer; an agent; teaching, directing, costume, exhibitions, events','text','text','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: pay variable; 40 to 42 hours a week, variable; 2 to 3 A levels for a degree','40--42','hours a week','UK-NCS'),
('uk-comp','United Kingdom: winners of design competitions may work with leading opera, theatre or dance companies; short-listed designers may exhibit their models','text','text','UK-PROSP'),
('us-educ',"United States: a bachelor's or a master's degree is usually needed",'text','text','US-MNM'),
('uk-app','United Kingdom: apprenticeships of 2 to 3 years as scenic artist or scenic construction technician','2--3','years','UK-NCS'),
('us-tasks','United States, tasks: script, floor plans, scale models, props such as furniture, lamps and rugs, cost of materials and hire, checks that the set does not hinder actors or camera, work with light and sound, transport, removal after the last show','27','tasks','US-ONET'),
('us-cont','United States, share of set and exhibit designers: more than 40 hours a week 90; e-mail every day 86; highly competitive 52; hands on objects or tools more than half of the time 38','90; 86; 52; 38','%','US-ONET'),
('us-pay','United States, set and exhibit designers, pay a year: lowest tenth below; median; highest tenth above','41750; 75240; 135410','USD a year','US-MNM'),
('fr-sce','France, theatre school in Lyon (ENSATT), scenography, competition of 2027: at most 6 places; three years, the first preparatory; baccalauréat and two years of higher study; fee of 95 EUR','6; 3; 2; 95','places; years; years; EUR','FR-ENSATT'),
('fr-exam','France, the same competition: a set design at home, then three days in one workshop with the jury: a volume in 7 hours, technical drawing in 1 h 30, an expressive drawing in 2 hours, an interview of 30 minutes; subjects from Kafka','7; 1.5; 2; 30','hours; hours; hours; minutes','FR-ENSATT'),
('nl-year','Netherlands, calculation: scale VI of the theatres (artbpay:nl-td), start and after ten years, times 12','36924; 50328','EUR a year','NL-TD-26'),
('es-year','Spain, calculation: decorator in television and in cinema films (artbpay:es-av, artbpay:es-cine) times 12','25508.28; 48644.4','EUR a year','ES-AVT-26'),
('br-year','Brazil, calculation: class E, first step (scipay:br-pcce) times 13','67800.07','BRL a year','MGI-T91'),
]
from more11 import MORE; R_+=MORE.get('set-designer',[]); from pay11 import PAY; pay=PAY['set-designer']
career('set-designer','setdes','set-designer (prefix `setdes`), Book 13 no. 4, written 2026-12-23\n\nNot readable: usa829.org (403), tns.fr/ecole/concours (404), nsd.gov.in (empty page).',S,R_,pay)
