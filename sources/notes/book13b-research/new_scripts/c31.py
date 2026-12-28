from career import *; import tex as T, sys
c=C('opera-singer','opersin',31,'opera singers','SOC 27-2042; ISCO-08 2652; SOC 2020 3415; ROME L1202; CBO 2627-05','')
S=c.source; r=c.row
S('US-BERK-OS','Berklee, career page, opera singer','https://www.berklee.edu/careers/roles/opera-singer')
S('FR-CAP-S2','Opéra national du Capitole, Toulouse, competition for a soprano of the chorus, September 2026','https://www.syndeac.org/wp-content/uploads/job-manager-uploads/offre_pdf/2026/07/AAC_Choeurs_Soprano2.pdf')
S('FR-ONP-CH','Opéra national de Paris, competition for the chorus, February 2027','https://www.operadeparis.fr/artistes/concours-et-auditions/choeurs')
S('FR-ONP-TR','Opéra national de Paris, singers of the ensemble, auditions 2027','https://www.operadeparis.fr/artistes/concours-et-auditions/artistes-lyriques-de-la-troupe')
S('FR-ONP-AC','Opéra national de Paris, Academy, singers in residence 2027/28','https://www.operadeparis.fr/artistes/concours-et-auditions/academie/chanteurs')
S('NL-DNO-FR','Nationale Opera \\& Ballet, Amsterdam, freelance chorus singers','https://werk.operaballet.nl/portal-vacature-extern/freelance-koorleden')
S('NL-NTB-23','Ntb, trade union of musicians, fees and salaries 2023','https://www.ntb.nl/wp-content/uploads/2023/04/Tarievenlijst-2023.pdf')
S('ES-ARTS-26','Palau de les Arts, Valencia, rules of the auditions for young opera singers 2026-2028','https://www.lesarts.com/baixades/basesaudiciones.pdf')
S('ES-BOE-14911','Spain, competitions for permanent staff of the state, BOE of 9 July 2026','https://www.boe.es/boe/dias/2026/07/09/pdfs/BOE-A-2026-14911.pdf')
S('ES-LICEU-M','Gran Teatre del Liceu, Barcelona, rules of the auditions for mezzo-sopranos of the chorus, 2026','https://assets.muvac.com/vacancies/j1g25g5y/docs/728569/1763999018401-bases_audici_mzzcont_24112025_16022026.pdf')
S('UK-SOLT-OP','UK Theatre, SOLT and Equity, opera and ballet rates March 2026 to March 2027','https://uktheatre.org/wp-content/uploads/sites/2/2026/03/M3-SOLT-UK-Theatre-Equity-Ballet-Rates-and-Opera-Rates-2026-2027.pdf')
S('UK-RAM-OP','Royal Academy of Music, London, Advanced Opera Diploma','https://www.ram.ac.uk/courses/advanced-opera-diploma')
S('UK-GSMD-OP','Guildhall School, London, opera studies, auditions','https://www.gsmd.ac.uk/music/principal_study/opera/auditions/')
S('US-AGMA-PH','American Guild of Musical Artists and Opera Philadelphia, terms 2023--2026','https://www.musicalartists.org/wp-content/uploads/2023/09/OperaPhiladelphia.SummaryofTerms.2023-2026.pdf')
r('work','Berklee, opera singer: sings and acts; rehearsals of text and music, separate at first, then with the orchestra; up to six hours of rehearsal a day in the last weeks; learns entrances, movements, props and words by heart; mostly Italian, French, German, English or Russian; between productions new parts, languages, acting, care of the voice','list','text','US-BERK-OS')
r('path','Berklee, same page: degree in music, further studies, a programme for young artists, years of auditions and competitions, small parts; then a permanent place in a chorus or work as a soloist; many years and money needed; contacts','list','text','US-BERK-OS')
r('life','Berklee, same page: soloists up to 10 months a year on the road; full-time chorus singers six days a week with about 170 performances a season; evenings','10; 6; 170','months; days; performances','US-BERK-OS')
r('fr-cap','France, Toulouse, chorus: one second soprano from February 2027, from 2,300 gross a month; CV and video of at most 5 minutes, then by invitation three arias, one of them in French, an imposed chorus passage, sight-reading with 15 minutes of preparation, vocal exercises','1; 2300; 5; 3; 15','post; EUR a month; minutes; arias; minutes','FR-CAP-S2')
r('fr-onp','France, Paris opera, chorus: three permanent posts for low basses, competition 2 to 4 February 2027; four arias in at least French, German and a language of choice, sung by heart, imposed chorus passages, a vocal exercise by Rossini, sight-reading; three rounds','3; 4','posts; arias','FR-ONP-CH')
r('fr-troupe','France, Paris opera, ensemble of soloists: one season with possible renewal for a second and third; leading and small parts, covers, concerts; paid monthly; four arias in three languages, one in French; diploma in singing or a professional engagement; at least 18 years','3; 4; 3; 18','seasons; arias; languages; years','FR-ONP-TR')
r('fr-acad','France, Academy of the Paris opera, 2027/28: young singers for one or two seasons, 2,300 gross a month, no fees; five arias in three languages; classes in repertoire, pronunciation, voice, acting; small parts and concerts','2300; 5; 3','EUR a month; arias; languages','FR-ONP-AC')
r('nl-free','Netherlands, Amsterdam, freelance chorus: training at a conservatoire or equal, professional experience; three arias in at least two languages; ten minutes before chorus singers and the chorus master','3; 10','arias; minutes','NL-DNO-FR')
r('nl-ntb','Netherlands, union guide 2023: opera soloist with a smaller company 594 a performance, 223 for a rehearsal of three hours; other soloists 1,041 a performance; soloists of the large companies more, through an agent','594; 223; 1041','EUR','NL-NTB-23')
r('es-arts','Spain, Valencia, opera studio 2026 to 2028: 8 singers (3 sopranos, 1 mezzo-soprano, 2 tenors, 1 baritone, 1 bass), one season with a possible second; 1,600 gross a month, extra payments included, and 100 or 200 for each performance in the main hall; women from 18 to 30 years, men from 18 to 33; two videos, then two rounds; training in singing and another European language of the repertoire','8; 1600; 100; 200; 18-30; 18-33','places; EUR a month; EUR; years','ES-ARTS-26')
r('es-boe','Spain, permanent posts for chorus singers of the state in 2026: national choir 2 basses, 1 alto, 2 sopranos, 1 tenor; theatre of the zarzuela in Madrid 2 tenors','6; 2','posts','ES-BOE-14911')
r('es-liceu','Spain, Barcelona, chorus: a higher degree or equal, video of an aria not older than six months, filmed in a single take','6','months','ES-LICEU-M')
r('uk-solt','United Kingdom, minimum from 30 March 2026 to 28 March 2027: opera singer 482.06 a week; guest artist 330.96 a performance, 419.85 for rehearsal, 116.23 as a cover; subsistence away from home 132.58','482.06; 330.96; 419.85; 116.23; 132.58','GBP','UK-SOLT-OP')
r('uk-calc','United Kingdom, 482.06 a week for 52 weeks = 25,067.12','25067.12','GBP a year','B13B-SHARED')
r('uk-ram','United Kingdom, London, Royal Academy of Music, opera diploma: two years, for singers near the start of the profession, normally with a master\'s degree; individual lessons, coaching, drama classes, opera productions, meetings with agents and casting directors','2','years','UK-RAM-OP')
r('uk-gsmd','United Kingdom, London, Guildhall School, opera studies: two rounds in December, each with two contrasting arias, one of them in English in the first round; a workshop of 30 minutes in movement and drama','2; 30','arias; minutes','UK-GSMD-OP')
r('us-hours','United States, Philadelphia, soloists: at most 36 hours of rehearsal in a week of six days and six hours a day; at least half of the lowest performance fee for a cover; costume and make-up set by the company; no rehearsal in the two hours before the make-up call for a dress rehearsal or performance','36; 6','hours; hours a day','US-AGMA-PH')
r('nl-est','Estimate, Netherlands: scale 1 of the orchestras (artbpay:nl-ork) for a chorus singer, as in singer:nl-est; the agreement of the opera is not public in our sources','3207; 3431-3543; 3779; 4124','EUR a month','B13B-SHARED')
r('es-calc','Spain, Valencia, 1,600 a month for twelve months = 19,200, without the payments for performances','19200','EUR a year','B13B-SHARED')
r('es-est','Estimate, Spain, from 5 years: soloist in the agreement of the entertainment venues (artbpay:es-venue); the pay table of the state choirs was not readable','28288.57','EUR a year','B13B-SHARED')
r('pt-est','Estimate, Portugal: post in a professional orchestra in Lisbon (orchmus:pt-oml), assumed for a singer of a state opera chorus: pay of the trial period, then the fixed pay','22071; 26990.46','EUR a year','B13B-SHARED')
r('br-est','Estimate, Brazil: post in the professional choir of Curitiba (artbpay:br-icac-c), assumed for an opera chorus, one rate','6347.43','BRL a month','B13B-SHARED')
r('in-est','Estimate, India: state grant for artists and heads of groups (artbpay:in-gsp); no permanent opera company found','10000; 15000','INR a month','B13B-SHARED')
c.pay('fr',[2165.00,2165.00,2214.45,2358.87],'month',12,2026,'A','artbpay:fr-lyr','Agreement of the subsidised companies, permanent chorus singer, by years of service.')
c.pay('nl',[3207,(3431,3543),3779,4124],'month',12,2026,'E','nl-est artbpay:nl-ork','Scale of an orchestra musician; holiday pay left out.','scale of an orchestra musician assumed')
c.pay('es',[19200,19200,28288.57,28288.57],'year','',2026,['S','S','E','E'],['es-arts es-calc','es-arts es-calc','es-est artbpay:es-venue','es-est artbpay:es-venue'],'Opera studio in Valencia, then a soloist in an entertainment venue.',['','','soloist in an entertainment venue','soloist in an entertainment venue'])
c.pay('pt',[22071,26990.46,26990.46,26990.46],'year','',2026,'E','pt-est orchmus:pt-oml','Post in a professional orchestra.',['trial period','fixed pay','fixed pay','fixed pay'])
c.pay('br',[6347.43]*4,'month',13,2026,'E','br-est artbpay:br-icac-c','Professional choir, 25 hours a week.','choir post assumed')
c.pay('in',[10000,10000,10000,15000],'month',12,2026,'E','in-est artbpay:in-gsp','State grant for groups of dance, music and theatre.',['artist','artist','artist','head of a group'])
c.idn('3a','assumed for a public music group with a bachelor\'s degree')
c.sa(5,'assumed for a public music group')
c.us('artbpay:us-lw-mus',20.35,47.80,'hour','musicians and singers of all kinds')
c.pay('uk',[25067.12]*4,'year','',2026,'A','uk-calc uk-solt','Union agreement, opera singer, 52 weeks; one minimum for all.')
c.save()
T.people('opera-singer','opera singers','trains every day; stands before a full house; looks after the voice',T.oc(82,70,60,52,54),102,115)
T.prompt('opera-singer','stage-rehearsal','''A stage rehearsal in an opera house seen from the side of the stage: a woman of about thirty-five of East Asian origin in a simple long rehearsal skirt and a dark top sings with one arm raised towards a tall man of about forty in a plain coat. Behind them stands an unfinished set of grey steps. In the orchestra pit the conductor and a few musicians are visible, and the empty red seats lie in half-darkness. Warm stage light.''')
T.write('opera-singer','Opera singer',31,c.codes,'stage-rehearsal','An opera singer in a stage rehearsal with the orchestra.',
r'''The job | Sings and acts parts in operas, as a soloist or in the chorus. @ opersin:work
Route in | Conservatoire, often a master's degree, then an opera studio. @ opersin:path, opersin:uk-ram
Licence | None; auditions decide. @ opersin:fr-onp, opersin:es-arts
Pay | Mainly chorus posts: <<PAY>>. @ opersin:id-est-0, opersin:us-est
Hours | Rehearsals by day, performances in the evening and at weekends. @ opersin:life
Status | Chorus: employed. Soloists: mostly contracts for one production. @ opersin:path''',
r'''An opera singer sings a part on the stage and acts it at the same time. The voice has to fill a large house over an orchestra, usually without a microphone. Singers work as soloists with a part of their own or as members of the chorus. @ opersin:work
Learning a part | Singers learn the music, the words and their meaning. Most operas are in Italian, French, German, English or Russian, so the text has to be translated and its pronunciation practised. Everything is sung by heart on the stage. A coach at the piano corrects notes, rhythm and language. @ opersin:work, opersin:fr-onp
Rehearsals | A production begins with staging rehearsals and separate musical rehearsals. In the last weeks both are brought together with the orchestra, for up to six hours a day. The conductor leads the music and the director the acting. @ opersin:work
Performance | Before the evening the singer warms up the voice, and costume and make-up are put on. On the stage the singer follows the conductor while moving and acting as rehearsed. Entrances and exits, props and changes of costume have to be exact. After the performance the voice needs rest. @ opersin:work, singer:voice
Chorus | Chorus singers have several works in preparation at the same time. A full-time chorus gives about 170 performances in a season. Some members also sing small solo parts. @ opersin:life, artbpay:nl-som
Soloists | A soloist is usually engaged for one part in one production. Parts are written for a type of voice: soprano and mezzo-soprano, tenor, baritone and bass. A cover learns the same part and has to be ready at every performance. In Philadelphia a cover receives at least half of the lowest fee for each of them. @ opersin:es-arts, opersin:uk-solt, opersin:us-hours
Concerts | Opera singers also appear with orchestras and choirs in oratorios and give song recitals. @ opersin:fr-troupe, opersin:nl-ntb, singer:pro-emp
Auditions | Singers present arias to opera houses, agents and juries. Houses ask for three to five arias in several languages, and the jury may choose which of them it hears. Choruses also test sight-reading and passages from the repertoire. @ opersin:fr-onp, opersin:fr-acad, opersin:fr-troupe, opersin:nl-free
Between productions | Free weeks are used for new parts, languages, lessons and auditions. The voice changes with age, and singers move to other parts in the course of their career. @ opersin:work, opersin:es-arts
Opera singer and neighbours | A singer in popular music works with a microphone and often writes songs. A performer in musicals sings with a microphone and dances as well. A choir singer in a concert choir does not act. @ singer:onet, singer:pro-emp, opersin:work''',
r'''9.30 | Light vocal exercises at home, then a page of Russian text with a dictionary. @ opersin:work
11.00 | Staging rehearsal. The singer has to climb a staircase during a long phrase and tries where to breathe. @ opersin:work
13.30 | Fitting in the costume workshop. The collar is too tight for the high notes. @ opersin:us-hours
14.30 | An hour with the coach at the piano on the part for next season. @ opersin:work
16.00 | Rest, a warm meal and no telephone calls. @ singer:voice
18.00 | Make-up and warm-up for the evening performance. @ opersin:work
19.30 | Performance of another opera, which is already in its fifth week. @ opersin:life
22.45 | Talk with the agent about an audition in Toulouse. @ opersin:fr-cap, opersin:path''',
r'''A classical voice matures late, so training takes longer than for most other professions in music. Many singers begin serious study only after school. @ opersin:es-arts, opersin:path
Conservatoire | Students have individual lessons every week, together with languages, acting, piano and theory. A bachelor's course takes three or four years and is usually followed by a master's degree. @ artbsch:uk-gs-mus, opersin:path
Opera course | Some schools have a separate course for opera. The diploma of the Royal Academy of Music in London takes two years and works like a small company. @ opersin:uk-ram
Opera studio | Large houses engage young singers for one or two seasons. They receive lessons, sing small parts and are paid. In Valencia women may be up to 30 years old and men up to 33. @ opersin:es-arts, opersin:fr-acad
Competitions and auditions | After the studies most American singers spend years with auditions and competitions. Small parts in regional houses come first. Some singers then stay with the chorus, and others go on as soloists. @ opersin:path
Through the chorus | Many choose a permanent place in a chorus. It asks for good sight-reading and a voice that blends with others. @ opersin:fr-cap, opersin:path
Costs | The training takes many years and a good deal of money. Opera studios are therefore valuable: they charge no fees and pay a monthly salary. @ opersin:path, opersin:fr-acad, opersin:es-arts''',
T.route([['School and\\\\ singing lessons'],['Conservatoire'],['Opera studio','Chorus,\\\\ freelance'],['Soloist','Permanent\\\\ chorus post']],None,'The usual route into opera.','opersin:path, opersin:es-arts, opersin:nl-free'),
T.tab('routes',[r'\loc{DNSP}, musician, singing & 3 years & \loc{baccalauréat}, competition @ artbsch:fr-dnsp, artbsch:fr-ps93',
r'bachelor classical music, singing & 4 years & \loc{havo}, videos, entrance exam @ artbsch:nl-cod-cl',
r'\loc{título superior de música}, singing & 4 years & \loc{Bachillerato} and specific test @ artbsch:es-rd631',
r'\loc{licenciatura}, singing, Porto & 3 years & practical and written tests @ artbsch:pt-esmae-p, artbsch:pt-lic',
r'\loc{bacharelado em música}, singing & 4 years & specific test and entrance exam @ artbsch:br-ufrgs-m, scideg:br-bio',
r'none found for opera & -- & -- @ artbsch:in-kala',
r'bachelor in music, Yogyakarta & 4 years & school record, national or own test @ artbsch:id-isi, artbsch:id-isi-all',
r'none found & -- & -- @ dev:sa-bach',
r'bachelor of music, then master & 4 + 2 years & recordings, audition @ artbsch:us-iu-mus, scideg:us-wisc',
r'bachelor of music, then opera course & 4 + 2 years & audition @ artbsch:uk-gs-mus, opersin:uk-ram']),
r'''Conservatoires | Schools take few singers each year. The school in Porto had three places for classical voice in 2026. In London the Guildhall School hears candidates for its opera course in two rounds with two arias each. A workshop in movement and drama belongs to it. @ artbsch:pt-esmae-v, opersin:uk-gsmd
Valencia | The opera studio looked for eight singers for 2026 to 2028, among them three sopranos and one bass. Candidates sent two videos and then sang in two rounds. @ opersin:es-arts
Paris | The Academy asks for five arias in three languages. The ensemble of soloists asks for four, and it gives contracts for one season that can be renewed twice. @ opersin:fr-acad, opersin:fr-troupe
A place in a chorus | Paris had three posts for low basses in the competition of February 2027. The candidates sing four arias, chorus passages by heart and a piece at sight. Toulouse had a single post for a second soprano. @ opersin:fr-onp, opersin:fr-cap
Barcelona | The chorus of the Liceu asks for a higher diploma and a video that shows the whole singer in one take. The recording may be six months old at most. @ opersin:es-liceu
State choirs in Spain | In 2026 the state offered six posts in its national choir and two for tenors in the theatre of the zarzuela. @ opersin:es-boe''',
T.tab('sel',[r'Chorus of the Paris opera & 3 posts for basses, three rounds (2027) @ opersin:fr-onp',r'Freelance chorus, Amsterdam & three arias in ten minutes @ opersin:nl-free',r'Opera studio, Valencia & 8 singers for two seasons @ opersin:es-arts',
r'ESMAE, Porto, classical voice & 3 places (2026) @ artbsch:pt-esmae-v',r'Choir in Curitiba, Brazil & 3 posts; video, then set works @ artbpay:br-icac-c',r'none found & -- @ artbsch:in-kala',
r'ISI Yogyakarta, all bachelors & 1,453 enrolled of 7,739 applicants (2024) @ artbsch:id-isi-all',r'none found & -- @ dev:sa-bach',r'Indiana University, music & recordings, then audition @ artbsch:us-iu-mus',r'Guildhall School, opera & two rounds of two arias @ opersin:uk-gsmd']),
r'''Permanent posts exist mainly in opera choruses, so the table shows them where it can. The French and British cells (\textsf{A}) are minimums of collective agreements. The Spanish ones (\textsf{S}) are the pay of an opera studio, without the sums for performances. The other <<NN>> cells (\textsf{E}) are estimates from nearby posts: an orchestra in the Netherlands and Portugal, a concert choir in Brazil, a state grant for artists in India. The American figure covers musicians and singers of all kinds. Famous soloists earn far more, and many freelance singers less. @ artbpay:fr-lyr, opersin:uk-calc, opersin:es-calc, opersin:nl-est, opersin:pt-est, opersin:br-est, opersin:in-est, opersin:us-est''',
'an opera singer in a chorus or studio',
r'''Soloists in France | The agreement sets \eur{2626.66} a month for a soloist, \eur{2870.08} on short contracts and \eur{165.93} for a single performance. @ artbpay:fr-lyr
Young singers | The Academy in Paris pays \eur{2300} a month. In Valencia the \eur{1600} a month are increased by \eur{100} or \eur{200} for each performance in the main hall. @ opersin:fr-acad, opersin:es-arts
A performance in the Netherlands | The union recommended \eur{594} for a soloist with a small opera company in 2023 and \eur{223} for a rehearsal. The large companies pay more. @ opersin:nl-ntb
A performance in Britain | Guest singers receive at least \gbp{330.96}, and \gbp{116.23} for being ready as a cover. A permanent singer has at least \gbp{482.06} a week. @ opersin:uk-solt
Concert choir in the United States | In Los Angeles a chorus singer had at least \usd{249.68} for a concert and \usd{57.15} for an hour of rehearsal in the season 2025--26. @ artbpay:us-lamc
Chorus in Toulouse | The call of 2026 offered \eur{2300} a month or more, which is above the minimum of the agreement. @ opersin:fr-cap, artbpay:fr-lyr''',
r'''Hours | Evenings, weekends and holidays are working time. In Philadelphia soloists may rehearse at most 36 hours a week and six hours a day. @ opersin:life, opersin:us-hours
Acting and movement | Singers rehearse on stairs and sloping stages, in heavy costumes and wigs. American contracts set rest periods between rehearsal, make-up and performance. @ opersin:us-hours, opersin:work
Travel | Successful soloists are away from home for up to ten months a year. Chorus singers mostly stay in one city. @ opersin:life
Voice and health | A cold can mean a cancelled performance. Singers drink enough, do not smoke and rest when they are hoarse. Nodules on the vocal folds are a known risk. @ singer:voice
Pressure | Soloists audition again and again, also with a long career. In a competition such as the one in Paris a singer can be stopped after a few bars, and only the best reach the third round. @ opersin:path, opersin:fr-onp
Insecure income | Freelance singers are paid by the performance, and many teach as well. @ opersin:nl-ntb, singer:pro-hours''',
T.mp(['Student','Opera studio','Small parts','Leading parts'],['Permanent\\\\ chorus post','Concert\\\\ singer','Singing\\\\ teacher','Stage\\\\ direction'],2,'Common moves. Dashed: other forms of work.','opersin:path, singer:pro-leads'),
r'''Larger parts | Singers move from small to leading parts, and from regional companies to the more famous houses. Each successful production can bring the next and better engagement. Contacts with conductors, directors and agents matter as much as auditions. @ opersin:path, opersin:nl-ntb
Ensemble | Some houses employ soloists for a season or longer. In Paris the members of the ensemble sing leading and small parts and learn others as covers. @ opersin:fr-troupe
Chorus | A permanent chorus post offers a monthly salary and holidays. In France the minimum rises from \eur{2165.00} to \eur{2502.33} after 15 years. @ artbpay:fr-lyr, opersin:path
Teaching | Many singers teach at music schools and conservatoires, beside the stage or after it. @ singer:pro-hours, singer:pro-leads
Other work in the theatre | Singers with experience also become conductors, producers or managers, or they found an ensemble of their own. Others go into music education or administration. @ singer:pro-leads''',
r'''Singer | performs songs in popular and other styles.
Orchestral musician | plays in the pit and in concerts.
Conductor | leads the singers and the orchestra.
Actor | performs spoken parts.
Instrument teacher | teaches singing and instruments.''')
