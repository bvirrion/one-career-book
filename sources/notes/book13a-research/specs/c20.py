import sys; sys.path.insert(0,'../scripts'); from mk import *
S={
'BR-SPET-COS':('SP Escola Superior de Teatro, São Paulo, cenografia e figurino','https://www.spescoladeteatro.org.br/curso-superior/cenografia-e-figurino/'),
'US-DEPAUL-COSA':('DePaul University, Chicago, BFA Costume Design, how to apply','https://www.depaul.edu/academics/programs/costume-design/how-to-apply'),
'US-DEPAUL-COS':('DePaul University, Chicago, The Theatre School, BFA Costume Design','https://www.depaul.edu/academics/programs/costume-design'),
'NL-HKU-TD':('HKU University of the Arts Utrecht, bachelor Theatre Design','https://www.hku.nl/en/study-at-hku/theatre/theatre-design'),
'UK-BECTU-TV':('Bectu, costume department, television drama rate card, November 2025 (PDF)','https://union.bectu.org.uk/asset/95651A80%2D0FB2%2D480C%2D87F4055BC9241D33/'),
'UK-NFTS-COS':('National Film and Television School, MFA Costume Design','https://nfts.co.uk/costume-design'),
'UK-NCS':('National Careers Service (England), job profile, Costume designer','https://nationalcareers.service.gov.uk/job-profiles/costume-designer'),
'US-ONET':('O*NET OnLine, summary report 27-1022.00, Fashion Designers','https://www.onetonline.org/link/summary/27-1022.00'),
'FR-ENSATT':('ENSATT, Lyon, Concours 2027, parcours Conception costume (PDF)','https://www.ensatt.fr/wp-content/uploads/2026/12/fiche-concours-cco-2027.pdf'),
'FR-ENSATT-F':('ENSATT, Lyon, course page, Conception costume','https://www.ensatt.fr/formation/conception-costume/'),
}
R_=[
('uk-tasks','United Kingdom, duties: needs of the production, research on style, materials, place and period, designs by hand or computer, making of costumes and accessories, hire, fitting, changes and repairs, care and storage; reuse and natural dyes','text','text','UK-NCS'),
('uk-pay','United Kingdom: beginner; experienced','25000; 45000','GBP a year','UK-NCS'),
('uk-hours','United Kingdom: 40 to 50 hours a week, variable, evenings and weekends; theatre, film or television studio, film set or home','40--50','hours a week','UK-NCS'),
('uk-route','United Kingdom: degree, higher diploma or postgraduate course in costume design, theatre design, fashion or costume construction; college courses; work as costume assistant; helpers by the day on film sets, casual wardrobe work, hire companies, student and amateur theatre; portfolio','text','text','UK-NCS'),
('uk-app','United Kingdom: apprenticeships as costume performance technician or as bespoke tailor and cutter, up to two years','2','years','UK-NCS'),
('uk-lead','United Kingdom: speciality in theatre, film or television, in historical or in stage productions; head of a team, set design, production manager','text','text','UK-NCS'),
('us-tasks','United States, tasks of fashion designers that concern costume: custom clothing for theatre, television and film, research on styles and periods, scripts read, talks with directors, purchase of new or used clothes','4','tasks','US-ONET'),
('fr-exam','France, theatre school in Lyon (ENSATT), costume design, competition of 2027: at most 6 places; three years, the first preparatory; baccalauréat and two years of higher study; fee of 95 EUR','6; 3; 2; 95','places; years; years; EUR','FR-ENSATT'),
('fr-exam2','France, the same competition: costumes for every figure of a play at home, then a drawing task of 4 hours, a written paper of 1 hour on art and costume history, workshops of 3 and 4 hours beside the jury over two days, an interview of 20 minutes','4; 1; 3; 4; 2; 20','hours; hours; hours; hours; days; minutes','FR-ENSATT'),
('fr-know','France, the same competition, wished for: history of costume, painting, sculpture, cinema, photography, present-day fashion; drawing, sense of volume, writing, team work, stage experience of any kind','text','text','FR-ENSATT'),
('fr-year','France, the same school: 8 to 10 students a year, 6 of them in first training; fee of 500 EUR a year in 2026/27; diploma at master level','8--10; 6; 500','students; students; EUR a year','FR-ENSATT-F'),
('fr-jobs','France, the same school, posts after the course: costume designer for theatre, opera, dance and cinema; for video games, animated films and graphic novels; assistant of a head of wardrobe or a designer; costume decorator (dye, patina); research on stage costume; placements at the opera houses of Paris','text','text','FR-ENSATT-F'),
('fr-tasks','France, the same school, abilities: reading of the play, talks with director and actors, silhouettes with accessories, make-up and hair, samples, budget of the costumes, work of the costume workshop directed, fittings, order and marking of the costumes, one design from start to first night','text','text','FR-ENSATT-F'),
('fr-pages','France, the same competition: one of two given plays, drawings of at most A3 size, no figure of the play left out, a text of at most six pages','2; 6','plays; pages','FR-ENSATT'),
('fr-school','France, the same school: ten courses, all years and trades work together from the first year; placements every year','10','courses','FR-ENSATT-F'),
('in-perf','India, National Institute of Fashion Technology, fashion design, electives: performance clothing, heritage couture, styling, technical textiles','4','years','IN-NIFT-FD'),
('es-year','Spain, calculation: costume designer, television (artapay:es-aud-tv, 2079.94 a month) and cinema films (artapay:es-aud-cine, 3356.20) times 12','24959.28; 40274.40','EUR a year','ES-AUD-25'),
('nl-year','Netherlands, calculation: scale VI of the theatres (artbpay:nl-td), start and after ten years, times 12','36924; 50328','EUR a year','NL-TD-26'),
]
from more11 import MORE; R_+=MORE.get('costume-designer',[])
from pay12 import PAY12; pay=PAY12['costume-designer']
career('costume-designer','costdes','costume-designer (prefix `costdes`), Book 13 no. 20, written 2026-12-23',S,R_,pay)
