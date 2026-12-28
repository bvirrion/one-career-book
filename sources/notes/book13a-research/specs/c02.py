import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'UK-PROSP':('Prospects (Jisc), job profile, Landscape architect, September 2026','https://www.prospects.ac.uk/job-profiles/landscape-architect'),
'UK-NCS':('National Careers Service, job profile, landscape architect','https://nationalcareers.service.gov.uk/job-profiles/landscape-architect'),
'US-ONET':('O*NET OnLine, summary report 17-1012.00, Landscape Architects','https://www.onetonline.org/link/summary/17-1012.00'),
'US-PA':('Pennsylvania Department of State, landscape architect licensure snapshot','https://www.pa.gov/agencies/dos/department-and-offices/bpoa/boards-commissions/landscape-architects/landscape-architect-licensure-snapshot.html'),
'FR-DGER':("DGER and L'Institut Agro Dijon, Insertion professionnelle des paysagistes, édition 2025 (PDF)",'https://chlorofil.fr/fileadmin/user_upload/stats/statea/sup/insertion-pro-paysage-2510.pdf'),
'FR-ENSP':("École nationale supérieure de paysage, final report of the admission by qualification, session 2025 (PDF)",'https://ecole-paysage.fr/sites/default/files/media/downloads/rapport_final_concours_admission_sur_titre_2025.pdf'),
'FR-PS-BX':("Parcoursup, sheet of the landscape course, ENSAP Bordeaux, session 2026",'https://dossier.parcoursup.fr/Candidats/public/fiches/afficherFicheFormation?g_ta_cod=18546'),
'IN-CEPT':("CEPT University, Master's in Landscape Architecture, admissions",'https://cept.ac.in/programs/mla/admissions'),
'ID-IPB':('IPB University, 2,457 students accepted through the national test, 25 May 2026','https://www.ipb.ac.id/?p=102100'),
}
R_=[
('uk-tasks','United Kingdom, duties: requirements of the client, study of contours, soil, ecology, buildings, roads and heritage, views of residents, plans and working drawings by computer, tenders, choice of contractor, site visits, checks and payments, evidence at public enquiries','text','text','UK-PROSP'),
('uk-types','United Kingdom, fields: environmental protection, historic parks, hospital grounds and travel corridors, parks and sports grounds, rural landscape, urban design','6','fields','UK-PROSP'),
('uk-pay','United Kingdom, guide of the careers service of the universities: graduate; chartered; senior or associate, up to','27000--34500; 33000--45000; 63500','GBP a year','UK-PROSP'),
('uk-hours','United Kingdom: 37 hours over five days, evenings and weekends not unusual near a deadline; time split between office and site','37','hours a week','UK-PROSP'),
('uk-route',"United Kingdom: course at master's level accredited by the Landscape Institute, then usually three years of mentored practice to become chartered; conversion course of 18 months to 2 years for holders of any degree",'3; 18--24','years; months','UK-PROSP'),
('uk-app','United Kingdom: two-year apprenticeship as landscape technician, level 3','2','years','UK-PROSP'),
('uk-cpd','United Kingdom: a chartered member does at least 25 hours of further training a year','25','hours a year','UK-PROSP'),
('uk-emp','United Kingdom: private practices, councils, government agencies, water companies, property developers, voluntary organisations, universities','text','text','UK-PROSP'),
('uk-lead','United Kingdom: team leader, consultant, partner, own business, lecturer; success in private practice needs contacts and clients','text','text','UK-PROSP'),
('uk-ncs','United Kingdom, state careers service: 27,000 to 45,000 a year, 35 to 40 hours a week; 2 to 3 A levels for a degree','35--40','hours a week','UK-NCS'),
('us-tasks','United States, tasks: site and drainage data, planting plans, cost estimates, native or drought-resistant plants, rainwater harvesting, restoration of habitats, drones for surveying, workshops with the community, visits after planting','22','tasks','US-ONET'),
('us-cont','United States, share of landscape architects: e-mail every day 100; indoors every day 85; more than 40 hours a week 65; time pressure at least weekly 60; sitting more than half of the time 55','100; 85; 65; 60; 55','%','US-ONET'),
('us-pa',"United States, Pennsylvania, licence of a landscape architect: bachelor's degree, one examination and two years of practice after it; initial fee 60",'1; 2; 60','examination; years; USD','US-PA'),
('fr-pay','France, holders of the state diploma of landscape architect, mean gross pay a year, full time with bonuses, first quarter of 2025: 6 months; 12 months; 24 months after the diploma','28539; 30269; 32011','EUR a year','FR-DGER'),
('fr-job','France, the same survey: in work 71.8 after 6 months and 94.6 after a year; 89.2 employees, 10.8 self-employed; 12.6 with more than one job; permanent contract 46.8 after 6 months and 77.1 after two years','71.8; 94.6; 89.2; 10.8; 12.6; 46.8; 77.1','%','FR-DGER'),
('fr-where','France, the same survey: two thirds of the jobs outside the Paris region; 68.8 work in a landscape practice, 16.3 in a mixed practice with architects or planners','67.4; 68.8; 16.3','%','FR-DGER'),
('fr-n','France: four schools give the diploma, 384 graduates in three years (2022 to 2024)','4; 384','schools; graduates','FR-DGER'),
('fr-ensp','France, landscape school of Versailles and Marseille, admission on qualification 2025: 81 files, 25 kept, 17 admitted in Versailles and 5 in Marseille; the jury misses spatial design in the refused files','81; 25; 22','persons','FR-ENSP'),
('fr-bx','France, landscape course of the school in Bordeaux 2026: candidates; ranked; offers; places','351; 95; 73; 33','persons','FR-PS-BX'),
('fr-func','France, the same survey, functions of the graduates: project manager 28.5; study officer 27.2; assistant or draughtsperson 21.7; head of a firm 10.9','28.5; 27.2; 21.7; 10.9','%','FR-DGER'),
('sa-year','Saudi Arabia, calculation: average monthly package of a landscape architect in the Riyadh guide (artapay:sa-besp-arch) times 12','360000','SAR a year','BESPOKE-RUH'),
('uk-place','United Kingdom: most degree courses include placements in industry; vacation work, landscape work or volunteering for the environment also count','text','text','UK-PROSP'),
('fr-self','France, the same survey: 95.5 of the self-employed graduates run a one-person business; the pay figures count full-time employees only','95.5','%','FR-DGER'),
('in-cept',"India, CEPT University, master's in landscape architecture: a degree in architecture with at least 50 per cent of the marks, or a four-year degree in landscape, interior or urban design",'50; 4','%; years','IN-CEPT'),
('id-ipb','Indonesia, IPB University (Bogor), national test 2026: 2,457 admitted of 66,403 first-choice applicants, all courses','2457; 66403','persons','ID-IPB'),
]
A='artapay:'
from more11 import MORE; R_+=MORE.get('landscape-architect',[]); from pay11 import PAY; pay=PAY['landscape-architect']
career('landscape-architect','landarc','landscape-architect (prefix `landarc`), Book 13 no. 2, written 2026-12-23\n\nNot readable: my.clarb.org pass rates (login), op.nysed.gov (certificate error), dges.gov.pt (no answer), wur.nl course page (404).',S,R_,pay)
