from career import *; import tex as T, sys
c=C('playwright','playwr',30,'playwrights','SOC 27-3043; ISCO-08 2641; SOC 2020 3412; ROME E1102; CBO 2615-05','')
S=c.source; r=c.row
S('US-BERK-PW','Berklee, career page, playwright','https://www.berklee.edu/careers/roles/playwright')
S('UK-UKT-WGGB','UK Theatre and Writers\' Guild of Great Britain, agreement rates 2024--2026','https://uktheatre.org/wp-content/uploads/sites/2/2025/08/UK-Theatre-WGGB-Agreement-rates-2024-2026.pdf')
S('UK-SSP-26','Scottish Society of Playwrights and Federation of Scottish Theatre, rates April 2026','https://www.scottishsocietyofplaywrights.co.uk/commission-rates.html')
S('UK-NCS-WR','National Careers Service, Writer','https://nationalcareers.service.gov.uk/job-profiles/writer')
S('US-DG-TERMS','Dramatists Guild, basic terms of a production agreement','https://www.dramatistsguild.com/news/what-are-basic-terms-production-agreement')
S('US-DG-RIGHTS','Dramatists Guild, rights of authors','https://www.dramatistsguild.com/rights')
S('US-YALE-PW','David Geffen School of Drama at Yale, playwriting','https://www.drama.yale.edu/training/playwriting')
S('US-YALE-PWA','The same, application requirements','https://www.drama.yale.edu/training/playwriting/application-requirements')
S('FR-ENSATT-E','ENSATT, Lyon, playwriting','https://www.ensatt.fr/formation-initiale/ecriture-dramatique/')
S('FR-CNL-BA','Centre national du livre, grants for authors','https://centrenationaldulivre.fr/aides-financement/bourse-aux-auteurs')
S('NL-FPK-TT','Fonds Podiumkunsten, grant for theatre texts 2026','https://fondspodiumkunsten.nl/subsidies/werkbijdrage-theatertekst')
S('ES-BOE-DRAM','Ministerio de Cultura, programme for contemporary plays 2026, BOE of 3 September 2026','https://www.boe.es/boe/dias/2026/09/03/pdfs/BOE-B-2026-28490.pdf')
S('ES-EUS-26','Basque Government, grants for creation 2026, official gazette','https://www.euskadi.eus/bopv2/datos/2026/04/2601484a.pdf')
S('PT-SPA-AVILEZ','Sociedade Portuguesa de Autores and Teatro Aberto, rules of the Carlos Avilez prize 2026','https://www.spautores.pt/wp-content/uploads/2026/01/Regulamento-Grande-Premio-de-Teatro-Portugues_2026.pdf')
S('BR-SOLANO-26','SP Escola de Teatro, Solano Trindade prize 2026, rules','https://www.spescoladeteatro.org.br/wp-content/uploads/2026/06/Edital-Premio-Solano-Trindade-2026.pdf')
r('tasks','Berklee, playwright: a play consists of dialogue and stage directions, with a list of characters and a description of the place; observation of people and speech; sends finished plays to theatres, producers and directors; plays are sold for a fee or more often leased for a small fee and later royalties; at a first production often present in rehearsals with small rewrites; writes librettos for operas and musicals','list','text','US-BERK-PW')
r('career','Berklee, same page: no degree required, many have one in theatre; first plays often never staged, then local and regional companies, later larger stages; at the start a day job, inside or outside the theatre; established authors teach; residencies in theatres; commissions by theatres and festivals, often on a set subject; contacts with producers and directors','list','text','US-BERK-PW')
r('uk-wggb','United Kingdom, subsidised theatres, minimum for a commissioned play May 2025 to May 2026, three classes of theatre: 11,206.37; 9,066.16; 8,001.58, each in three parts, the first of them 5,868.29; 4,799.58; 3,735.00; a full day in rehearsal 110, 100 or 90','11206.37; 9066.16; 8001.58; 5868.29; 4799.58; 3735.00; 110; 100; 90','GBP','UK-UKT-WGGB')
r('uk-ssp','Scotland, minimum for a commissioned play from April 2026: up to 15 minutes 2,152.50; 30 minutes 4,305.00; 60 minutes 6,457.50; 90 minutes 8,610.00; longer 10,762.50; paid in instalments of 40, 40 and 20 %','2152.50; 4305.00; 6457.50; 8610.00; 10762.50; 40; 40; 20','GBP; %','UK-SSP-26')
r('uk-calc','United Kingdom, two commissioned plays a year at the lowest and highest class of playwr:uk-wggb: 2 x 8,001.58 = 16,003.16; 2 x 11,206.37 = 22,412.74','16003.16; 22412.74','GBP a year','B13B-SHARED')
r('uk-ncs','United Kingdom, writers: degree in creative writing, English literature or another subject useful, not required; writers\' groups, competitions, online publication; an agent may help; needs ideas that sell, research, acceptance of criticism; portfolio; pay variable','list','text','UK-NCS-WR')
r('us-terms','United States, Dramatists Guild, production agreement: rights granted for a place and a period, end of the contract if there is no production by a set date, all other rights kept by the author, royalties (mostly a percentage of the takings with an advance; also a fee for each performance or a flat fee), approval by the author','list','text','US-DG-TERMS')
r('us-rights','United States, same guild: the author keeps the copyright and only licenses performances; nobody changes text, title or stage directions without the author\'s written consent; the author has a say in the choice of director, cast and designers; royalties are due whenever other artists are paid or tickets sold','list','text','US-DG-RIGHTS')
r('us-yale','United States, Yale, playwriting: no tuition fees for students of the degree and certificate courses; plays by students are produced at the school','0','USD tuition','US-YALE-PW')
r('us-yale-app','United States, Yale, application: 15 to 20 pages of a complete play, then for a second round one full-length play or two one-act plays of at most 100 pages; statement of purpose, list of plays, three letters; interview of the finalists','15-20; 100; 3','pages; letters','US-YALE-PWA')
r('fr-ensatt','France, ENSATT, Lyon, playwriting: three years, diploma at master\'s level, competition open after two years of higher education; written file by February 2027, interviews in May, a trial course of two days; registration fee of the competition 95, yearly fee 500','3; 2; 95; 500','years; years; EUR; EUR','FR-ENSATT-E')
r('fr-cnl','France, national centre of the book: grants of 5,000, 8,000, 15,000 (six months full-time) or 30,000 (a year) for authors with published books, theatre included; plays not yet published are referred to the grants of the national theatre centre','5000; 8000; 15000; 30000','EUR','FR-CNL-BA')
r('nl-fpk','Netherlands, performing arts fund with the literature fund: 270,000 for grants for theatre texts in 2026; in the last round, 2025, with extra money, 60 % of 37 applications granted; applicants have at least two works published or performed professionally; text to be finished within two years; one grant every two years','270000; 60; 37; 2','EUR; %; applications; works','NL-FPK-TT')
r('es-boe','Spain, ministry of culture, 2026: five grants of 5,000 for plays or circus texts, authors of at most 35 years with at least two works performed professionally, published or awarded','5; 5000; 35; 2','grants; EUR; years; works','ES-BOE-DRAM')
r('es-eus','Spain, Basque Country 2026: 108,000 for 12 grants for the writing of plays','108000; 12','EUR; grants','ES-EUS-26')
r('pt-prize','Portugal, prize for an unpublished play by a Portuguese author, 2026: 5,000, printed and staged by a theatre in Lisbon; text for at least 60 minutes that can realistically be produced, sent under a pseudonym','5000; 60','EUR; minutes','PT-SPA-AVILEZ')
r('br-prize','Brazil, São Paulo, prize for unpublished plays 2026: the chosen texts are printed as a book; an author can win only once','1','win','BR-SOLANO-26')
r('fr-est','Estimate, France: group 4 of the posts in subsidised theatres (artbpay:fr-sub), steps 1; 2 and 3; 5; 10, assumed for an author employed as a literary adviser; no pay of playwrights published','2359.38; 2430.16-2500.94; 2642.50; 2996.41','EUR a month','B13B-SHARED')
r('nl-est','Estimate, Netherlands: post of a dramaturge, scale VII of the theatre companies (artbpay:nl-td, nl-td-jobs), as the neighbouring salaried post','3272; 3514-3635; 3877; 4451','EUR a month','B13B-SHARED')
r('es-est','Estimate, Spain: writers of programmes other than fiction in the agreement for audiovisual production (artbpay:es-write), lowest class of budget at entry and 2--3 years, middle class from 5 years, twelve payments','2451.46; 2451.46; 3268.60; 3268.60','EUR a month','B13B-SHARED')
r('pt-est','Estimate, Portugal: levels of the producers of the public broadcaster as for screenwriters (screen:pt-est)','1192.50; 1296.50; 1296.50; 1370.50','EUR a month','B13B-SHARED')
r('br-est','Estimate, Brazil: post of scriptwriter at a federal university, level E (artbpay:br-tae, br-tae-jobs)','5215.39; 5651.82-5883.55; 6375.89; 7794.61','BRL a month','B13B-SHARED')
r('in-est','Estimate, India: copy editor of the public broadcaster (artbpay:in-copy) at entry and 2--3 years; assistant professor on contract at the National School of Drama (artbpay:in-nsd-fac) from 5 years','35000; 109134','INR a month','B13B-SHARED')
c.pay('fr',[2359.38,(2430.16,2500.94),2642.50,2996.41],'month',12,2026,'E','fr-est artbpay:fr-sub','Group 4 of the posts in subsidised theatres.',['step 1','steps 2 and 3','step 5','step 10'])
c.pay('nl',[3272,(3514,3635),3877,4451],'month',12,2026,'E','nl-est artbpay:nl-td artbpay:nl-td-jobs','Dramaturge employed by a theatre company; holiday pay left out.','scale VII')
c.pay('es',[2451.46,2451.46,3268.60,3268.60],'month',12,2026,'E','es-est artbpay:es-write','Writers of programmes other than fiction.',['lowest class','lowest class','middle class','middle class'])
c.pay('pt',[1192.50,1296.50,1296.50,1370.50],'month',14,2022,'E','pt-est artbpay:pt-rtp artbpay:pt-rtp-jobs','Producers of the public broadcaster, amounts of 2022.',['level 19 assumed','level 22 assumed','level 22 assumed','level 24 assumed'])
c.pay('br',[5215.39,(5651.82,5883.55),6375.89,7794.61],'month',13,2026,'E','br-est artbpay:br-tae artbpay:br-tae-jobs','Scriptwriter of a federal university.','level E, one step a year')
c.pay('in',[35000,35000,109134,109134],'month',12,2026,'E','in-est artbpay:in-copy artbpay:in-nsd-fac','Contract posts at public institutions.',['copy editor','copy editor','assistant professor at a drama school','assistant professor at a drama school'])
c.idn('3a','assumed for a public arts centre')
c.sa(7,'assumed for a public broadcaster')
c.us('bls:writers-and-authors',44310,76910,'year','writers and authors of all kinds')
c.uk('3412',[30639.6,33978.0,39331.0,45946.6],['second decile','third decile','median','seventh decile'],'Full-time employees among authors, writers and translators.')
c.save()
T.people('playwright','playwrights','hears how people speak; works alone for months; accepts changes',T.oc(92,48,38,52,60),105,125)
T.prompt('playwright','first-reading','''A first reading of a new play around a large wooden table in a rehearsal room: four actors of different ages and origins read from loose pages, and the playwright, a woman of about forty of Black African origin with short hair and glasses, listens and writes a note on her own copy with a pencil. Cups of tea and a water jug stand on the table. The pages show only grey lines, no readable text. Soft daylight comes from the side.''')
T.write('playwright','Playwright',30,c.codes,'first-reading','A playwright listens to actors at the first reading of a new play.',
r'''The job | Writes plays for the stage. @ playwr:tasks
Route in | Own plays, read or staged by small theatres; some take a course. @ playwr:career, playwr:fr-ensatt
Licence | None. @ playwr:career
Pay | Salaried writing posts, not fees: <<PAY>>. @ playwr:id-est-0, playwr:us-est
Hours | Free to choose; deadlines for commissions. @ playwr:career, bls:writers-and-authors
Status | Independent author, usually with a second job. @ playwr:career''',
r'''A playwright writes texts that are performed by actors. A play has two parts: the words that are spoken and the stage directions, which say who enters, what happens and where. The audience cannot turn back a page, so everything important has to be clear at the first hearing. @ playwr:tasks
Material | The idea may come from the author, or a theatre orders a play on a certain subject. The author reads, visits places and talks to people who know the matter. Notes on the way people speak are collected for the characters. @ playwr:tasks, playwr:career
Writing | A play is written as a list of characters, a note on the place and time, dialogue and stage directions. Many authors plan the scenes before they write the first version. Prize rules in Portugal ask for a text that lasts at least an hour on the stage and can be produced at a reasonable cost. Plays with a small cast are therefore easier to place. @ playwr:tasks, playwr:pt-prize
Readings | Actors read the text aloud, sometimes before an invited audience. The author hears whether the dialogue works. Many theatres employ a dramaturge, who reads new plays and gives notes. The American guild points out that the author decides which of these suggestions to use, and owns the changes. @ playwr:tasks, playwr:us-rights
Work on commission | A theatre or festival orders a play, usually on a certain theme. British contracts divide the fee into three parts, which are paid one after another. Days in the rehearsal room are paid in addition. The agreements also set minimum fees by the length of the play or the class of the theatre. @ playwr:career, playwr:uk-wggb, playwr:uk-ssp
Choice of the team | At a first production the author has a say in the choice of director, actors and designers. This is written into the contract as well. If the theatre does not produce the play by a set date, the rights go back to the author. @ playwr:tasks, playwr:us-rights
Rehearsals | At a first production the playwright often sits in the rehearsal room. The author answers questions from the actors and makes small changes. In later productions by other theatres this is not usual. @ playwr:tasks, playwr:uk-wggb
Contracts | The author keeps the copyright and gives a theatre the right to perform the play for a certain time and place. Payment consists of a fee, a share of the ticket money or both. Under the rules of the American guild nobody may change the text without the author's written consent. @ playwr:us-terms, playwr:us-rights
Finding a theatre | Finished plays are sent to theatres, producers and competitions. Many are never performed. Personal contacts with directors and artistic directors are important for getting a play staged. @ playwr:career, playwr:tasks
Other texts | Playwrights also translate and adapt novels, write librettos for operas and musicals, or write for radio and television. A libretto is written together with a composer. @ playwr:tasks, compos:nl-fund, playwr:uk-ncs
Playwright and neighbours | A screenwriter writes for the camera and is usually bound to a producer's wishes. A dramaturge is employed by a theatre and advises on plays, but does not write them. A novelist works without actors and without a stage. @ playwr:tasks, playwr:us-rights, artbpay:nl-td-jobs''',
r'''8.00 | The author rewrites the end of the second scene. A long speech becomes a short quarrel between two sisters. @ playwr:tasks
10.30 | Reading the scene aloud and timing it: eleven minutes instead of fifteen. @ playwr:tasks
11.30 | E-mail to the theatre with the new version and a question about the number of actors. @ playwr:career
13.00 | Three hours at a university, where the author teaches a class in dramatic writing. @ playwr:career
16.30 | Interview with a retired nurse for the next play, which is set in a hospital. @ playwr:tasks
18.00 | Work on an application for a grant. The deadline is Friday. @ playwr:nl-fpk, playwr:es-boe
19.30 | Public reading of a colleague's play in a small theatre, and a talk with its director. @ playwr:career''',
r'''There is no required diploma. A theatre judges the text and asks what the author has written before. @ playwr:career, playwr:nl-fpk
Theatre experience | Many authors come from acting, directing or student theatre. They know what an actor can do with a sentence and what a stage allows. @ playwr:career
Course in playwriting | A few drama schools train authors together with actors, directors and designers. At ENSATT in Lyon the course takes three years and follows two years of other studies. In Spain dramaturgy belongs to the four-year degree in dramatic art. @ playwr:fr-ensatt, artbsch:es-rd630
Degree in writing or literature | Universities offer creative writing, literature and theatre studies. Such a degree also prepares for teaching and editing. @ playwr:uk-ncs
Competitions | Prizes for unpublished plays are open to beginners. In Portugal the text is sent in under a false name, so the jury does not know the author. The winning play is printed and staged in Lisbon. @ playwr:pt-prize
First productions | The first plays are often performed by small or amateur companies. Regional theatres follow later, and a few authors reach the large stages. @ playwr:career
Grants | Public funds support authors while they write. In Spain and the Netherlands two earlier works, performed or published, are required. @ playwr:es-boe, playwr:nl-fpk''',
T.route([['Acting or\\\\ student theatre','Studies of theatre\\\\ or literature'],['Own first plays'],['Reading or\\\\ competition','Production by a\\\\ small company'],['Commissioned\\\\ plays']],None,'Common routes to a commissioned play.','playwr:career, playwr:pt-prize'),
T.tab('routes',[r'playwriting, ENSATT, Lyon & 3 years & 2 years of higher education, competition @ playwr:fr-ensatt',
r'none found; own plays & -- & 2 staged works for a grant @ playwr:nl-fpk',
r'\loc{título superior de arte dramático}, dramaturgy & 4 years & \loc{Bachillerato} and specific test @ artbsch:es-rd630',
r'\loc{mestrado em teatro}, Lisbon & 2 years & degree, interview, practical test @ theadir:pt-mt',
r'degree in performing arts, São Paulo & none found & entrance exam @ artbsch:br-usp',
r'diploma, National School of Drama, Delhi & 3 years & selection by the school @ artbsch:in-nsd',
r'bachelor in performing arts, Yogyakarta & 4 years & school record, national or own test @ artbsch:id-isi, artbsch:id-isi-all',
r'none found & -- & -- @ dev:sa-bach',
r'bachelor, then a course in playwriting & 4 years + & a full-length play, letters, interview @ playwr:us-yale-app, scideg:us-wisc',
r'none required; degree in creative writing & none found & 2 to 3 A levels @ playwr:uk-ncs']),
r'''Yale | The school of drama asks for 15 to 20 pages of a play. In a second round it reads the whole text of the remaining applicants. Finalists are interviewed. Students pay no tuition fees. @ playwr:us-yale, playwr:us-yale-app
Lyon | The competition for 2027 begins with a file, which is due in February. Interviews take place in May. The remaining candidates then spend two trial days at the school. Registration for the competition costs \eur{95}. @ playwr:fr-ensatt
Grants in the Netherlands | In the round of 2025 the two funds treated 37 applications for theatre texts and granted 60~\%. There was more money than in other years. @ playwr:nl-fpk
Grants in Spain | The ministry of culture offered five grants of \eur{5000} in 2026 to authors of 35 years at most. The Basque Country had twelve grants for plays. @ playwr:es-boe, playwr:es-eus
Theatres | A theatre reads many more plays than it can produce. Several of them run groups and courses for new authors. @ playwr:career, playwr:uk-ncs''',
T.tab('sel',[r'ENSATT, Lyon, playwriting & file, interviews, two trial days @ playwr:fr-ensatt',r'Grants for theatre texts & 60~\% of 37 applications (2025) @ playwr:nl-fpk',r'Grants of the ministry of culture & 5 a year, up to 35 years of age @ playwr:es-boe',
r'Prize for an unpublished play & 1 winner a year @ playwr:pt-prize',r'Prize for unpublished plays, São Paulo & chosen texts printed as a book @ playwr:br-prize',r'National School of Drama, Delhi & three-year diploma @ artbsch:in-nsd',
r'ISI Yogyakarta, all bachelors & 1,453 enrolled of 7,739 applicants (2024) @ artbsch:id-isi-all',r'none found & -- @ dev:sa-bach',r'Yale, playwriting & two rounds of reading, then interview @ playwr:us-yale-app',r'Theatres & no entry requirements; plays are read @ playwr:uk-ncs, playwr:career']),
r'''No source gives the yearly income of playwrights. All <<NN>> cells (\textsf{E}) therefore show salaried writing posts close to the profession. They are a literary adviser or dramaturge in France and the Netherlands, a writer for television in Spain, a scriptwriter at a university in Brazil and a teacher at a drama school in India. The American and British figures cover employed writers of all kinds. An author who lives on fees alone usually earns less, as the fees below the chart show. @ playwr:fr-est, playwr:nl-est, playwr:es-est, playwr:br-est, playwr:in-est, playwr:us-est, playwr:uk-est, playwr:uk-calc''',
'a writer in a salaried post near the theatre',
r'''A play in Britain | Subsidised theatres pay at least \gbp{8001.58} to \gbp{11206.37} for a commissioned play, according to the class of the theatre. Two such plays a year give \gbp{16003} to \gbp{22413}. A day in rehearsal is paid with \gbp{90} to \gbp{110}. @ playwr:uk-wggb, playwr:uk-calc
Scotland | The minimum is \gbp{6457.50} for a play of up to an hour and \gbp{10762.50} for more than 90 minutes. It is paid in three parts, the last of them 20~\%. @ playwr:uk-ssp
Royalties | Later performances bring a share of the ticket money. Small theatres often pay a fixed sum for each performance instead. @ playwr:us-terms, playwr:us-rights
Grants | A French author with published books can receive \eur{15000} for six months of full-time writing or \eur{30000} for a year. A Spanish grant for a play is \eur{5000}. @ playwr:fr-cnl, playwr:es-boe
Employed writers in the United States | Writers and authors employed in the performing arts had a median of \usd{60230}. Of all writers 65~\% are self-employed and are not counted in this figure. @ bls:writers-and-authors
Screenwriters in France | The nearest group with published incomes is the authors for film, television and sound. Half of those aged 35 to 44 declared less than \eur{3750} for 2023. @ artbpay:fr-aa-scen''',
r'''Hours | Independent writers set their own hours, and some work part-time. Beginners with a day job have to fit the writing around it. Successful authors are bound by the dates of their commissions. @ playwr:career, bls:writers-and-authors
Alone and in a group | Writing is done alone for months. During rehearsals the author suddenly works with a whole team and has to accept other views. @ playwr:tasks, playwr:uk-ncs
Income | The fee for a commission is paid in stages. In Scotland the first two parts are 40~\% each. Royalties follow only when the play is performed. @ playwr:uk-ssp, playwr:career
Rejection | Most theatres refuse most of the plays they receive. Reviews of a production are public. @ playwr:career, playwr:uk-ncs
Paperwork | Authors deal with contracts, applications and taxes themselves, unless an agent takes over a part of it. @ playwr:us-terms, playwr:uk-ncs''',
T.mp(['Unperformed\\\\ author','Author with a\\\\ first production','Commissioned\\\\ playwright','Author of a\\\\ large theatre'],['Screenwriter','Dramaturge','Librettist','Teacher of\\\\ writing'],2,'Common moves. Dashed: neighbouring fields.','playwr:career, playwr:tasks'),
r'''Larger theatres | After a first success on a small stage, regional theatres and then larger houses order new plays. The author can license the same play to other theatres, on tour and abroad. @ playwr:career, playwr:us-rights
Residency | A theatre engages an author for a limited time. The author writes a play there and leads workshops. @ playwr:career
Prizes and publication | Some prizes include a printed edition of the play, so other theatres and schools can read and choose it. @ playwr:pt-prize, playwr:br-prize
Teaching | Universities and drama schools employ experienced playwrights. The National School of Drama in Delhi offered \inr{109134} a month for an assistant professor on contract. @ playwr:career, artbpay:in-nsd-fac
Film and television | Many playwrights write scripts as well, where the minimum fees are higher. @ playwr:uk-ncs, artbpay:us-wga-20
Inside the theatre | Some become dramaturges, directors or artistic directors and choose the plays of others. @ playwr:career, artbpay:nl-td-jobs''',
r'''Screenwriter | writes for film and television.
Theatre director | brings the text to the stage.
Actor | speaks the lines.
Composer | writes the music of an opera or musical.
Journalist (Book 12) | researches and writes about real events.''')
