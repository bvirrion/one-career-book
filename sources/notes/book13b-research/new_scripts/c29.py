from career import *; import tex as T, sys
c=C('theatre-director','theadir',29,'theatre directors','SOC 27-2012; ISCO-08 2654; SOC 2020 3416; ROME L1304; CBO 2622-05','')
S=c.source; r=c.row
S('UK-PROSP-TD','Prospects, Theatre director job profile','https://www.prospects.ac.uk/job-profiles/theatre-director')
S('US-ONET-PD','O*NET OnLine, 27-2012.00, producers and directors','https://www.onetonline.org/link/details/27-2012.00')
S('US-YALE-DIR','David Geffen School of Drama at Yale, directing, application requirements','https://www.drama.yale.edu/training/directing/application-requirements')
S('US-UCI-DIR','University of California, Irvine, MFA in directing','https://www.arts.uci.edu/node/9774')
S('FR-TNS-MES','École du Théâtre national de Strasbourg, course in stage direction','https://ecole.tns.fr/lecole/les-formations/mise-en-scene')
S('FR-TNS-CONC','École du Théâtre national de Strasbourg, conditions of the entrance competition','https://ecole.tns.fr/rejoindre-lecole/modalites-dacces-au-concours-0')
S('FR-PSL-JMS','Université PSL, Jouer et mettre en scène, Conservatoire national supérieur d\'art dramatique','https://psl.eu/formation/jouer-et-mettre-en-scene-2eme-cycle')
S('NL-ATD-TD','Academy of Theatre and Dance, Amsterdam, Theatre Directing','https://www.atd.ahk.nl/en/theatre-programmes/theatre-directing/')
S('PT-ESTC-MT','Escola Superior de Teatro e Cinema, Lisbon, notice on the master in theatre 2026/27','https://www.estc.ipl.pt/sites/default/files/2026-03/nota_informativa_concurso_mt_26_27.pdf')
#S('UK-NCS-SMG','National Careers Service, Stage manager (rows of the ledger stage-manager)','sources/ledger/stage-manager.md')
r('uk-tasks','United Kingdom, Prospects: breaks down the script, its characters, relationships, themes and mood; adapts or interprets it, with the writer if it is new; develops the vision, style and tone; holds auditions; works on the budget with the producer; leads rehearsals and gives notes; decides where actors stand and how they move (blocking); works with designers, production team and venue; attends previews and makes notes for changes; gives interviews and talks','list','text','UK-PROSP-TD')
r('uk-fee','United Kingdom, same page, minimum rates of the independent companies: preparation of a full-length play 1,916.75, of a short one 1,326.25; a week of rehearsals 601; artistic or resident director 730 a week; the fee depends on the size and budget of the venue, length of the run, rehearsal time, ticket prices and reputation','1916.75; 1326.25; 601; 730','GBP','UK-PROSP-TD')
r('uk-life','United Kingdom, same page: evenings and weekends, more than the agreed hours before the opening, usually without time off in return; most freelance on short contracts, some with fixed-term posts or an own company; travel; stress from deadlines, small budgets and competing ideas; insecure income, many also write, produce, act, design or advise on scripts','list','text','UK-PROSP-TD')
r('uk-route','United Kingdom, same page: no degree required; ways through work as assistant director, actor or stage manager; practice in amateur, fringe, youth or student theatre; an own company; helpful degrees in performing arts, drama, literature; short courses; first productions at fringe festivals; children\'s and community theatre offer more openings at the start; many jobs through contacts','list','text','UK-PROSP-TD')
r('uk-kinds','United Kingdom, same page: producing theatres create shows for their own house, receiving theatres present touring productions; children\'s theatre, community theatre, festivals, fringe','list','text','UK-PROSP-TD')
r('uk-leads','United Kingdom, same page: directors attached to a theatre have more regular hours than freelancers; large theatres give them an assistant; directors may move between subsidised and commercial theatres; international festivals help a reputation','list','text','UK-PROSP-TD')
r('onet','United States, O*NET, producers and directors: tells actors the approach, character and movement of each scene; plans details such as framing, composition, movement, sound; studies scripts; consults with writers, producers and actors about changes of the script; chooses plays or scripts; hires leading staff','list','text','US-ONET-PD')
r('onet-week','United States, same page: 76 % work more than 40 hours in a typical week, 13 % 40 hours, 11 % fewer','76; 13; 11','%','US-ONET-PD')
r('us-yale','United States, Yale, directing: resume with plays directed and roles played, a statement of at most two pages, three letters; interview; for a few finalists a day in person in February 2027: 30 to 40 minutes of work with two actors on a scene chosen from a list','2; 3; 30-40; 2','pages; letters; minutes; actors','US-YALE-DIR')
r('us-uci','United States, Irvine, MFA in directing: three years; every student directs each quarter; full-length plays in the second year and at least one full production of the season; a thesis production in the third; placements in regional theatres; no intake in autumn 2027','3','years','US-UCI-DIR')
r('fr-tns','France, theatre school of Strasbourg, stage direction: theory, exercises in directing actors, writing, presentation of projects; at the end a show produced by the national theatre','1','show','FR-TNS-MES')
r('fr-tnsc','France, same school: a group has 12 actors, 6 stage technicians, 4 designers and 2 directors or 2 dramaturges; next competitions in 2028 and 2029, registration from autumn 2027; baccalauréat or equal; directors 18 to 25 years old; at most three attempts','12; 6; 4; 2; 3; 18-25','students; attempts; years','FR-TNS-CONC')
r('fr-psl','France, national conservatoire of dramatic art, Paris: course in acting and stage direction for a small number of its acting students, two years, the first together with the third year of acting; the entrance competition for acting has three rounds, with at least four prepared scenes','2','years','FR-PSL-JMS')
r('nl-atd','Netherlands, Amsterdam, course in theatre directing: four years, small school, individual work; from the idea to the performance, content and form, working with others','4','years','NL-ATD-TD')
r('pt-mt','Portugal, Lisbon, master in theatre with a branch for stage direction (encenação): two years, 120 ECTS, partly in the evening; open to graduates of theatre and of other subjects; curriculum, letter of motivation, then an interview and practical test; applications from 13 July to 28 August 2026','2; 120','years; ECTS','PT-ESTC-MT')
r('fr-est','Estimate, France: group 3 of the posts in subsidised theatres (artbpay:fr-sub), steps 1; 2 and 3; 5; 10; the agreement for artists sets no monthly minimum for directors in our sources','2547.66; 2624.09-2700.52; 2853.38; 3235.53','EUR a month','B13B-SHARED')
r('pt-est','Estimate, Portugal: a graduate of the public service (scipay:pt-ts), as in a municipal theatre, first, first, second and third positions as in stagman:pt-est; no published pay of directors found','1499.15; 1499.15; 1762.31; 2028.62','EUR a month','B13B-SHARED')
r('in-est','Estimate, India: director of a centre of the National School of Drama, contract post (artbpay:in-nsd-blr), assumed from 5 years','75000','INR a month','B13B-SHARED')
r('uk-calc','United Kingdom, minimum of the agreement for subsidised repertory theatres for 52 weeks (artbpay:uk-eq-dir-calc): assistant director 33,678.32; resident director 39,061.36 in the smallest and 45,822.40 in the largest grade; artistic director 49,077.60 to 55,212.04','33678.32; 39061.36; 45822.40; 49077.60; 55212.04','GBP a year','B13B-SHARED')
r('nl-row','Netherlands, theatre and dance companies: director I on scale VII, assistant director on scale VI (artbpay:nl-td, nl-td-jobs)','VI; VII','scale','B13B-SHARED')
c.pay('fr',[2547.66,(2624.09,2700.52),2853.38,3235.53],'month',12,2026,'E','fr-est artbpay:fr-sub','Group 3 of the posts in subsidised theatres.',['step 1','steps 2 and 3','step 5','step 10'])
c.pay('nl',[3077,(3514,3635),3877,4451],'month',12,2026,'A','nl-row artbpay:nl-td artbpay:nl-td-jobs','Agreement of the theatre and dance companies: assistant director at entry, then director; holiday pay left out.')
c.pay('es',[32640.67]*4,'year','',2026,'A','artbpay:es-venue','Agreement for nightclubs and entertainment venues, stage director, minimum.')
c.pay('pt',[1499.15,1499.15,1762.31,2028.62],'month',14,2026,'E','pt-est scipay:pt-ts','Graduate in the public service.',['first position assumed','first position assumed','second position assumed','third position assumed'])
c.pay('br',[5215.39,(5651.82,5883.55),6375.89,7794.61],'month',13,2026,'S','artbpay:br-tae artbpay:br-tae-jobs','Director of performing arts of a federal university, level E, one step a year.')
c.pay('in',[15000,15000,75000,75000],'month',12,2026,['S','S','E','E'],'in-est artbpay:in-gsp artbpay:in-nsd-blr','State grant for the director of a group, then a contract post.',['','','director of a centre','director of a centre'])
c.idn('3a','assumed for a public arts centre')
c.sa(6,'assumed for a public theatre')
c.us('bls:producers-and-directors',45780,90360,'year','producers and directors in theatre, film and broadcasting')
c.pay('uk',[33678.32,39061.36,45822.40,49077.60],'year','',2026,'A','uk-calc artbpay:uk-eq-dir artbpay:uk-eq-dir-calc','Subsidised repertory theatres: assistant, resident (smallest, then largest grade) and artistic director, 52 weeks.')
c.save()
T.people('theatre-director','theatre directors','has ideas for the stage; persuades; copes with uncertainty',T.oc(90,52,62,48,55),108,120)
T.prompt('theatre-director','rehearsal-room','''A rehearsal room with a wooden floor marked with strips of coloured tape: a theatre director, a man of about fifty of Middle Eastern origin with a grey beard and a plain blue shirt, stands beside two actors, a young woman and an older man in ordinary clothes, and shows with an open hand where one of them should walk. Two plain chairs and a table stand for the set. At a side table a stage manager writes in a folder. Daylight falls through high windows.''')
T.write('theatre-director','Theatre director',29,c.codes,'rehearsal-room','A theatre director works with two actors in the rehearsal room.',
r'''The job | Decides how a play is performed and leads the actors and designers. @ theadir:uk-tasks, theadir:onet
Route in | Through acting, stage management or assisting; also a course in directing. @ theadir:uk-route
Licence | None. @ theadir:uk-route
Pay | Posts in theatres: <<PAY>>. @ theadir:id-est-0, theadir:us-est
Hours | Rehearsals by day, previews and performances in the evening. @ theadir:uk-life
Status | Mostly freelance, one production at a time. @ theadir:uk-life''',
r'''A theatre director decides how a play is brought to the stage. The director chooses the actors, leads the rehearsals and agrees the set, costumes, light and sound with the designers. After the first performances the work on the production is usually finished. @ theadir:uk-tasks, theadir:onet
Reading the play | Before rehearsals the director studies the text, its characters and the time in which it is set. Scenes are cut or moved if the play is too long. With a new play the director works on the text together with the writer. The result is a clear idea of the style and mood of the show. @ theadir:uk-tasks, theadir:onet
Working with designers | The director explains this idea to the set, costume, lighting and sound designers. Models and drawings are discussed and compared with the budget. The producer or the head of the theatre has to agree to the costs. @ theadir:uk-tasks, theadir:onet
Choosing the actors | The parts are filled through auditions. The director hears many candidates in a short scene and looks for actors who suit the part and each other. The producer and the writer may have a say in the choice. @ theadir:uk-tasks, theadir:onet
Rehearsals | A production is usually rehearsed for several weeks. At first the actors read the text and discuss it. Then the director fixes where they stand and how they move, which is called blocking. The director watches each scene, gives notes and tries out other versions. @ theadir:uk-tasks, artbpay:us-sdc
On the stage | In the last week the show moves to the theatre. Light, sound and changes of the set are added scene by scene. Previews are played before an audience, and the director still changes details after each of them. From the opening night the stage manager keeps the show as it was agreed. @ theadir:uk-tasks, stagman:ncs-tasks
Where directors work | Producing theatres make their own shows, and receiving theatres present productions on tour. Directors also work for children's theatre, festivals and projects with local people. Spaces range from a large house to a dark room with a few seats. The director has to adapt the staging to the size of the room and to the money available. @ theadir:uk-kinds, theadir:uk-life
Publicity | Directors help to announce the show. They give interviews, take part in discussions after a performance and speak at public events. @ theadir:uk-tasks
Artistic directors | An artistic director runs a theatre and its programme. The post includes the choice of plays and of guest directors, the budget and talks with public authorities. Some directors found a company of their own and do all of this on a small scale. @ theadir:onet, theadir:uk-life, artbpay:uk-eq-dir
Theatre director and neighbours | A playwright writes the text. A stage manager organises rehearsals and calls the cues during the performance. A film director works with shots and an editor, while the theatre director prepares a performance that is repeated live. @ theadir:onet, stagman:ncs-tasks''',
r'''9.30 | The director goes through the notes of the day before and marks three passages that need another attempt. @ theadir:uk-tasks
10.00 | Rehearsal of the second act. Two actors stand too far apart during a quarrel. The director moves the table and has them play the scene again. @ theadir:uk-tasks, theadir:onet
12.00 | The author of the new play is in the room and shortens a speech. @ theadir:uk-tasks
13.00 | Lunch, then a talk with the set designer. The staircase costs more than planned and is made narrower. @ theadir:uk-tasks
14.30 | The whole first act without a break. The director writes notes and reads them to the actors at the end. @ theadir:uk-tasks
17.30 | Interview with a local radio station about the opening night. @ theadir:uk-tasks
19.30 | Visit to a small theatre, where a young actor plays who may suit the next production. @ theadir:uk-route''',
r'''Nobody needs a diploma to direct a play. Theatres engage directors whose work they know, so the first productions are made on a small scale, for example at a fringe festival. @ theadir:uk-route
Practice first | Many start in school, student or amateur theatre. Others work first as actors, stage managers or designers and learn how a theatre functions. Children's theatre and community theatre offer more openings to beginners than the large houses. @ theadir:uk-route, theadir:uk-kinds
Course in directing | Drama schools teach the analysis of plays, work with actors, stage design and production. In Amsterdam the course takes four years. In Strasbourg the last work is a show produced by the national theatre. @ theadir:nl-atd, theadir:fr-tns, artbsch:es-rd630
From acting to directing | The national conservatoire in Paris offers a two-year course to a few of its own acting students. The first year overlaps with their last year of acting. @ theadir:fr-psl
Assistant director | Assistants sit in every rehearsal, note the changes and work with the understudies. They learn from an experienced director and meet the people who engage directors. @ theadir:uk-route, artbpay:uk-eq-dir
Master's degree | In the United States many directors take a three-year master's course. At Irvine each student directs every quarter and stages a full production. In Lisbon the master in theatre has a branch for stage direction and is taught partly in the evening. @ theadir:us-uci, theadir:pt-mt
Own company | Groups of young artists produce their first shows at fringe festivals. The people met there are often the source of later work. @ theadir:uk-route, theadir:uk-leads''',
T.route([['Student or\\\\ amateur theatre'],['Course in\\\\ directing','Actor or\\\\ stage manager'],['Assistant director','Own company'],['Freelance director']],None,'Common routes into directing.','theadir:uk-route, theadir:fr-tns'),
T.tab('routes',[r'\loc{mise en scène}, theatre school of Strasbourg & none found & competition, age 18 to 25 @ theadir:fr-tns, theadir:fr-tnsc',
r'theatre directing, Amsterdam & 4 years & selection by the school @ theadir:nl-atd',
r'\loc{título superior de arte dramático}, directing & 4 years & \loc{Bachillerato} and specific test @ artbsch:es-rd630',
r'\loc{mestrado em teatro}, \loc{encenação} & 2 years & degree, interview, practical test @ theadir:pt-mt',
r'degree in performing arts, São Paulo & none found & entrance exam @ artbsch:br-usp',
r'diploma, National School of Drama, Delhi & 3 years & selection by the school @ artbsch:in-nsd',
r'bachelor in performing arts, Yogyakarta & 4 years & school record, national or own test @ artbsch:id-isi, artbsch:id-isi-all',
r'none found & -- & -- @ dev:sa-bach',
r'bachelor, then master in directing & 4 + 3 years & letters, interview, work with actors @ theadir:us-uci, theadir:us-yale, scideg:us-wisc',
r'assistant director, or a degree in drama & none found & practice in theatre @ theadir:uk-route']),
r'''Strasbourg | A new group of the national theatre school has two directors at most, beside twelve actors. The next competitions take place in 2028 and 2029. Candidates for directing are 18 to 25 years old and may try three times. @ theadir:fr-tnsc
Lyon | The national school there offers stage direction only to people who already study at the school. @ artbsch:fr-ensatt
Yale | Applicants send a list of the plays they have directed, a statement of two pages and three letters. A few finalists then work with two actors for 30 to 40 minutes before the teachers. They choose one of several given scenes. @ theadir:us-yale
Paris | The conservatoire chooses its students of directing among its own actors in their third year. Outsiders have to pass the entrance competition for acting first. It has three rounds, and candidates prepare at least four scenes. @ theadir:fr-psl
Lisbon | The master's course begins with a selection by curriculum. An interview and a practical test follow. @ theadir:pt-mt
Posts | Many jobs are not advertised at all. They are filled through contacts and by word of mouth. Letters to artistic directors and producers are a usual way to introduce oneself. @ theadir:uk-route, theadir:uk-life''',
T.tab('sel',[r'Theatre school of Strasbourg & 2 directors in a group; next in 2028 @ theadir:fr-tnsc',r'Academy of Theatre and Dance, Amsterdam & small school, own selection @ theadir:nl-atd',r'higher schools of dramatic art & specific entrance test @ artbsch:es-rd630',
r'ESTC, Lisbon, master in theatre & curriculum, interview, practical test @ theadir:pt-mt',r'Universidade de São Paulo & 30 places in performing arts (2026) @ artbsch:br-usp',r'National School of Drama, Delhi & three-year diploma @ artbsch:in-nsd',
r'ISI Yogyakarta, all bachelors & 1,453 enrolled of 7,739 applicants (2024) @ artbsch:id-isi-all',r'none found & -- @ dev:sa-bach',r'Yale, directing & a few finalists work with two actors @ theadir:us-yale',r'Theatres and companies & many jobs through contacts @ theadir:uk-route']),
r'''The table shows directors with a post, although most work freelance. The Dutch, Spanish and British cells (\textsf{A}) are minimums of collective agreements. The British ones start with an assistant and end with an artistic director. The Spanish agreement covers entertainment venues. In Brazil and at the start in India the figures (\textsf{S}) are public pay and a state grant. The other <<NN>> cells (\textsf{E}) are estimates. For France they use the pay group of heads of service in subsidised theatres, for Portugal graduates in the public service. The American figures include film and television. @ theadir:nl-row, artbpay:es-venue, theadir:uk-calc, artbpay:in-gsp, theadir:fr-est, theadir:pt-est, theadir:in-est, theadir:us-est''',
'a theatre director with a post',
r'''By the production in Britain | A freelance director in a subsidised theatre receives at least \gbp{3824.54} to \gbp{4644.34} for a production. Independent companies pay \gbp{1916.75} for the preparation of a full-length play and \gbp{601} for each week of rehearsal. @ artbpay:uk-eq-dir, theadir:uk-fee
By the production in the United States | The agreement of the resident theatres gives \usd{8702} in the smallest category for about five weeks. In the largest one it is \usd{36878}. @ artbpay:us-sdc
Posts in Britain | An assistant director has at least \gbp{647.66} a week and an artistic director up to \gbp{1061.77}. @ artbpay:uk-eq-dir
Netherlands | A director on the first level starts at \eur{3272} a month and has \eur{4451} after ten years. The highest group for artistic directors begins at \eur{6165}. @ artbpay:nl-td, artbpay:nl-td-jobs
India | A state grant pays the director of a theatre group \inr{15000} a month. The National School of Drama offered \inr{75000} for the head of its centre in Bengaluru. @ artbpay:in-gsp, artbpay:in-nsd-blr
Performing arts in the United States | Producers and directors in the performing arts had a median of \usd{74240}, against \usd{90360} in all industries. @ bls:producers-and-directors''',
r'''Hours | Rehearsals fill the day, and previews and meetings take the evening. Before the opening night directors work longer than agreed, usually without time off in return. In the American group of producers and directors 76~\% work over 40 hours in a typical week. @ theadir:uk-life, theadir:onet-week
Freelance work | A director has to find several productions a year, often in different cities. The fee has to cover the weeks between two contracts as well. @ theadir:uk-life, theadir:uk-fee
Second jobs | Many directors also write, act, teach or produce. @ theadir:uk-life
Responsibility | The director answers for the result before the theatre, the audience and the press. Time and money are short, and the people involved have different ideas. @ theadir:uk-life, theadir:uk-tasks
Travel | Productions on tour are visited from time to time. Work abroad is possible. @ theadir:uk-life''',
T.mp(['Assistant\\\\ director','Freelance\\\\ director','Resident\\\\ director','Artistic director'],['Playwright','Film director','Theatre producer','Teacher at a\\\\ drama school'],1,'Common moves. Dashed: neighbouring fields.','theadir:uk-route, theadir:uk-leads, artbpay:uk-eq-dir'),
r'''Larger houses | A director who has been successful in small theatres is invited by larger ones. Festivals make the work known abroad. @ theadir:uk-leads
Resident director | Some theatres employ a director for several seasons. The working hours are more regular than in freelance work. @ theadir:uk-leads, artbpay:uk-eq-dir
Artistic director | The head of a theatre still directs some productions. The rest of the time goes to the programme, the leading staff and the budget. @ theadir:onet, artbpay:uk-eq-dir
Film and broadcasting | Directors also move to film, television and radio. The work with actors is similar, but framing, editing and recorded sound have to be learned. @ theadir:onet, theadir:uk-leads
Teaching | Drama schools employ directors for productions with students. The school in Delhi offered \inr{109134} a month to assistant professors on contract. @ artbpay:in-nsd-fac''',
r'''Actor | plays the parts.
Stage manager | runs rehearsals and performances.
Playwright | writes the text of the play.
Film director | directs films and series.
Set designer | designs the space on the stage.''')
