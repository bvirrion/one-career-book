from career import *; import tex as T, sys
if 'nosh' not in sys.argv:
    shared('schools',[
('NL-SNDO','Academy of Theatre and Dance, Amsterdam, SNDO, choreography','https://www.atd.ahk.nl/en/dance-programmes/sndo-choreography/'),
('NL-DASC','Academy of Theatre and Dance, Amsterdam, DAS Choreography','https://www.atd.ahk.nl/en/dance-programmes/das-choreography/'),
('PT-ESD-MC','Escola Superior de Dança, Lisbon, master in choreographic creation 2026/27, rules','https://www.esd.ipl.pt/sites/default/files/docs/Candidaturas/MCCPP/03_MCCPP-Edital%20Candidatura_2026_27.pdf'),
('PT-ESD-NF','Escola Superior de Dança, Lisbon, master in choreographic creation, decision of July 2026','https://www.esd.ipl.pt/sites/default/files/docs/Candidaturas/MCCPP/03_Despacho-Nao-funcionamento_MCCPP%20202627.pdf'),
('FR-RNCP-DAN','France compétences, RNCP 43113, master Danse','https://www.francecompetences.fr/recherche/rncp/43113'),
('US-UMD-MFA','University of Maryland, MFA in dance','https://tdps.umd.edu/academic-programs/mfa-dance'),
('US-CALARTS-CH','California Institute of the Arts, MFA choreography, admission','https://calarts.edu/apply/mfa-choreography'),
('US-OSU-MFA','Ohio State University, MFA in dance, application and audition','https://dance.osu.edu/prospective-students/apply-mfa'),
('UK-TL-MAC','Trinity Laban, London, MA and MFA choreography','https://www.trinitylaban.ac.uk/courses/ma-mfa-choreography/'),
],[
('nl-sndo','Netherlands, SNDO, Amsterdam: full-time bachelor of four years in choreography, taught in English; improvisation, body awareness, new forms of dance and performance; graduates work as choreographers, artistic directors, dancers, festival organisers','4','years','NL-SNDO'),
('nl-dasc','Netherlands, DAS Choreography, Amsterdam: master of two years beside professional work, for artists with an established practice','2','years','NL-DASC'),
('pt-esd-mc','Portugal, Escola Superior de Dança, Lisbon, master in choreographic creation and professional practice 2026/27: 18 places; bachelor degree or a recognised professional record; ranking by CV, digital portfolio; 1,300 euros a year','18; 1300','places; EUR','PT-ESD-MC'),
('pt-esd-nf','Portugal, the same master: the first year does not open in 2026/27, because the minimum number of applications was not reached','0','places','PT-ESD-NF'),
('fr-mdan','France, master in dance (RNCP 43113): analysis, conception and carrying out of choreographic projects, also management, production and mediation; for students and for working artists','list','text','FR-RNCP-DAN'),
('us-umd-mfa','United States, University of Maryland, MFA in dance: three years full-time, 60 credits, fully funded; choreography, performance, teaching; a small group each year; audition online in February; final project with an original work and a written part','3; 60','years; credits','US-UMD-MFA'),
('us-calarts-ch','United States, California Institute of the Arts, MFA choreography: three complete works on video, at least one for a group and one of a live performance, with short texts','3','works','US-CALARTS-CH'),
('us-osu-mfa','United States, Ohio State University, MFA in dance: portfolio by 1 October, audition by invitation in November with interview, movement audition, choreographic workshop and solo','2','stages','US-OSU-MFA'),
('uk-tl-mac','United Kingdom, Trinity Laban, London: MA choreography one year full-time or two years part-time, MFA two years; for artists at the start and for experienced dancers; studio work with a tutor, work with composers and designers; project proposal with the application','1; 2','years','UK-TL-MAC'),
])
    shared('pay',[],[
('us-lw-cho','United States 2025, choreographers, a year: 10th percentile 34,090; 25th 41,600; median 55,310; 75th 75,710; 90th 138,630','34090; 41600; 55310; 75710; 138630','USD a year','US-ONET-LWP'),
('nl-cho','Netherlands, theatre and dance companies, choreographer: agrees the frame of the commission with the management, develops the concept, looks for music, turns it into roles, cast and movement, sets the schedule, directs and coaches the dancers, checks the quality during the run, gives talks and workshops; I (scale VII) small productions; II (scale XI) long experience, final responsibility for large productions with a team of more than 16','VII; XI; 16','scale; people','NL-TD-25'),
])
c=C('choreographer','choreo',20,'choreographers','SOC 27-2032; ISCO-08 2653; ROME L1201; CBO 2628-05','')
c.source('UK-NCS-CHO','National Careers Service, choreographer','https://nationalcareers.service.gov.uk/job-profiles/choreographer')
c.source('UK-PRO-CHO','Prospects (Graduate Futures Institute and Jisc), choreographer','https://www.prospects.ac.uk/job-profiles/choreographer')
c.source('US-ONET-CHO','O*NET OnLine, 27-2032.00, choreographers','https://www.onetonline.org/link/details/27-2032.00')
r=c.row
r('ncs-job','United Kingdom, careers service: creates dance routines for professional and amateur performers at events, on stage and on screen; turns ideas into routines, works with producers and musical directors on the story, helps to choose music, costumes and props, records steps in a notation, leads rehearsals','list','text','UK-NCS-CHO')
r('ncs-route','United Kingdom, same page: a high level of dance training and experience; foundation degree, degree or postgraduate course, often with audition; start as dancer or dance teacher and as assistant choreographer; choreography for amateur groups; a video of works; a mentor','list','text','UK-NCS-CHO')
r('ncs-cond','United Kingdom, same page: fixed-term contracts or freelance work, some permanent posts in companies and community arts; physically and emotionally demanding, frequent travel, nights away','rule','text','UK-NCS-CHO')
r('ncs-leads','United Kingdom, same page: own dance school, dance teacher, dance movement therapist','list','text','UK-NCS-CHO')
r('pro-job','United Kingdom, Prospects: dance for stage shows, live events, television, films, music videos, fashion shows, company events and ice shows; own pieces or the instructions of a director; most specialise in one style','list','text','UK-PRO-CHO')
r('pro-tasks','United Kingdom, same page: ideas and routines, movement to fit the music, meetings with producers, costume designers, musical and artistic directors, choice of music, notation (Labanotation or Benesh), fight scenes and stunts, more than one show at a time','list','text','UK-PRO-CHO')
r('pro-61','United Kingdom, same page: about 61 % of choreographers are freelance or self-employed; they promote themselves, find work, keep accounts','61','%','UK-PRO-CHO')
r('pro-hours','United Kingdom, same page: long hours with teaching by day and classes or performances in the evening, weekends and public holidays; short contracts; travel abroad with popular shows, long periods away; dance studios, theatres, film and television studios, nightclubs, halls, holiday centres','rule','text','UK-PRO-CHO')
r('pro-route','United Kingdom, same page: no formal qualification; a background in dance, preferably as performer, counts more than academic qualifications; assistant choreographer, then works as choreographer in full; many posts are not advertised; community productions, recitals and festivals to show work; dancers begin training early; progress depends on works shown; volunteering for amateur groups','rule','text','UK-PRO-CHO')
r('pro-leads','United Kingdom, same page: teaching, own dance courses, director or manager in film, television or theatre, movement coach for actors, dance movement psychotherapist','list','text','UK-PRO-CHO')
r('onet-tasks','United States, O*NET: directs rehearsals and teaches steps, advises dancers on posture and safe technique, records movements, chooses music, sound or spoken text, tests ideas with dancers, auditions performers, keeps notes and sketches, studies story and score, works on set, light and costume, restages traditional works','list','text','US-ONET-CHO')
r('uk-calc','Calculation from artbpay:uk-eq-cho and artbpay:uk-eq-dir, 52 weeks: additional week 539.09 = 28,032.68; 584.06 = 30,371.12; 668.17 = 34,744.84; artistic director 943.80 = 49,077.60','28032.68; 30371.12; 34744.84; 49077.60','GBP a year','B13B-SHARED')
r('us-sdc-calc','Calculation from artbpay:us-sdc: choreographer 75 % of the fee of the director: category A+ 36,878 = 27,658.50; D 8,702 = 6,526.50','27658.50; 6526.50','USD a production','B13B-SHARED')
r('fr-est','Estimate, France, from artbpay:fr-cab and artbpay:fr-prv-act: dancer in a musical 2,336.70, dance captain in a cabaret of about 300 seats 2,814.21, in a larger one 3,015.02; no minimum pay of choreographers found','2336.70; 2814.21; 3015.02','EUR a month','B13B-SHARED')
r('pt-est','Estimate, Portugal: general scale of public posts (scipay:pt-ts), positions 1, 2, 2 and 3; no pay of choreographers found','1499.15; 1762.31; 1762.31; 2028.62','EUR a month','B13B-SHARED')
c.pay('fr',[2336.70,2814.21,2814.21,3015.02],'month',12,2026,'E',['fr-est artbpay:fr-prv-act']+['fr-est artbpay:fr-cab']*3,'Agreement of the private theatres and cabarets: pay of a dancer, then of a dance captain; no rate of choreographers published.',['dancer in a musical assumed','dance captain assumed','dance captain assumed','dance captain in a large cabaret assumed'])
c.pay('nl',[3272,(3514,3635),3877,4451],'month',12,2026,'A','artbpay:nl-td artbpay:nl-cho','Agreement of the theatre and dance companies, choreographer I, scale VII; holiday pay left out.')
c.pay('es',[1554.32,1554.32,2176.04,2176.04],'month',14,2026,'A','artbpay:es-venue','Agreement of the nightclubs and entertainment venues: assistant choreographer, then choreographer; 14 payments.')
c.pay('pt',[1499.15,1762.31,1762.31,2028.62],'month',14,2026,'E','pt-est scipay:pt-ts','Public posts with a degree, assumed for a public theatre; 14 payments.',['position 1 assumed','position 2 assumed','position 2 assumed','position 3 assumed'])
c.pay('br',[6043.95,6874.03,6874.03,6874.03],'month',13,2026,'S','artbpay:br-guaira','Balé Teatro Guaíra, a public company: dancer, then rehearsal director, a post open to registered choreographers; 13 payments.')
c.pay('in',[10000,15000,15000,15000],'month',12,2026,'S','artbpay:in-gsp','State grant for groups of dance, music and theatre: artist, then guru or director.')
c.idn('3b','assumed for a cultural centre with a professional degree')
c.sa(7,'assumed for a public theatre')
c.us('artbpay:us-lw-cho',34090,55310,'year','choreographers')
c.pay('uk',[28032.68,30371.12,34744.84,49077.60],'year','',2026,['A','A','A','E'],['uk-calc artbpay:uk-eq-cho']*3+['uk-calc artbpay:uk-eq-dir'],'Agreement of the performers\' union, 52 times the rate of an additional week in subsidised theatres, by grade of theatre.',['','','','artistic director of a small company assumed'])
c.save()
T.people('choreographer','choreographers','inventive; able to lead a group; tolerant of long uncertain phases of work',T.oc(86,64,62,52,54),104,109)
T.prompt('choreographer','choreographer-rehearsal','''A rehearsal studio with a grey floor and tall windows: a choreographer, a woman of about fifty of Latin American appearance in loose black trousers and a dark blue shirt, stands and shows a wide arm movement to four adult dancers in loose training clothes who follow it. On a small table beside the choreographer lie an open notebook with simple sketched arrows and a small loudspeaker. Calm daylight; no readable text.''')
T.write('choreographer','Choreographer',20,c.codes,'choreographer-rehearsal','A choreographer teaching a movement to four dancers.',
'''The job | Invents dances for stage, screen and events and rehearses them with the performers. @ choreo:ncs-job, choreo:pro-job
Route in | Dance training and years as a dancer or teacher, then work as an assistant. @ choreo:ncs-route, choreo:pro-route
Licence | None. @ choreo:pro-route
Pay | Employees: <<PAY>>. @ choreo:id-est-0, choreo:us-est
Hours | Rehearsals by day, often classes or shows in the evening and at weekends. @ choreo:pro-hours
Status | Mostly freelance, paid by the production; few permanent posts. @ choreo:pro-61, choreo:ncs-cond''',
'''A choreographer invents the movements of a dance and arranges them in space and time. The work includes teaching them to the dancers and deciding with others on music, costume and light. Many pieces are made for a theatre show, a film or an event and follow the wishes of a director. @ choreo:ncs-job, choreo:pro-job
The commission | A company, a producer or a school orders a piece. Its length, the number of dancers, the budget and the date of the premiere are agreed first. The choreographer then proposes a concept and a plan of rehearsals. Freelancers also write applications for grants and send videos of earlier works. @ artbpay:nl-cho, choreo:pro-61, choreo:ncs-route
Finding material | Ideas come from music, a story, pictures, other arts or a movement tried in the studio. Notes and sketches keep them. For a musical the score and the script are read closely, because each dance has to carry the story on. @ choreo:onet-tasks, choreo:ncs-job
Work in the studio | Steps are shown, repeated and changed. The dancers often receive a task and offer movements, from which the choreographer selects. Advice on posture and safe technique helps to prevent injuries. The result is filmed or written in a notation such as Labanotation. @ choreo:onet-tasks, artbpay:nl-cho, choreo:pro-tasks
The team | Costume, set, light and sound have to suit the movement. The choreographer therefore meets the designers, the producer and the musical director from the first weeks. In some productions the choreographer also has a say in the set and the light. @ choreo:pro-tasks, choreo:onet-tasks, artbpay:nl-cho
After the premiere | In a long run the dance captain watches over the piece. The choreographer checks the quality and corrects the performance where it has changed. Talks, interviews and workshops accompany the production. @ artbpay:nl-cho, artbpay:uk-eq-solt
Other commissions | Choreographers also arrange fights and stunts, fashion shows, music videos and ice shows. Several projects usually overlap. Many teach in the same period, by day or in the evening. @ choreo:pro-job, choreo:pro-tasks, choreo:pro-hours
Freelance business | Most choreographers are self-employed and look for work themselves. They write to companies, keep a video of works and deal with tax and accounts. Those who run a dance school also manage its costs. @ choreo:pro-61, choreo:pro-route, choreo:pro-tasks
Choreographer and neighbours | Dancers perform the piece, and the rehearsal director keeps it in form. The stage director is responsible for the whole show and may give the choreographer only a few scenes. One person sometimes does both jobs, for a higher fee. The composer writes the music, unless existing music is chosen. @ artbpay:br-guaira, choreo:pro-job, artbpay:us-sdc, choreo:onet-tasks''',
'''09.00 | A freelance choreographer answers a theatre that has asked for a dance in an opera. The number of rehearsal days is still open. The reply contains a fee and a short outline of the idea. @ choreo:pro-61, artbpay:nl-cho
10.00 | In the studio six dancers repeat the opening of a new piece. The choreographer replaces a run with a slow turn and asks two dancers to change places. @ choreo:onet-tasks, artbpay:nl-cho
12.30 | The costume designer shows fabrics. A heavier one is chosen, because it falls well in turns. @ choreo:pro-tasks
14.00 | The group tries tasks for the second part. The best attempts are filmed. @ choreo:onet-tasks, artbpay:nl-cho
16.30 | The composer sends a new version of the music. Two sections are too short for the movement, and a longer pause is agreed. @ choreo:onet-tasks, choreo:pro-tasks
18.30 | An evening class for amateurs lasts an hour and a half. The group prepares a short dance for a local festival. @ choreo:pro-hours
21.00 | At home the videos of the day are watched and the plan for the next rehearsal is written. @ choreo:onet-tasks''',
'''Many choreographers started as dancers and had their first classes at an early age. Practical experience counts more than a degree, and no formal qualification is required. The first pieces are often made for amateur groups, which accept volunteers. @ choreo:pro-route, choreo:ncs-route
From dancer to assistant | The post of assistant choreographer is the usual step between dancing and a first commission. In Spain the agreement of the entertainment venues lists it with a separate wage. @ choreo:ncs-route, choreo:pro-route, artbpay:es-venue
Bachelor in choreography | Amsterdam offers a full-time bachelor of four years, taught in English, for people who want to make dances from the beginning. The Spanish degree in dance also has a speciality in choreography and performance. @ artbsch:nl-sndo, artbsch:es-rd632
Master's degree | The master lasts one to three years. Working artists can follow the one in Amsterdam beside their projects. In London the students work in the studio with a tutor and cooperate with composers and designers. The French master in dance also covers management and production. @ artbsch:nl-dasc, artbsch:uk-tl-mac, artbsch:fr-mdan, artbsch:us-umd-mfa
Getting known | A video of finished works is needed for every application. Many commissions are never advertised, so contacts from the years as a dancer matter. Community productions, recitals and festivals are places to show short pieces. @ choreo:ncs-route, choreo:pro-route, choreo:pro-61
Moving between countries | The work crosses borders easily, because dance needs little translation. Rehearsals are often held in English in schools with students from many countries. Popular shows tour several countries, and the choreographer or an assistant travels with them. @ artbsch:nl-sndo, choreo:pro-hours''',
T.route([['Dance\\\\ training'],['Work as\\\\ a dancer','Work as a\\\\ dance teacher','Bachelor in\\\\ choreography'],['Assistant,\\\\ first small pieces'],['Commissions']],None,'Common routes to work as a choreographer.','choreo:ncs-route, choreo:pro-route, artbsch:nl-sndo'),
T.tab('routes',['practice, then master in dance & 2 years & degree or professional record @ artbsch:fr-mdan',
'\\loc{bachelor} in choreography, Amsterdam & 4 years & audition @ artbsch:nl-sndo',
'\\loc{título superior de danza}, choreography & 4 years & \\loc{Bachillerato} and specific test @ artbsch:es-rd632',
'degree in dance, then master & 3 + 2 years & practical tests; portfolio @ artbsch:pt-esd-reg, artbsch:pt-esd-mc, artbsch:pt-lic',
'\\loc{bacharelado} in dance & 4 years & entrance exam or transfer @ artbsch:br-ufsm-d, scideg:br-bio',
'diploma in Bharatanatyam, then practice & 4 years & secondary diploma, up to 25 years @ artbsch:in-kala',
'bachelor in dance, Yogyakarta & 4 years & school record, national or own test @ artbsch:id-isi, artbsch:id-isi-all',
'none found & -- & -- @ dev:sa-bach',
'master of fine arts in dance & 3 years & degree, works on video, audition @ artbsch:us-umd-mfa, artbsch:us-calarts-ch',
'practice, or master in choreography & 1 year & degree, project proposal @ artbsch:uk-tl-mac']),
'''Lisbon | The master in choreographic creation has 18 places and ranks candidates by their professional record and portfolio. In 2026 the first year did not open, because too few people had applied. @ artbsch:pt-esd-mc, artbsch:pt-esd-nf
Maryland | The university takes a small group each year for a course of three years, which is fully funded. The audition is held online in February. The course ends with an original work and a written part. @ artbsch:us-umd-mfa
Ohio and California | Ohio State first examines a portfolio. Those invited in November have an interview, a movement audition and a workshop, and present a solo. The California Institute of the Arts asks for three complete works on video, one of them for a group. @ artbsch:us-osu-mfa, artbsch:us-calarts-ch
London and Amsterdam | Trinity Laban accepts artists at the start of their career and experienced dancers, who add a project proposal to the application. The two-year master in Amsterdam is meant for artists with an established practice. @ artbsch:uk-tl-mac, artbsch:nl-dasc
Spain | The specific test for the degree in dance is held separately for each speciality. It examines maturity, knowledge and aptitude. People over 19 without a \\loc{Bachillerato} can take an additional test. @ artbsch:es-rd632
After the course | A degree does not bring commissions by itself. Progress depends on the pieces that have been shown. Each job adds experience and can lead to a larger one. @ choreo:pro-route, choreo:ncs-route''',
T.tab('sel',['Universities, master in dance & file or audition @ artbsch:fr-mdan','DAS Choreography, Amsterdam & established artists only @ artbsch:nl-dasc','Higher schools of dance & specific entrance test @ artbsch:es-rd632',
'Escola Superior de Dança, Lisbon, master & 18 places, not opened in 2026 @ artbsch:pt-esd-mc, artbsch:pt-esd-nf','Universidade Federal de Santa Maria & 16 places for entry in mid-2026 @ artbsch:br-ufsm-d','Kalakshetra Foundation, Chennai & interview, aptitude and medical test @ artbsch:in-kala',
'ISI Yogyakarta, all bachelors & 1,453 enrolled of 7,739 applicants (2024) @ artbsch:id-isi-all','none found & -- @ dev:sa-bach','Ohio State University, master & portfolio, then audition @ artbsch:us-osu-mfa','Trinity Laban, London, master & project proposal and works @ artbsch:uk-tl-mac']),
'''Gross pay of a choreographer with work all year. Most are freelance and paid by the production, so real incomes vary widely. Rates that name choreographers were found for the Netherlands, Spain, Britain and the United States. In Britain the rate of an additional week is multiplied by 52. Brazil and India show public posts and grants in dance. The other countries show neighbouring posts. <<NN>> cells (\\textsf{E}) are estimates. @ choreo:pro-61, choreo:uk-calc''',
'a choreographer with work all year',
'''Britain | A choreographer receives at least \\gbp{1731.75} for a production on a commercial tour. In subsidised theatres the fee is \\gbp{1345.68} to \\gbp{1671.01} by the grade of the theatre. An additional week pays \\gbp{539.09} to \\gbp{668.17}, and a single day \\gbp{262.24}. @ artbpay:uk-eq-cho
United States | Half of the employed choreographers earned less than \\usd{55310} in 2025. A tenth earned more than \\usd{138630}. In resident theatres the minimum fee is 75~\\% of the fee of the director, from \\usd{6526.50} to \\usd{27658.50} a production by the size of the theatre. @ artbpay:us-lw-cho, artbpay:us-sdc, choreo:us-sdc-calc
France | No minimum pay of choreographers was found in the French agreements that were read. The nearest published figures are those of the dance captain in a cabaret, \\eur{2814.21} to \\eur{3015.02} a month. @ choreo:fr-est, artbpay:fr-cab
Netherlands | A choreographer of small productions has \\eur{3272} a month at the first step and \\eur{4451} at the top of the scale. Choreographers with final responsibility for large productions are placed four scales higher. @ artbpay:nl-td, artbpay:nl-cho
Spain | In nightclubs and entertainment venues an assistant has at least \\eur{1554.32} and a choreographer \\eur{2176.04}, in 14 payments. The rate for a single day is \\eur{124.54}. @ artbpay:es-venue, artbpay:es-venue-day
Brazil and India | The ballet in Curitiba pays its rehearsal director \\brl{6874.03} a month. The Indian state grant gives the guru of a dance group \\inr{15000}. @ artbpay:br-guaira, artbpay:in-gsp''',
'''Hours | Rehearsals and lessons fill the day and often the evening. Work at weekends and on public holidays is usual. @ choreo:pro-hours
Several projects | Two or three productions overlap, each with different partners and dates. @ choreo:pro-tasks, choreo:pro-hours
Income | Contracts are short and paid by the production. About 61~\\% of British choreographers are self-employed. @ choreo:pro-61, choreo:pro-hours
Physical load | Movements are shown many times, and fitness has to be kept up for the whole career. The British careers service calls the work physically and emotionally demanding. @ choreo:ncs-cond, choreo:onet-tasks
Travel | Rehearsals take place in studios, theatres, film studios, halls and holiday centres. Tours and commissions in other cities bring long periods away from home. @ choreo:ncs-cond, choreo:pro-hours''',
T.mp(['Dancer','Assistant\\\\ choreographer','Choreographer'],['Artistic director\\\\ of a company','Theatre or\\\\ film director','Dance teacher,\\\\ own school','Movement coach\\\\ for actors'],1,'Common moves. Dashed: neighbouring fields.','choreo:pro-leads, choreo:ncs-leads, choreo:pro-route'),
'''Artistic director | Some choreographers lead a company and choose its programme and dancers. In British subsidised theatres an artistic director has at least \\gbp{943.80} to \\gbp{1061.77} a week. @ artbpay:uk-eq-dir, artbsch:nl-sndo
Larger productions | In a Dutch company the higher scale needs long experience and a production with a team of more than 16 people. Opera and musicals also need dances for large groups. @ artbpay:nl-cho, choreo:onet-tasks
Teaching | Teaching is the most frequent second activity. Many open their own school or run courses in a fitness centre. A dance teacher needs further training and a qualification. @ choreo:ncs-leads, choreo:pro-leads
Directing | Experience with large groups on a stage can lead to directing in theatre, film or television. Movement coaches prepare actors for a part. @ choreo:pro-leads
Therapy | Dance movement therapy uses movement to support health. It needs a further qualification. @ choreo:ncs-leads, choreo:pro-leads''',
'''Dancer | performs the work of the choreographer.
Theatre director (this book) | stages the play or the opera in which the dance appears.
Film director | leads the shooting of dance scenes.
Lighting technician | sets and runs the light of the show.''')
