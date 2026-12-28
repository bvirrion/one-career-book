import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Urban designer, September 2026','https://www.prospects.ac.uk/job-profiles/urban-designer'),
'UK-NCS':('National Careers Service, job profile, town planner','https://nationalcareers.service.gov.uk/job-profiles/town-planner'),
'US-ONET':('O*NET OnLine, summary report 19-3051.00, Urban and Regional Planners','https://www.onetonline.org/link/summary/19-3051.00'),
'FR-EUP6':("École d'urbanisme de Paris, enquête d'insertion à 6 mois, promotion 2022-2023 (PDF)",'https://www.eup.fr/fileadmin/redaction/EUP/Documents/Formation/Insertion_pro/EI_6_mois_-_Promo_2023.pdf'),
'FR-EUP24':("École d'urbanisme de Paris, enquête d'insertion à 24 mois, promotion 2022 (PDF)",'https://eup.fr/fileadmin/redaction/EUP/Documents/Formation/Insertion_pro/EI_24_mois_promo_2022.pdf'),
'IN-CEPT':("CEPT University, Master's in Urban Design, admissions",'https://cept.ac.in/programs/mud/admissions'),
}
R_=[
('uk-tasks','United Kingdom, duties: new designs or better ones for streets, parks, squares, neighbourhoods; survey of land and buildings; masterplans, design codes, strategies; drawings and views by computer; needs of the users; work with architects, planners, traffic engineers, contractors; hearings with residents; negotiation; planning rules','text','text','UK-PROSP'),
('uk-fields','United Kingdom, fields: villages; parks and open landscape; towns and cities; many specialise in one','3','fields','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: junior; experienced; senior, partner or associate','28000--34000; 32000--45000; 47000--70000','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: Monday to Friday, 9 to 5, partly from home; regular site visits; meetings with residents in the evening; overtime rarely paid, time off instead','9--5','hours','UK-PROSP'),
('uk-route',"United Kingdom: people come from architecture, planning or landscape; also geography, civil engineering, graphic design; no accredited profession and no governing body; many employers value a master's",'text','text','UK-PROSP'),
('uk-emp','United Kingdom: consultancies, developers, councils; own consultancy possible','text','text','UK-PROSP'),
('uk-lead','United Kingdom: senior posts after around five years, project leader; then associate, partner, head of department','5','years','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service, town planner: 37 to 40 hours a week, evenings; 2 to 3 A levels for a degree, any degree for a postgraduate course; apprenticeship of about 5 years','37--40; 5','hours a week; years','UK-NCS'),
('uk-place','United Kingdom: many courses include placements, which students usually find for themselves; experience with a range of employers is useful','text','text','UK-PROSP'),
('us-tasks','United States, tasks of planners: maps with layers of data such as density, public meetings, disputes in the community, field surveys, effect on environment and traffic, reports with charts, answers to complaints','25','tasks','US-ONET'),
('us-cont','United States, share of planners: e-mail every day 100; talks face to face every day 92; telephone every day 76; indoors every day 83','100; 92; 76; 83','%','US-ONET'),
('fr-eup6','France, planning school of Paris, graduates of 2023 after six months: in work or with their own firm; looking for work; share who answered','78; 6; 74','%','FR-EUP6'),
('fr-eup24','France, the same school, graduates of 2021 after 24 months: in work or with their own firm','87','%','FR-EUP24'),
('in-cept',"India, CEPT University, master's in urban design: first degree of at least four years in architecture, urban design or planning with at least 50 per cent of the marks; portfolio of at most 12 pages; the university's test or the national GATE test; then an interview",'50; 4; 12','%; years; pages','IN-CEPT'),
('br-year','Brazil, calculation: first and second level of SP Urbanismo (artapay:br-spurb), first step and last step, times 13','110124.95; 183365.78','BRL a year','BR-SPURB'),
('sa-year','Saudi Arabia, calculation: average monthly package of an urban designer in the Riyadh guide (artapay:sa-besp-arch) times 12: some experience; senior','360000; 456000','SAR a year','BESPOKE-RUH'),
]
from more11 import MORE; R_+=MORE.get('urban-designer',[]); from pay11 import PAY; pay=PAY['urban-designer']
career('urban-designer','urbades','urban-designer (prefix `urbades`), Book 13 no. 5, written 2026-12-23\n\nNot readable: apere.org (no answer), cnfpt.fr sheet and dusp.mit.edu page (404).',S,R_,pay)
