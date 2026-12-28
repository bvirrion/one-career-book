from career import *; import tex as T, sys
c=C('dj','dj',32,'DJs','SOC 27-2091; ISCO-08 2656; SOC 2020 3413; ROME L1101; CBO 3741-45','')
S=c.source; r=c.row
S('US-ONET-DJ','O*NET OnLine, 27-2091.00, disc jockeys, except radio','https://www.onetonline.org/link/details/27-2091.00')
S('US-ONET-DJW','O*NET OnLine, national wages, 27-2091.00','https://www.onetonline.org/link/localwages/27-2091.00')
S('UK-NCS-DJ','National Careers Service, DJ','https://nationalcareers.service.gov.uk/job-profiles/dj')
S('UK-HSE-EV','Health and Safety Executive, noise at events','https://www.hse.gov.uk/event-safety/noise.htm')
S('IE-HSA-NOM','Health and Safety Authority, Ireland, The Noise of Music','https://www.hsa.ie/eng/Publications_and_Forms/Publications/Occupational_Health/The_Noise_of_Music.pdf')
S('FR-RNCP28717','France compétences, animateur musical et scénique (RNCP 28717)','https://certifpro.francecompetences.fr/api/fiches/downloadAncFormat/4099')
S('FR-CIF83192','Réseau des Carif-Oref, DJ producteur de musiques actuelles, sheet 83192','https://www.intercariforef.org/certification/83192/printable/customprint')
S('ES-RD-556','Spain, Real Decreto 556/2012, title of Técnico en Vídeo Disc-jockey y Sonido','https://www.boe.es/boe/dias/2012/04/18/pdfs/BOE-A-2012-5239.pdf')
S('NL-CVA-AEMA','Conservatorium van Amsterdam, Electronic Music (AEMA)','https://www.conservatoriumvanamsterdam.nl/studie/aema/')
S('NL-CVA-AEMAX','The same, entrance examination','https://www.conservatoriumvanamsterdam.nl/en/application-and-admission/entrance-exams/aema-entrance-exam/')
r('tasks','United States, O*NET, tasks: works the controller, players, mixer and microphone; talks with clients or owners about music, times and guests; keeps the event on schedule; collects payments; writes contracts and invoices; sets up audio and video equipment and checks the sound; chooses music by the mood of the crowd; makes playlists and listens to new music; mixes, cuts and samples; accepts requests; lights, fog and laser; party games; advertising','list','text','US-ONET-DJ')
r('work','United States, same page, share of DJs: extremely competitive 40 %, highly 36 %, moderately 20 %; fewer than 40 hours in a typical week 72 %, 40 hours 20 %; loud or distracting sound every day 20 %, every week 32 %; irregular schedule 60 %, seasonal 24 %, regular 16 %','40; 36; 20; 72; 20; 20; 32; 60; 24; 16','%','US-ONET-DJ')
r('us-lwp','United States 2025, disc jockeys except radio, an hour: 10th percentile 13.50; 25th 16.91; median 21.61; 75th 37.50; 90th 60.17','13.50; 16.91; 21.61; 37.50; 60.17','USD an hour','US-ONET-DJW')
r('ncs-tasks','United Kingdom, careers service, club DJ: plays and mixes music in clubs and bars, chooses it by the audience and the policy of the venue, controls lights and visual effects, makes loops, adds samples and effects, works with an MC, streams or records sets; radio DJ: selects music, speaks, talks with listeners and guests, keeps the time, works the studio, prepares scripts and playlists with the producer','list','text','UK-NCS-DJ')
r('ncs-route','United Kingdom, same page: college course in music technology or media, short workshops, own practice; student, community, hospital and internet radio; parties, weddings, charity events; help for an experienced DJ; mixes on streaming sites; direct contact with bars and clubs with a demo that fits their music','list','text','UK-NCS-DJ')
r('ncs-life','United Kingdom, same page: events, festival sites, venues, studio; hot, noisy, frequent travel; freelance; later music production, promotion of events, work for a label or an own one, production at a radio station, television','list','text','UK-NCS-DJ')
r('noise','Ireland, health authority: DJs are exposed to 95 to 100 dB(A); dance floors often over 100; though they work less than twenty hours a week, a daily exposure of 96 dB(A) was found; risk to hearing from 85 dB(A); no worker may be exposed to more than 87 dB(A) on average, hearing protection counted','95-100; 100; 20; 96; 85; 87','dB(A); hours','IE-HSA-NOM')
r('hse','United Kingdom, events: average sound in the audience at most 107 dB(A), advice to warn the audience from 96','107; 96','dB(A)','UK-HSE-EV')
r('fr-ams','France, title animateur musical et scénique, former certificate of a holiday-centre association (level 5): preparation of evenings, music and voice, light and video, running a business; jobs: resident DJ, light jockey, organiser of evenings, artistic director; discotheques, bars, holiday clubs, events; also upkeep of the equipment, advertising and booking of guest artists','5','level','FR-RNCP28717')
r('fr-djp','France, title DJ producteur de musiques actuelles (level 5, archived): performance, own tracks and remixes, sound design, mixing, mastering, business side; work in clubs, bars, hotels, radio, studios, private and commercial events','5','level','FR-CIF83192')
r('es-rd','Spain, técnico en vídeo disc-jockey y sonido, intermediate vocational level, 2,000 hours: musical and visual shows live, and recording, live mixing and playback of sound; jobs: disc jockey, video jockey, light jockey, sound assistant in television, microphone operator','2000','hours','ES-RD-556')
r('es-rights','Spain, same decree: the DJ keeps the catalogue of music and pictures up to date, respects the rules of intellectual property and uses proper channels to obtain them','text','text','ES-RD-556')
r('es-live','Spain, same decree: the DJ mixes music, still and moving pictures live, following the plan, and changes it by the reaction of the audience in the room','text','text','ES-RD-556')
r('es-next','Spain, same decree: the title gives access to every kind of baccalaureate, and by a test or a course to the higher vocational titles of the same family','list','text','ES-RD-556')
r('ncs-skills','United Kingdom, careers service: understands how people react, works well under pressure, accepts criticism, uses the own initiative, attention to detail, knowledge of broadcasting and streaming, computer skills','list','text','UK-NCS-DJ')
r('nl-aema','Netherlands, Amsterdam, associate degree in electronic music for producers, DJs and musicians, two years, in English: mixing, sound design, remixing, stage performance, promotion','2','years','NL-CVA-AEMA')
r('nl-aemax','Netherlands, same course, admission: havo or intermediate music diploma; three own tracks, a video that explains one of the projects, letter of motivation, a DJ set of at most ten minutes if wished; then an audition day in March','3; 10','tracks; minutes','NL-CVA-AEMAX')
r('fr-est','Estimate, France: technical posts in private theatres up to 200 seats, 201 to 500 and over 500 (artbpay:fr-prv), from September 2026: entry the sound technician in the small houses, then the sound operator by size; no pay of DJs in our sources','2027.83; 2218.93; 2405.49; 2927.23','EUR a month','B13B-SHARED')
r('nl-est','Estimate, Netherlands: scale V, technicians of the theatre companies (artbpay:nl-td), as a salaried neighbour','2897; 3075-3164; 3342; 3802','EUR a month','B13B-SHARED')
r('pt-est','Estimate, Portugal: announcer and presenter of the public broadcaster, levels 15, 15, 15 and 17 (artbpay:pt-rtp-jobs, pt-rtp-step), 2022','1067.50; 1128.50','EUR a month','B13B-SHARED')
r('br-est','Estimate, Brazil: sound technicians at hiring (artbpay:br-cg-snd): lowest tenth, lowest quarter, median, highest quarter; the DJ has no page of its own in the source','1667; 2110; 2750; 3495','BRL a month','B13B-SHARED')
r('in-est','Estimate, India: compere booked by public television, 84 assignments a year (artbpay:in-ddanchor), then an anchor of grade III (artbpay:in-anchor)','21000; 35000','INR a month','B13B-SHARED')
r('uk-est','Estimate, United Kingdom, from artbpay:uk-mu-gig, recommended fee for a musician in a club up to three hours, 167.16: three evenings a week in 52 weeks 3 x 52 x 167.16 = 26,076.96; from 5 years four evenings 4 x 52 x 167.16 = 34,769.28; the numbers of evenings are assumed, costs are not deducted','26076.96; 34769.28','GBP a year','B13B-SHARED')
c.pay('fr',[2027.83,2218.93,2405.49,2927.23],'month',12,2026,'E','fr-est artbpay:fr-prv','Sound posts in private theatres.',['sound technician','sound operator, small house','sound operator, medium house','sound operator, large house'])
c.pay('nl',[2897,(3075,3164),3342,3802],'month',12,2026,'E','nl-est artbpay:nl-td','Technicians of the theatre companies; holiday pay left out.','technician\'s scale assumed')
c.pay('es',[26112.53,26112.53,30464.62,30464.62],'year','',2026,'A','artbpay:es-venue','Agreement of the entertainment venues: resident disc jockey, then disc jockey.')
c.pay('pt',[1067.50,1067.50,1067.50,1128.50],'month',14,2022,'E','pt-est artbpay:pt-rtp artbpay:pt-rtp-jobs artbpay:pt-rtp-step','Announcer of the public broadcaster, amounts of 2022.',['level 15 assumed','level 15 assumed','level 15 assumed','level 17 assumed'])
c.pay('br',[1667,2110,2750,3495],'month',13,2026,'E','br-est artbpay:br-cg-snd','Sound technicians, wages at hiring.',['lowest tenth','lowest quarter','median','highest quarter'])
c.pay('in',[21000,21000,35000,35000],'month',12,2026,'E','in-est artbpay:in-ddanchor artbpay:in-anchor','Compere, then anchor of public television.',['84 assignments a year','84 assignments a year','anchor, grade III','anchor, grade III'])
c.idn('2a','assumed for a public venue')
c.sa(3,'assumed for a public leisure venue')
c.us('us-lwp' if False else 'dj:us-lwp',13.50,21.61,'hour','disc jockeys, radio excluded')
c.pay('uk',[26076.96,26076.96,34769.28,34769.28],'year','',2026,'E','uk-est artbpay:uk-mu-gig','Fees for evenings in clubs, before costs.',['three evenings a week','three evenings a week','four evenings a week','four evenings a week'])
c.save()
T.people('dj','DJs','reads the mood of a crowd; likes the night; sells the own work',T.oc(74,42,72,55,48),100,102)
T.prompt('dj','club-booth','''A DJ booth in a mid-sized club during the evening: a woman of about thirty of South Asian origin with headphones over one ear and small earplugs turns a knob on a mixer between two players. Behind the booth dancers are visible as dark shapes under violet and amber light. A water bottle and a small lamp stand beside the equipment. No logos, no text on the equipment.''')
T.write('dj','DJ',32,c.codes,'club-booth','A DJ mixes two tracks in a club.',
r'''The job | Chooses, mixes and plays recorded music for an audience. @ dj:tasks, dj:ncs-tasks
Route in | Own practice, small events and online mixes; some take a course. @ dj:ncs-route
Licence | None. @ dj:ncs-route
Pay | From fees or a post: <<PAY>>. @ dj:id-est-0, artbpay:es-venue
Hours | Nights and weekends; 72~\% work fewer than 40 hours a week. @ dj:work
Status | Mostly freelance or self-employed. @ dj:ncs-life, bls:announcers''',
r'''A DJ plays recorded music for people who dance, celebrate or listen. The DJ chooses the tracks, joins them without a break and reacts to the mood of the audience. DJs work in clubs and bars, at weddings and festivals or on the radio. @ dj:tasks, dj:ncs-tasks
Collecting music | DJs listen to new releases every week and keep an ordered library. For each event they prepare a list with more tracks than they need. A track is checked for its sound quality and its words before it is played in public. Tracks have to be bought through legal channels that respect copyright. @ dj:tasks, dj:es-rights
Mixing | Two tracks are brought to the same speed, and one is faded into the other. The DJ hears the next track in the headphones while the first one is playing. Loops, samples and effects change a piece while it runs. @ dj:tasks, dj:ncs-tasks
Reading the audience | DJs select music that suits the preferences and the mood of the crowd. They change the planned order when the audience in the room reacts differently. Guests may request songs, and the music policy of the venue sets the limits. @ dj:tasks, dj:ncs-tasks, dj:es-live
Weddings and parties | The client agrees the music, the times and the number of guests in advance. The DJ brings loudspeakers, lights and a microphone, announces the dances and leads games. The programme has to run on time. @ dj:tasks
Clubs | A resident DJ plays regularly in the same club and knows its guests. Guest DJs come for one evening. Some venues expect the DJ to work the lights and the video screens as well. Spain's agreement for clubs sets separate pay for the two kinds of DJ. @ dj:ncs-tasks, dj:fr-ams, artbpay:es-venue
Radio | A radio DJ presents a programme, speaks between the tracks and talks with guests and listeners. The playlist is prepared with a producer. @ dj:ncs-tasks
Own tracks | Many DJs produce music on a computer. Remixes and tracks of their own make their name known and lead to bookings. @ dj:fr-djp, dj:nl-aema
Business side | A DJ writes offers, contracts and invoices and advertises on the internet. Payments are collected from the clients after the event. Each contract names the date, the hours and the price. @ dj:tasks
DJ and neighbours | A music producer makes recordings in a studio. A sound engineer looks after the sound of other people's music. A presenter speaks, and the music is only a part of the programme. @ dj:ncs-tasks, musipro:nl-inh''',
r'''13.00 | Listening to forty new tracks. Six go into the library. @ dj:tasks
14.30 | Call with a couple who marry in June. They want a waltz, no techno and an end at two o'clock. @ dj:tasks
16.00 | Two invoices, and a new mix is put online. @ dj:tasks, dj:ncs-route
19.00 | Loading two loudspeakers, a mixer and four lamps into the car. @ dj:tasks
20.00 | Sound check in a hotel for a company party. One cable is broken, and a spare one is in the bag. @ dj:tasks
21.30 | The first guests dance. The DJ keeps the volume low until the speeches are over. @ dj:tasks
0.30 | Three guests ask for the same song, and it fills the floor. @ dj:tasks
2.15 | The equipment is back in the car. The earplugs stayed in all evening. @ dj:noise''',
r'''No degree or licence is required for work as a DJ. The British careers service names college courses, volunteering, direct applications and private workshops as ways in. @ dj:ncs-route
Practice at home | Many people teach themselves. Online lessons explain digital controllers, the equipment and the mixing of different styles. Colleges and community centres also run short workshops. The first public evenings are often parties, weddings and charity events, played without a fee. @ dj:ncs-route
Demo | A recorded mix is sent to bars and clubs or put on a streaming site. It should fit the music and the guests of the place that receives it. DJs therefore prepare several mixes and send each one to a few suitable venues. @ dj:ncs-route
Helping a DJ | Beginners can work as a roadie for an experienced DJ, who needs help with the equipment on the road. The experience develops skills and brings contacts in the industry. @ dj:ncs-route
Vocational course | Spain has a school diploma for video, DJ and sound with 2,000 hours. It also leads to work as a sound assistant. In France private schools prepared for titles as resident DJ or DJ and producer. @ dj:es-rd, dj:fr-ams, dj:fr-djp
Music course | Colleges teach music technology and production. In Amsterdam a two-year course in electronic music is open to producers, DJs and musicians. @ dj:nl-aema, dj:ncs-route
What helps | Employers look for people who understand how an audience reacts, stay calm under pressure and accept criticism. Knowledge of broadcasting and streaming is useful, because many sets are recorded or sent live. @ dj:ncs-skills, dj:ncs-tasks
Radio | Beginners can work on student, community or hospital radio stations, or on an internet radio station. Commercial radio stations can be contacted about work experience placements. @ dj:ncs-route''',
T.route([['Practice at\\\\ home'],['Parties and\\\\ online mixes','Course in sound\\\\ or music'],['Bars and\\\\ small clubs'],['Resident DJ','Mobile DJ\\\\ for events']],None,'Common routes to regular bookings.','dj:ncs-route, dj:es-rd'),
T.tab('routes',[r'title at level 5, DJ and producer (archived) & none found & private school @ dj:fr-djp, dj:fr-ams',
r'electronic music, Amsterdam & 2 years & \loc{havo} or music diploma, own tracks @ dj:nl-aema, dj:nl-aemax',
r'\loc{técnico en vídeo disc-jockey y sonido} & 2,000 hours & none found @ dj:es-rd',
r'no course for DJs found; \loc{licenciatura em música}, production & 3 years & written and oral test @ musipro:pt-test, artbsch:pt-lic',
r'no course for DJs found; technical course in audio and video & 1\textonehalf{} to 3 years & lottery or public call @ artbsch:br-ifb',
r'no course for DJs found; film school, Pune, sound & 3 years & entrance exam, interview @ artbsch:in-ftii, artbsch:in-ftii-sel',
r'no course for DJs found; bachelor in music, Yogyakarta & 4 years & school record, national or own test @ artbsch:id-isi, artbsch:id-isi-all',
r'none found & -- & -- @ dev:sa-bach',
r'secondary diploma, practice & -- & none @ bls:announcers',
r'practice, or college course in music technology & none found & varies by college @ dj:ncs-route']),
r'''Competition | No school or law limits the number of DJs, so the selection happens at the bookings. In the United States 40~\% call the job extremely competitive and another 36~\% highly competitive. @ dj:work
Amsterdam | Applicants for the course in electronic music send three tracks of their own, a video that explains one of them and a letter. A recording of a DJ set is optional. Selected candidates spend a day at the school. @ dj:nl-aemax
Haarlem and Rotterdam | A similar course at Inholland holds auditions in three rounds. Its candidates get a practical task of three hours. @ musipro:nl-inh
Clubs | Bars and clubs are approached directly. They compare the demo with their own style and with the taste of their guests. In France the job sheet lists the booking of guest DJs among the tasks of the club's own team. @ dj:ncs-route, dj:fr-ams
Weddings | Private clients talk with the DJ before they sign. They discuss the style of music, the timetable and the number of guests. @ dj:tasks
Spanish schools | The diploma for video, DJ and sound covers the planning of a show, the light, the mixing of music and pictures, and microphones for concerts and film. It opens the way to the \loc{Bachillerato} and to higher technical courses in the same field. @ dj:es-rd, dj:es-next''',
T.tab('sel',[r'none found & -- @ dj:fr-djp',r'Electronic music, Amsterdam & three own tracks, then an audition day @ dj:nl-aemax',r'Vocational schools, video, DJ and sound & none found @ dj:es-rd',
r'ESMAE, Porto, music production & 12 places (2026/27) @ musipro:pt-pl',r'IFB Brasília & 40 a class, lottery or public call @ artbsch:br-ifb',r'FTII Pune, sound & 11 seats @ artbsch:in-ftii',r'ISI Yogyakarta, all bachelors & 1,453 enrolled of 7,739 applicants (2024) @ artbsch:id-isi-all',r'none found & -- @ dev:sa-bach',r'Bookings & 40~\% call the job extremely competitive @ dj:work',r'Bars and clubs & a demo mix @ dj:ncs-route']),
r'''Few DJs have a monthly salary. The Spanish cells (\textsf{A}) are the minimum of a collective agreement, which names the resident disc jockey. The other <<NN>> cells (\textsf{E}) are estimates. The American ones come from national wages for DJs, read as a full year, although most work part-time. The British ones are a recommended fee of \gbp{167.16} for three hours, for three and later four evenings a week, before costs. For the other countries sound technicians or announcers stand in. @ dj:us-est, dj:uk-est, dj:fr-est, dj:nl-est, dj:pt-est, dj:br-est, dj:in-est, artbpay:es-venue''',
'a DJ with regular work',
r'''An evening in Spain | The agreement sets \eur{106.75} a day for a resident DJ and \eur{124.54} for a disc jockey. @ artbpay:es-venue-day
An evening in Britain | The Musicians' Union recommends \gbp{167.16} for up to three hours in a pub or club and \gbp{222.88} for a function of up to four hours. The fees are meant for musicians in groups. @ artbpay:uk-mu-gig
An hour in the United States | Half of the DJs earned less than \usd{21.61} an hour in 2025. The lowest tenth had \usd{13.50} at most, the highest \usd{60.17} or more. @ dj:us-lwp
Where they play | The median was \usd{24.98} in the performing arts, \usd{20.00} in bars and restaurants and \usd{16.86} in amusement businesses. @ bls:announcers
Costs | Freelance DJs pay for their equipment and their travel out of the fee. @ dj:tasks, dj:ncs-life''',
r'''Hours | Most DJs work at weekends and late at night. In the United States 60~\% have an irregular schedule, and 24~\% work by season. @ dj:work
Noise | DJs stand in 95 to 100 decibels. The Irish health authority names 85 decibels as the level at which regular exposure damages hearing. DJs work fewer than twenty hours a week, but their average day is still at 96 decibels. Irish employees may not be exposed to more than 87 decibels on average, with the effect of hearing protection counted. @ dj:noise
The workplace | Festival sites, clubs and studios can be hot and noisy. DJs who play at private events bring the equipment, build it up, test it and take it down again after the last song. @ dj:ncs-life, dj:tasks
Income | Bookings change from month to month. In the United States more than half of the announcers and DJs, 56~\%, are self-employed. @ dj:work, bls:announcers
Travel | DJs travel often, because each booking can be in another town. @ dj:ncs-life
The audience | At concerts and festivals in Britain the sound for the audience should stay below 107 decibels on average. Visitors should be warned if more than 96 decibels are likely. @ dj:hse''',
T.mp(['Beginner at\\\\ parties','DJ in bars','Resident DJ','Guest DJ at\\\\ festivals'],['Music\\\\ producer','Radio\\\\ presenter','Event\\\\ organiser','Sound\\\\ technician'],2,'Common moves. Dashed: neighbouring fields.','dj:ncs-life, dj:fr-ams, dj:es-rd'),
r'''Resident and guest | French job titles separate the resident DJ from DJs who are booked for one event. A resident may later become artistic director of the club and choose the guests. @ dj:ncs-life, dj:fr-ams
Production | DJs who produce their own music work with labels or found one. @ dj:ncs-life, dj:fr-djp
Events | Some run a small company with several DJs and rent out equipment. Others organise evenings and book the artists. @ dj:fr-ams, dj:ncs-life
Radio and television | Radio DJs become producers or presenters of larger programmes. @ dj:ncs-life
Technical work | The knowledge of sound and light is useful for a post as a technician in a venue. @ dj:es-rd, dj:fr-ams''',
r'''Music producer | makes recordings in a studio.
Live sound engineer | mixes the sound of concerts.
Concert promoter | organises concerts and pays the artists.
Musician | plays an instrument on the stage.
Radio and TV presenter | presents programmes on the air.''')
