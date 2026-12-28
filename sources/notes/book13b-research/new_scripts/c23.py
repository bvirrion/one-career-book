from career import *; import tex as T, sys
if 'nosh' not in sys.argv:
    shared('pay',[
('NL-ACCT-JAZZ','Platform ACCT, fair practice for composers and performing musicians in jazz, world and contemporary, 2024 (Boekman catalogue)','https://catalogus.boekman.nl/pub/TarievenComponistenMusiciJazzWorld2024.pdf'),
('NL-ACCT-POP','Platform ACCT, Fair Pop Pilot, summary, 2025 (Kunstenbond)','https://kunstenbond.nl/wp-content/uploads/2025/01/FAIR-POP-PILOT-7-pager.pdf'),
],[
('nl-jazz','Netherlands, survey and advice 2024, jazz, world and contemporary music: 63 concerts a year on average, 11 hours 20 minutes for each with preparation, travel and sound check, 226 a concert received in 2023; nearly all have a mixed practice, often with teaching. Advised hourly pay for an employee of 36 hours a week by stage of career: starting 9.32, upcoming 13.27, mid-career 19.59, recognised 25.69; advised fee for the self-employed 201.74; 287.30; 424.09; 556.13 a concert, without travel; for a band leader 406.77 instead of 287.53 (40-hour base); 13,774 a year from concerts on average; 4 hours 42 minutes more a concert for the leader, 2 hours 20 minutes of administration for each musician','13.27; 19.59; 25.69; 226; 63','EUR an hour; EUR; concerts a year','NL-ACCT-JAZZ'),
('nl-pop','Netherlands, pilot at eight pop venues, 2024: fair fee set at 284 a person and concert in stage 1 and 456.50 in stage 2, plus travel and technical costs; venues had paid on average 161 a person for the shows of starting acts and 327 for the next stage','284; 456.50; 161; 327','EUR a concert','NL-ACCT-POP'),
])
c=C('musician','musici',23,'musicians','SOC 27-2042; ISCO-08 2652; ROME L1202; CBO 2627-10','')
c.source('UK-PRO-MUS','Prospects (Graduate Futures Institute and Jisc), musician','https://www.prospects.ac.uk/job-profiles/musician')
c.source('UK-NCS-MUS','National Careers Service, musician','https://nationalcareers.service.gov.uk/job-profiles/classical-musician')
c.source('US-ONET-MUS','O*NET OnLine, 27-2042.00, musicians and singers','https://www.onetonline.org/link/details/27-2042.00')
c.source('US-BERK-SI','Berklee College of Music, careers, session musician','https://www.berklee.edu/careers/roles/session-instrumentalist')
c.source('US-BERK-TM','Berklee College of Music, careers, touring musician','https://www.berklee.edu/careers/roles/touring-musician')
c.source('UK-MU-PIT','Musicians\' Union, guide for musicians who want to get into theatre','https://musiciansunion.org.uk/working-performing/theatre-work/navigating-the-pit-a-practical-guide-for-musicians-who-want-to-get-into-theatre')
c.source('UK-MU-SESS','Musicians\' Union, working as a recording session musician','https://musiciansunion.org.uk/working-performing/recording-and-broadcasting/working-as-a-recording-session-musician')
c.source('UK-HSE-SND','Health and Safety Executive, Sound advice: control of noise at work in music and entertainment','https://www.hse.gov.uk/pubns/books/hsg260.htm')
r=c.row
r('onet','United States, O*NET: plays one or more instruments as soloist or member of a band; specialises in a family of instruments or a kind of music; practises, sight-reads, memorises; improvises, transposes; records and broadcasts; auditions; promotes the own music; teaches; directs bands; composes and arranges','list','text','US-ONET-MUS')
r('pro-job','United Kingdom, Prospects: practises, prepares for auditions, looks after, sets up and tunes the instrument and other equipment, arranges its transport; demos, social media, agents and record companies; fees and accounts; gigs and tours arranged alone or by a manager; educational work','list','text','UK-PRO-MUS')
r('pro-hours','United Kingdom, same page: no regular pattern; rehearsals by day, performances in the evening, studio sessions late; time away on tour; many are self-employed and combine teaching, writing and touring; no fixed ladder; criticism and rejection to be accepted; royalties if the music is registered with PPL or PRS','rule','text','UK-PRO-MUS')
r('pro-route','United Kingdom, same page: no degree needed outside classical music; most start at an early age, graded exams; conservatoires by audition; bands and work as a solo artist; auditions through recommendations','rule','text','UK-PRO-MUS')
r('pro-emp','United Kingdom, same page: bands, backing groups, solo work; holiday camps, cruise ships, theatre companies, army, air force and marines bands; usually another job and part-time playing until success','list','text','UK-PRO-MUS')
r('pro-leads','United Kingdom, same page: composer, conductor, own ensemble, music education, administration, producer, manager, writer, record company','list','text','UK-PRO-MUS')
r('ncs','United Kingdom, careers service: 34 to 36 hours a week, variable; evenings, weekends, public holidays, away from home; physically and emotionally demanding; talent competitions, festivals and events to become known','34-36','hours a week','UK-NCS-MUS')
r('berk-ses','United States, Berklee, session musician: learns parts from charts, mock-ups or full scores, sight-reads, improvises from a spoken description; records in few takes, since studio time is expensive; most have a conservatory or university education; mostly independent contractors in the large music cities; may be taken on tour by recording artists; about 400 USD for a union session of three hours','400; 3','USD; hours','US-BERK-SI')
r('berk-tour','United States, Berklee, touring musician: a day of drive, load-in, sound check and concert; hired by audition by a band or artist, seldom without experience on tour; the strain can lead to conflicts in the group','list','text','US-BERK-TM')
r('pit','United Kingdom, union guide to theatre bands: chair players and deputies who replace them; a deputy sits beside the player during a show and takes notes; sight-reading, several styles, often several instruments; follows the musical director, little room for improvisation, the same notes eight times a week; musicians are engaged by a fixer; an assistant musical director often plays in the band, conducts at least one show a week and is paid more; the musical director leads cast and band; regular income that can last years','8','shows a week','UK-MU-PIT')
r('sess','United Kingdom, union: session musicians play on recordings or concerts without being the featured artist, for films, television, advertisements, games and albums; paid by the session through a contractor; further fees when a recording is used again','rule','text','UK-MU-SESS')
r('noise','United Kingdom, health and safety authority: since 2008 rules protect workers in music and entertainment from excessive noise; guidance for concert halls, theatres, amplified venues, pubs, clubs and studios; hearing damage is irreversible','2008','year','UK-HSE-SND')
r('uk-calc','Calculation from artbpay:uk-mu and artbpay:uk-mu-res, 52 weeks: subsidised theatre 663.54 = 34,504.08; commercial theatre 735.66 = 38,254.32; resident musician 936.89 = 48,718.28','34504.08; 38254.32; 48718.28','GBP a year','B13B-SHARED')
r('nl-calc','Calculation from artbpay:nl-jazz, 36 hours a week, 52 weeks (1,872 hours): 13.27 = 24,841.44; 19.59 = 36,672.48; 25.69 = 48,091.68','24841.44; 36672.48; 48091.68','EUR a year','B13B-SHARED')
r('br-est','Estimate, Brazil: median and highest quarter of the wages at hiring in 56 contracts (artbpay:br-cg-mus)','1621; 5009','BRL a month','B13B-SHARED')
r('pt-est','Estimate, Portugal: general scale of public posts (scipay:pt-ts), positions 1, 1, 2 and 2; no pay of band musicians found','1499.15; 1499.15; 1762.31; 1762.31','EUR a month','B13B-SHARED')
c.pay('fr',[2856.24,2856.24,3049.15,3123.31],'month',12,2026,'A',['artbpay:fr-mus']*2+['artbpay:fr-prv-song','artbpay:fr-mus'],'Agreements of subsidised and private companies: permanent post in current music, then a musical, then short contracts.')
c.pay('nl',[24841.44,36672.48,36672.48,48091.68],'year','',2024,'G','nl-calc artbpay:nl-jazz','Hourly pay advised for jazz and world music by stage of career, 36 hours a week all year; price level of 2024.')
c.pay('es',[1398.89,1398.89,1398.89,2020.61],'month',14,2026,'A','artbpay:es-venue','Agreement of the entertainment venues: instrumentalist, then soloist; 14 payments.')
c.pay('pt',[1499.15,1499.15,1762.31,1762.31],'month',14,2026,'E','pt-est scipay:pt-ts','Public posts with a degree, assumed for a state ensemble; 14 payments.',['position 1 assumed','position 1 assumed','position 2 assumed','position 2 assumed'])
c.pay('br',[1621,1621,5009,5009],'month',13,2026,'E','br-est artbpay:br-cg-mus','Musicians hired in September 2026 on formal contracts, many of them part-time.',['median at hiring','median at hiring','highest quarter','highest quarter'])
c.pay('in',[10000,10000,10000,15000],'month',12,2026,'S','artbpay:in-gsp','State grant for groups of dance, music and theatre: artist, then guru.')
c.idn('3a','assumed for a cultural centre with a bachelor\'s degree')
c.sa(5,'assumed for a public music group')
c.us('artbpay:us-lw-mus',20.35,47.80,'hour','musicians and singers')
c.pay('uk',[34504.08,38254.32,48718.28,48718.28],'year','',2026,['A','A','G','G'],['uk-calc artbpay:uk-mu']*2+['uk-calc artbpay:uk-mu-res']*2,'Theatre musicians, union agreements, 52 weeks: subsidised, then commercial; then the rate the Musicians\' Union recommends for a resident musician.')
c.save()
T.people('musician','musicians','practises every day; good ear and rhythm; easy to travel with',T.oc(84,54,58,56,58),103,107)
T.prompt('musician','musician-club-stage','''A small music club in the early evening before the doors open: a bass player, a woman of about thirty-five of Latin American origin with short dark hair, in a grey shirt and black trousers, tunes an electric bass guitar on a low stage. Behind her a man of about sixty with a white beard adjusts a drum kit. Cables, two amplifiers and a microphone stand are on the stage, empty chairs in front of it. Soft side light; no readable text and no logo.''')
T.write('musician','Musician',23,c.codes,'musician-club-stage','Two musicians prepare their instruments before a concert.',
'''The job | Plays one or more instruments in bands, theatres and studios. @ musici:onet
Route in | Lessons from an early age and playing in groups; a conservatoire for many studio and theatre jobs. @ musici:pro-route, musici:berk-ses
Licence | None. @ musici:pro-route
Pay | Employees: <<PAY>>. @ musici:id-est-0, musici:us-est
Hours | Practice and rehearsals by day, concerts in the evening and at weekends. @ musici:pro-hours, musici:ncs
Status | Mostly self-employed, often with a second job as a teacher. @ musici:pro-hours, artbpay:nl-jazz''',
'''A musician plays an instrument for an audience or for a recording. This chapter covers bands, jazz, theatre bands, studio work and dance or wedding music. The orchestra has its own system of posts and auditions and is described in a separate chapter. @ musici:onet, musici:berk-ses
Practice | Daily practice keeps the fingers, the breath and the ear in form. New pieces are learned from notes, chord charts or recordings. Difficult passages are repeated many times before a concert. @ musici:onet, musici:pro-job
Style and improvisation | Most musicians specialise in one family of instruments or one kind of music. Jazz and many forms of popular music leave room to improvise. The player then invents a melody or an accompaniment that fits the harmony. Songs are also transposed to another key to suit a singer. @ musici:onet
Concerts | A single concert takes a full working day. In a Dutch survey of jazz and world musicians it cost 11 hours and 20 minutes with preparation, travel and sound check. The same musicians gave 63 concerts a year on average. Most of these groups are small. @ artbpay:nl-jazz
On tour | A day on tour consists of the drive, the unloading, the sound check and the concert. The group is together for days or weeks. Conflicts between the players are common, so bands look for people who are flexible and easy to work with. @ musici:berk-tour
Studio | Session musicians play on recordings by other artists, for films, games and advertisements. Some receive the notes days before, others read them for the first time at the microphone. Studio time is expensive, so a part should be right after a few takes. Payment is by the session. @ musici:berk-ses, musici:sess
Theatre band | Musicals run with the same players for months or years. The band follows the musical director and plays the same notes eight times a week. A woodwind player may have to change between clarinet, saxophone and flute. Deputies replace a player who is away. @ musici:pit
Private functions, hotels and ships | Bands also play at weddings and company parties. The British union asks for \\gbp{222.88} a musician for such an evening of up to four hours. Hotels, holiday centres and cruise ships engage musicians for a season. The armed forces also keep professional bands. @ artbpay:uk-mu-gig, artbpay:uk-mu-res, musici:pro-emp
Instruments and transport | Musicians tune and maintain their instruments and set up amplifiers and cables. Large instruments need a car or a van. British theatre rates include a fee for carrying them and a supplement for each additional instrument. @ musici:pro-job, artbpay:uk-mu
Business | Self-employed musicians look for concerts, agree fees and send invoices. In the Dutch survey this took more than two hours for each concert. A band leader spends almost five hours more. @ artbpay:nl-jazz, musici:pro-job
Musician and neighbours | The orchestral musician has a permanent post in a large ensemble. The composer writes the music, and the arranger adapts it for the group. The live sound engineer controls the sound in the hall. The producer directs the recording. @ musici:onet, musici:pro-leads, artbpay:nl-ork''',
'''10.00 | A freelance guitarist practises for two hours. Scales come first, then the four new pieces for the evening. @ musici:onet, musici:pro-job
12.30 | Invoices for two concerts are written. A venue asks for a date in spring, and the band agrees by telephone. @ musici:pro-job, artbpay:nl-jazz
14.00 | A pupil has a lesson of 45 minutes. A chord change is practised slowly. @ musici:pro-hours
15.30 | The van is loaded with guitars, amplifier and drums. The drive to the next city takes an hour and a half. @ musici:berk-tour
17.30 | The equipment is set up, and the guitar is tuned. During the sound check the guitar is too loud in the monitor and is turned down. @ musici:berk-tour, musici:pro-job
20.30 | The band plays two sets of 45 minutes. In one piece the solo is improvised, and the singer asks for one more song at the end. @ musici:onet
23.00 | The equipment goes back into the van. The musicians reach home after one o'clock. @ musici:berk-tour, musici:pro-hours''',
'''No diploma is required for most of this work. Musicians are chosen by their playing, which is heard at an audition, on a recording or on stage. Most session musicians have nevertheless studied, because they have to read music fluently. @ musici:pro-route, musici:berk-ses
Early start | Most musicians began as children with private lessons or at a music school. Graded exams, music theory and the first band follow. France recommends a diploma of a regional conservatoire before the entrance competition of a higher school. @ musici:pro-route, artbsch:fr-dnsp
Conservatoire or university | Courses in jazz, pop or classical performance last three or four years. The main instrument is taught in individual lessons. Improvisation, harmony, ear training and work in the studio are added. Students also form groups and play in concerts of the school. @ artbsch:uk-gs-mus, artbsch:us-berk, artbsch:nl-cod-pop
Classical Indian music | The diploma of the Kalakshetra Foundation in Chennai has the veena, the violin, the flute and the mridangam among its main subjects. It lasts four years. @ artbsch:in-kala
Bands and small venues | Many musicians gain experience in bands and as solo artists before they are paid. Festivals and competitions make a group known. A second job is usual in the first years. @ musici:pro-route, musici:ncs, musici:pro-emp
Deputy work | In theatre bands many begin as deputies. The newcomer sits beside the regular player during a show and marks the notes. When that player is away, the deputy takes the chair. The work is regular and can last for years if the show is a success. @ musici:pit
Moving between countries | Tours and work on ships cross borders. Berklee holds auditions online as well as on site, with equal weight. The course in Rotterdam is taught in English and has an online test for applicants from outside Europe. @ artbsch:us-berk, musici:pro-emp, artbsch:nl-cod-pop''',
T.route([['Lessons and\\\\ school groups'],['Conservatoire,\\\\ jazz or pop','Own band and\\\\ small venues','Deputy in a\\\\ theatre band'],['Recommendations,\\\\ auditions'],['Bands, studio,\\\\ theatre']],None,'Common routes to work as a musician.','musici:pro-route, musici:pit, musici:berk-ses'),
T.tab('routes',['\\loc{DNSP de musicien}, current music or jazz & 3 years & \\loc{bac}, entrance competition @ artbsch:fr-dnsp, artbsch:fr-bfc, artbsch:fr-ps93',
'\\loc{bachelor} pop or jazz & 4 years & videos, practical and theory test @ artbsch:nl-cod-pop, scideg:nl-ba',
'\\loc{título superior de música}, performance & 4 years & \\loc{Bachillerato} and specific test @ artbsch:es-rd631',
'\\loc{licenciatura} in jazz or in instrument & 3 years & practical and written test @ artbsch:pt-esmae-p, artbsch:pt-lic',
'\\loc{bacharelado} in popular music & 4 years & recorded test, then entrance exam @ artbsch:br-ufrgs-m, scideg:br-bio',
'diploma in Carnatic music, instrument & 4 years & secondary diploma, up to 25 years @ artbsch:in-kala',
'bachelor in music, Yogyakarta & 4 years & school record, national or own test @ artbsch:id-isi, artbsch:id-isi-all',
'none found & -- & -- @ dev:sa-bach',
'bachelor of music & 4 years & audition and interview @ artbsch:us-berk, scideg:us-wisc',
'bachelor of music, jazz & 4 years & audition @ artbsch:uk-gs-mus, musici:pro-route']),
'''France | A candidate for current music brings a project of 15 minutes and plays at least one original piece. Ten minutes are given to prepare a version of an extract set by the jury. The jazz section near Paris tests improvisation and the ear. @ artbsch:fr-bfc, artbsch:fr-ps93
Porto | The jazz course has 16 places in 2026/27, shared among all instruments. Applicants take a practical test and a written test of general musical knowledge. @ artbsch:pt-esmae-v, artbsch:pt-esmae-p
Rotterdam | The pop course selects by a musical CV and three videos. Those who pass take a practical test, a theory test and an interview. Suitable candidates may be put on a waiting list. @ artbsch:nl-cod-pop
Boston | Berklee hears a prepared piece of any style. Improvisation, sight-reading and ear training follow. @ artbsch:us-berk
London | The Guildhall School gives at least 30 individual lessons a year. Jazz students play in small groups, a jazz orchestra and a big band. @ artbsch:uk-gs-mus
After the course | There is no fixed ladder. In the Dutch survey nearly all musicians combined concerts with teaching or another job. Work often comes through recommendations by other musicians. @ musici:pro-hours, artbpay:nl-jazz, musici:pro-route''',
T.tab('sel',['École supérieure, Bourgogne-Franche-Comté & stage project of 15 minutes @ artbsch:fr-bfc','Codarts, Rotterdam, pop & limited places, waiting list @ artbsch:nl-cod-pop','Higher schools of music & specific entrance test @ artbsch:es-rd631',
'ESMAE, Porto, jazz & 16 places @ artbsch:pt-esmae-v','Universidade de São Paulo, music & 50 places @ artbsch:br-usp','Kalakshetra Foundation, Chennai & interview, aptitude and medical test @ artbsch:in-kala',
'ISI Yogyakarta, all bachelors & 1,453 enrolled of 7,739 applicants (2024) @ artbsch:id-isi-all','none found & -- @ dev:sa-bach','Berklee College of Music, Boston & audition in four parts @ artbsch:us-berk','Guildhall School, London, jazz & audition @ artbsch:uk-gs-mus']),
'''Gross pay of a musician with work all year. Most musicians are paid by the concert and earn less: the Dutch survey found \\eur{13774} a year from concerts on average. The French, Spanish and first British cells come from collective agreements. The Dutch cells turn an advised hourly pay into a year of 1,872 hours. The later British cells are a weekly rate recommended by the union, multiplied by 52. <<NN>> cells (\\textsf{E}) are estimates. @ artbpay:nl-jazz, musici:nl-calc, musici:uk-calc''',
'a musician with work all year',
'''Netherlands | Jazz and world musicians received \\eur{226} a concert on average in 2023. The advised fee is \\eur{287.30} for a musician at the beginning and \\eur{556.13} for a recognised one. In a trial at eight pop venues the fair fee was set at \\eur{284} and \\eur{456.50}. @ artbpay:nl-jazz, artbpay:nl-pop
France | Subsidised companies pay at least \\eur{166.75} a concert, and \\eur{118.09} in halls with fewer than 300 seats. A permanent post in current music has \\eur{2856.24} a month. @ artbpay:fr-mus
Britain | A musician in a theatre band has at least \\gbp{663.54} to \\gbp{735.66} a week. A second instrument adds ten per cent. The union recommends \\gbp{167.16} a person for an evening in a pub or club. @ artbpay:uk-mu, artbpay:uk-mu-gig
United States | Half of the employed musicians and singers earned less than \\usd{47.80} an hour in 2025, and a tenth more than \\usd{132.56}. A union recording session of three hours pays about \\usd{400}. @ artbpay:us-lw-mus, musici:berk-ses
Brazil | Of 56 musicians hired on formal contracts in September 2026, half received less than \\brl{1621} a month. The highest tenth began above \\brl{13500}. @ artbpay:br-cg-mus
India | The public broadcaster pays \\inr{25000} for a national programme to a regionally popular artist and \\inr{5000} to an upcoming one. @ artbpay:in-pb-mus''',
'''Hours | Rehearsals and lessons fill the day, concerts the evening. Weekends and public holidays are normal working days. @ musici:pro-hours, musici:ncs
Hearing | Amplified music can damage the hearing for good. British noise rules have covered music and entertainment since 2008. @ musici:noise
Body and nerves | The British careers service describes the work as physically and emotionally demanding. Musicians also have to accept criticism and refusals. @ musici:ncs, musici:pro-hours
Travel | Tours bring days on the road and weeks away from home. The strain can lead to conflicts in the group. @ musici:berk-tour
Income | Income depends on the number of concerts. A second activity, most often teaching, makes it more even. Royalties and fees for the repeated use of a recording can be added, if the music is registered. @ musici:pro-hours, musici:sess, artbpay:nl-jazz''',
T.mp(['Deputy or\\\\ band member','Session or\\\\ touring musician','Band leader or\\\\ solo artist'],['Instrument\\\\ teacher','Composer or\\\\ arranger','Music producer','Artist manager'],1,'Common moves. Dashed: neighbouring fields.','musici:pro-leads, musici:pit, musici:berk-ses'),
'''Band leader | A band leader chooses the music, hires the players and deals with the venues. The Dutch advice sets the fee at about 1.4 times that of a band member. @ artbpay:nl-jazz
Musical director | An experienced theatre musician can become assistant musical director. The assistant usually plays in the band, conducts at least one show a week and has a supplement. The musical director leads the band and the cast. @ musici:pit
Teaching | Teaching gives a regular income and is combined with concerts by many. Public music schools often ask for a degree or a teaching diploma. @ musici:pro-hours, artbpay:nl-jazz, artbsch:fr-dnsp
Writing and recording | Musicians who compose or arrange earn royalties when their work is played. Others move into the studio as producers or into management and record companies. @ musici:pro-leads, musici:pro-hours''',
'''Singer | performs with the voice, alone or with a band.
Orchestral musician | plays in an orchestra with a permanent post.
Instrument teacher | teaches children and adults to play.
Sound engineer | records and mixes music and speech.''')
