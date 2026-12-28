from career import *; import tex as T
c=C('sound-engineer','souneng',15,'sound engineers','O*NET-SOC 27-4014.00; ISCO-08 3521; ROME L1508; CBO 3741-05; PCS 465B','')
c.source('UK-PROSP-SE','Prospects, job profile, sound engineer','https://www.prospects.ac.uk/job-profiles/sound-engineer')
c.source('UK-NCS-SE','National Careers Service, studio sound engineer','https://nationalcareers.service.gov.uk/job-profiles/studio-sound-engineer')
c.source('US-ONET-SND','O*NET OnLine, details report, sound engineering technicians 27-4014.00','https://www.onetonline.org/link/details/27-4014.00')
r=c.row
r('uk-tasks','United Kingdom, tasks: planning the session, choosing and testing microphones and equipment; recording every instrument and the voices separately; balance, effects, editing and mixing of the tracks; mastering; repairing technical trouble; taking down; logging and archiving the recording; listening to what performers and producers want','list','text','UK-PROSP-SE')
r('uk-fields','United Kingdom, same page, fields: studio recording, mixing, mastering, broadcasting, video games, advertising; or live: front of house for the audience, monitors for the performers','list','text','UK-PROSP-SE')
r('uk-master','United Kingdom, same page: the mastering engineer polishes the finished mix in a good room, sees to it that it sounds the same on different machines, and makes the copy that is released','rule','text','UK-PROSP-SE')
r('uk-pay','United Kingdom, same page: mid-level engineers 25,000 to 40,000; more experienced up to 50,000, more with very successful artists; freelance hour with experience 43; touring pays freelancers best, travel and rest days included','25000-40000; 50000; 43','GBP a year; GBP an hour','UK-PROSP-SE')
r('uk-hours','United Kingdom, same page: long and irregular; shifts of 10 to 14 hours are commonplace; evenings, nights, weekends, whenever the artists are in the studio; casual dress','10-14','hours a shift','UK-PROSP-SE')
r('uk-market','United Kingdom, same page: large studios have moved to smaller rooms and employ fewer permanent people; most jobs are in live sound, freelance and short; few jobs are advertised, much goes by word of mouth','rule','text','UK-PROSP-SE')
r('uk-route','United Kingdom, same page: most newcomers have a degree in music technology, sound recording or audio engineering; or music, mathematics, physics or engineering and then a postgraduate course; highly competitive, experience essential; very few organised placements; own recordings, local bands, hospital radio, hire firms','list','text','UK-PROSP-SE')
r('uk-skills','United Kingdom, same page: an ear for pitch and timing, command of the recording programs, patience, calm, accepting criticism, budgets and negotiation for freelancers','list','text','UK-PROSP-SE')
r('uk-leads','United Kingdom, same page: no set path; runner or technical assistant, engineer, senior or mastering engineer; an own studio, management of a studio, a team on tour','list','text','UK-PROSP-SE')
r('ncs-pay','United Kingdom, careers service: about 21,000 at the start (below the legal minimum of 2026 for a full year), 40,000 with experience','21000; 40000','GBP a year','UK-NCS-SE')
r('ncs-tasks','United Kingdom, same page, studio: planning with producers and artists, microphones and levels, separate tracks, sample mixes to compare, the master, files in different formats, log and archive, maintenance','list','text','UK-NCS-SE')
r('ncs-route','United Kingdom, same page: degree (2 to 3 A levels), college, T level, apprenticeships from level 3 (5 GCSEs) to level 6, among them assistant recording technician at level 4; or start as a runner or assistant in a studio','2-3; 5','A levels; GCSEs','UK-NCS-SE')
r('us-week','United States, answers of sound engineering technicians: 72 % work more than 40 hours in a typical week, 96 % on irregular schedules; 60 % sit nearly all the time; for 72 % exactness is extremely important; 83 % are indoors every day; 32 % have distracting or uncomfortable noise every day','72; 96; 60; 72; 83; 32','% of those asked','US-ONET-SND')
r('us-size','United States 2025: 15,000 employees; the most important ability is sensitive hearing, telling apart sounds of different height and loudness','15000','employees','US-ONET-SND')
r('us-tasks','United States, tasks by importance: finding out what sound is wanted, levels during the recording, recording, separating and combining, setting up, reporting faults, microphones, mixing, keeping logs','list','text','US-ONET-SND')
r('fr-bts','France, INSEE 2023, technical assistants of the audiovisual and live arts (465B), median band of gross yearly pay by age: 27 years 28,000--29,999; 31 and 35 years 30,000--34,999; 43 years 35,000--39,999','28000-39999','EUR a year','INSEE-BTS2023')
r('fr-est','Estimate, France: first post at 27 assumed, then unit 465B at 31, 35 and 43','28000-39999','EUR a year','INSEE-BTS2023')
r('es-est','Estimate, Spain, from artbpay:es-av: sound operator 1,698.12 at entry and after 2--3 years; sound editor 1,917.85 at 5 years; head of sound 2,125.69 at 10; the promotions are assumed','1698.12; 1917.85; 2125.69','EUR a month','B13B-SHARED')
r('br-est','Estimate, Brazil, from artbpay:br-cg-rec (sound recording technicians, wages at hiring): lowest tenth, lowest quarter, median, highest quarter','1621; 1819; 2434; 2907','BRL a month','B13B-SHARED')
r('in-est','Estimate, India: entry assistant of public television by the assignment, 35,000 a month (artbpay:in-dd-calc); 2--3 and 5 years sound recordist of the film school in Kolkata, 70,200 (artbpay:in-srfti); 10 years assistant professor of sound there, 113,600','35000; 70200; 113600','INR a month','B13B-SHARED')
r('us-est','Estimate, United States (artbpay:us-lw-snd, hosp:us-years): entry the tenth percentile 37,570; 2--3 years the lowest quarter 49,910; 5 years the median 73,130; 10 years 73,130 x 1.0745 = 78,578','37570; 49910; 73130; 78578','USD a year','B13B-SHARED')
r('uk-est','Estimate, United Kingdom, from souneng:uk-pay and souneng:ncs-pay: entry the legal minimum for a full year, because the published 21,000 is below it; 2--3 years 25,000, the lower end of the middle level; 5 years 32,500, its middle; 10 years 40,000, its upper end','24784.5; 25000; 32500; 40000','GBP a year','UK-PROSP-SE')
for p,lo,hi,a in (('0',28000,29999,27),('2-3',30000,34999,31),('5',30000,34999,35),('10',35000,39999,43)): c.csv.append(['fr',p,lo,hi,'year','',2023,'E','base','souneng:fr-est souneng:fr-bts','Technical assistants of sound, image and stage together, by age.' if p=='0' else '',f'INSEE 2023, unit 465B, band of the {a}-year-olds'])
c.nl('artistic and cultural specialists (022)',19.8,26.2,34.4,'Photographers, sound people and designers of the arts together.')
c.pay('es',[1698.12,1698.12,1917.85,2125.69],'month',12,2026,'E','es-est artbpay:es-av','Agreement for television production, extra payments included.',['sound operator','sound operator','sound editor','head of sound'])
c.pay('pt',[1039.5,1039.5,1039.5,1097.5],'month',14,2022,'A','artbpay:pt-rtp artbpay:pt-rtp-jobs artbpay:pt-rtp-step','Sound technician of the public broadcaster, amounts of 2022, 14 payments; one step after six years.')
c.pay('br',[1621,1819,2434,2907],'month',13,2026,'E','br-est artbpay:br-cg-rec','Sound recording technicians hired in 2026.',['lowest tenth at hiring','lowest quarter','median','highest quarter'])
c.pay('in',[35000,70200,70200,113600],'month',12,2026,'E','in-est artbpay:in-dd-calc artbpay:in-srfti','Contract posts at central institutes, all-in pay.',['assistant by the assignment','sound recordist of a film school','sound recordist of a film school','assistant professor of sound'])
c.idn('2c','assumed for a public broadcaster')
c.sa(5,'assumed for a public broadcaster')
c.pay('us',[37570,49910,73130,78578],'year','',2025,'E','us-est artbpay:us-lw-snd hosp:us-years','National wages of employed sound engineering technicians.',['10th percentile','25th percentile','median','the median times the Dutch 5-to-10-year rise'])
c.pay('uk',[24784.5,25000,32500,40000],'year','',2026,'E',['uk-est ncs-pay minw:uk-nlw']+['uk-est uk-pay']*3,'Careers guides; freelance work left out.',['legal minimum for a full year','lower end of the middle level','middle of the middle level','upper end of the middle level'])
c.save()
T.people('sound-engineer','sound engineers','a patient listener who can hear the same eight bars forty times and still notice the chair',T.oc(68,63,38,53,46),111,103)
T.prompt('sound-engineer','sound-engineer-desk','''Inside a small recording studio at night, seen from the control room: a sound engineer, a slim woman in her forties with short grey hair and a cardigan, sits at a long mixing desk with one finger raised for silence. Through the big window a very large drummer sits motionless behind the drums, holding his breath, sticks in the air; in the corner of the recording room a small dog looks guilty. Warm lamps, wooden walls, cables on hooks, no readable text.''')
T.write('sound-engineer','Sound engineer',15,c.codes,'sound-engineer-desk','The best take so far. In a moment somebody will breathe.',
'''The job | Records, mixes and finishes music, speech and sound. @ souneng:uk-tasks, souneng:ncs-tasks
Route in | A degree or college course in sound, or making tea in a studio. @ souneng:uk-route, souneng:ncs-route
Licence | None. @ souneng:uk-route
Pay | Employees: <<PAY>>. @ souneng:id-est-0, souneng:uk-est, souneng:us-est
Hours | Shifts of 10 to 14 hours are commonplace. @ souneng:uk-hours
Status | Few permanent posts; mostly freelance. @ souneng:uk-market''',
'''A good recording sounds as if nobody had been there. Somebody was, from ten in the morning, moving a microphone by the width of a thumb. @ souneng:uk-tasks, souneng:uk-hours
This chapter is about recorded sound: the studio, the radio, the podcast. The live sound engineer has one attempt and an audience; the studio has forty attempts and a kettle. The sound designer invents noises that did not happen. The engineer looks after those that did. @ souneng:uk-fields, souneng:uk-tasks
The microphones | Which one, how near, at what angle. Half of the sound is decided before a machine is switched on. @ souneng:uk-tasks, souneng:ncs-tasks
Track by track | Each instrument and each voice is recorded by itself, so that it can be made louder, softer or, in sad cases, nothing. @ souneng:uk-tasks
Levels | Too low is hiss, too high is ruin. The eye watches the needles while the ear does the rest. @ souneng:ncs-tasks, souneng:us-tasks
The wish | The first task by importance in the American list is a conversation: finding out which sound the people in the room have in mind. ``Warmer'' is a frequent answer. So is ``like the other one, only different''. @ souneng:us-tasks
Mixing | Thirty tracks become two. The singer wishes to hear more voice, the bass player more bass, and the engineer has a finite amount of loudness. @ souneng:uk-tasks
Sample mixes | Two or three versions are made to be compared. Everybody prefers the second, and nobody can say why. @ souneng:ncs-tasks
Mastering | The last polish, often by somebody else, in a very quiet room: the song has to sound right in a car, in an ear and in a supermarket. @ souneng:uk-master
Radio | The same trade with a clock on the wall. The news begins on the hour whether the microphone is open or not. @ souneng:uk-fields
The log | What was recorded, with what, when, and under which name. ``Final'', ``final 2'' and ``final really'' are not names. @ souneng:uk-tasks, souneng:us-tasks
Repairs | A crackle in line seven is looked for with the patience of a detective, and it is usually the cable that was checked first. @ souneng:uk-tasks, souneng:us-tasks''',
'''10.00 | The studio is cold and smells of yesterday's band. Twelve microphones, twelve stands, twelve cables. @ souneng:uk-tasks
11.15 | A string quartet arrives. The cellist's chair creaks in B flat. A search for a chair that does not. @ souneng:uk-tasks
11.50 | First test. The room sounds beautiful, and so does a lorry. @ souneng:uk-tasks
12.30 | Take one: good. Take two: better. Take three: the viola has seen a spider. @ souneng:uk-tasks
14.00 | Sandwiches at the desk, away from the desk, as the notice says. @ souneng:uk-hours
14.30 | Take eleven is the one. Everybody knows it, and three more are made to be certain. @ souneng:uk-tasks, souneng:uk-skills
17.00 | The quartet goes home. Now it is taken apart: the beginning from take eleven, bar forty from take six, the last chord from take nine, where they all looked at each other. @ souneng:uk-tasks
19.30 | A message from the second violin: could the second violin be a little louder? @ souneng:uk-skills
20.15 | It is made a little louder. The first violin will write tomorrow. @ souneng:uk-skills
21.00 | Names of files, copies on two disks, cables on their hooks. The silence afterwards is the best sound of the day. @ souneng:uk-tasks, souneng:uk-hours''',
'''Most newcomers in Britain have a degree, in music technology, sound recording or audio engineering. It gets them as far as the door. @ souneng:uk-route
From another side | A degree in music, mathematics, physics or engineering, and a postgraduate course in music technology on top. @ souneng:uk-route
As an apprentice | There is an apprenticeship for assistant recording technicians, above school level, and others from level 3 up to a degree. @ souneng:ncs-route
As a runner | Coffee, cables, listening. The assistant who has put away the microphones for a year knows where they stood. @ souneng:ncs-route, souneng:uk-leads
At home | One's own songs, the neighbour's band, the choir. A bedroom with a carpet is a studio with a bed in it. @ souneng:uk-route, souneng:ncs-route
On the ward | Hospital radio takes volunteers, and the audience cannot easily leave. @ souneng:uk-route
In France | Two years after the \\loc{baccalauréat}: the \\loc{BTS} has an option for sound, with recording and mixing. @ artbsch:fr-bts
In Paris | ENS Louis-Lumière has a sound course of its own, next to those in cinema and photography. @ artbsch:fr-ensll
In Pune | The Indian film institute trains for sound in three years, or in one year for television. @ artbsch:in-ftii
In Porto | Sound is one of the six fields of the theatre degree. @ artbsch:pt-esmae''',
T.route([['Secondary\\\\ school'],['Degree in\\\\ sound recording','Apprenticeship','Runner\\\\ in a studio'],['Assistant'],['Sound engineer']],None,'Three ways into the control room.','souneng:uk-route, souneng:ncs-route, souneng:uk-leads'),
T.tab('routes',['\\loc{BTS} for the audiovisual trades, option sound & 2 years & \\loc{baccalauréat} @ artbsch:fr-bts',
'\\loc{mbo} in audiovisual media, level 4 & 3 to 4 years & portfolio and home assignment @ artbsch:nl-av',
'\\loc{grado} in audiovisual communication & 4 years & \\loc{Bachillerato} and entrance exam @ scideg:es-ba',
'degree in theatre, field of sound & 3 years & selection by the school @ artbsch:pt-esmae, artbsch:pt-lic',
'technical course in audio and video & 1\\textonehalf{} to 3 years & lottery or public call @ artbsch:br-ifb',
'certificate in sound recording, Pune & 1 year & entrance exam @ artbsch:in-ftii, artbsch:in-ftii-sel',
'applied degree in film and television production & 4 years & national or own test @ artbsch:id-isi',
'bachelor & 4 years & entrance test @ dev:sa-bach',
'certificate or practice & none found & secondary school @ bls:broadcast-and-sound-engineering-technicians',
'degree in sound engineering, or an apprenticeship & 3 years & 2 to 3 A levels; 5 GCSEs @ souneng:ncs-route, scideg:uk-york']),
'''Sixteen | ENS Louis-Lumière admitted 16 people to its sound course in 2025. 128 had been allowed to compete, 112 sent the file, 76 reached the second round and 35 the oral. @ artbsch:fr-ensll
Six | At La Fémis the department of sound took 6 of 44 candidates in 2026. Compared with directing, where it was 5 of 351, this is a crowd. @ artbsch:fr-femis
Eleven | Eleven seats for sound at the institute in Pune, eleven more for its year of television sound. @ artbsch:in-ftii
A lottery | The federal institute in Brasília admits by lottery or public call, 40 to a class. An ear is not examined. @ artbsch:br-ifb
Placements | Organised ones hardly exist. The advice is a letter to every studio, and another one. @ souneng:uk-route
The door | Few jobs are advertised, many are passed on. Whoever was pleasant at two in the morning is telephoned again. @ souneng:uk-market, souneng:uk-leads
The ear | Sensitive hearing is the first ability in the American list, before anything that has to do with a computer. @ souneng:us-size''',
T.tab('sel',['ENS Louis-Lumière, sound & 16 of 128 candidates (2025) @ artbsch:fr-ensll','Vocational college, audiovisual & portfolio and assignment @ artbsch:nl-av','Universities, audiovisual communication & entrance exam @ scideg:es-ba',
'ESMAE, Porto, theatre & field of sound, one of six @ artbsch:pt-esmae','IFB Brasília & 40 a class, lottery or public call @ artbsch:br-ifb','FTII Pune, sound & 11 seats @ artbsch:in-ftii',
'ISI Yogyakarta, production & 32 places (2024) @ artbsch:id-isi','Public broadcaster & no figure found @ souneng:sa-est-0','Colleges and studios & training on the job @ bls:broadcast-and-sound-engineering-technicians','Studios & few posts advertised @ souneng:uk-market']),
'''Pay before tax of employed sound engineers in studios and broadcasting, from the first post. Freelance income, which is the usual case, is not in the table. The Brazilian figures are wages at hiring; the French and Dutch ones count sound together with picture and stage. In India, Indonesia and Saudi Arabia posts of the public service stand in. Portugal's amounts are of 2022. <<NN>> cells
(\\textsf{E}) are estimates. @ souneng:uk-market, souneng:in-est, artbpay:br-cg-rec, souneng:uk-pay''',
'an employed sound engineer',
'''The first year | The British careers service puts a beginner at \\gbp{21000}. That is less than the legal minimum for a full year, which the table shows instead. @ souneng:ncs-pay, minw:uk-nlw
The middle | \\gbp{25000} to \\gbp{40000}, up to \\gbp{50000} with much experience, and more when the songs are known in supermarkets. @ souneng:uk-pay
Freelance | About \\gbp{43} an hour for the experienced. The hours between two bookings are free of charge. @ souneng:uk-pay
On a film shoot | The union asks \\gbp{56} to \\gbp{67} an hour for the person who mixes the sound of a television drama, \\gbp{17} for the trainee. @ artbpay:uk-bt-snd
After the shoot | \\gbp{475} a day for the final mix of a small film. @ artbpay:uk-bt-post
France, by the job | At least \\eur{34.10} an hour for the engineer, \\eur{23.79} for the operator, when they are hired for one job only. @ artbpay:fr-av-hour
Rio de Janeiro | The operator of a sound desk in a theatre at least \\brl{5240.76} a month. @ artbpay:br-sated
United States | One in ten earns \\usd{37570} a year or less, one in ten \\usd{137370} or more. @ artbpay:us-lw-snd''',
'''Hours | Ten to fourteen at a stretch. In the United States 72~\\% work more than forty a week. @ souneng:uk-hours, souneng:us-week
When | Whenever the artists are awake: evenings, nights, weekends. 96~\\% of the Americans call their schedule irregular. @ souneng:uk-hours, souneng:us-week
Where | Indoors, often without a window. @ souneng:us-week
Sitting | 60~\\% sit nearly all the time. @ souneng:us-week
Noise | For a third of them it is a daily nuisance, which is remarkable in a trade that makes it. @ souneng:us-week
Exactness | Extremely important to 72~\\%. The others work with very relaxed bands. @ souneng:us-week
Clothes | Casual. The microphones do not see it. @ souneng:uk-hours
Company | Musicians on their most nervous day. Patience and calm are in the job description, and criticism arrives in every key. @ souneng:uk-skills
Repute | A freelancer is as good as the last record, and the last record was loud. @ souneng:uk-skills, souneng:uk-leads
Learning | The programs change all the time, and the freelancers pay for their own courses. @ souneng:uk-skills, souneng:uk-market''',
T.mp(['Runner,\\\\ assistant','Sound engineer','Senior\\\\ engineer','Own studio,\\\\ head of a studio'],['Mastering\\\\ engineer','Music producer','Live sound\\\\ engineer','Sound designer'],2,'Common moves. Dashed: where they lead.','souneng:uk-leads, souneng:uk-fields'),
'''No path | There is no set career path, say the guides, and then describe one: assistant, engineer, senior engineer, from a small studio to a larger one. @ souneng:uk-leads
Mastering | A specialism of its own, with the best chair and the fewest visitors. @ souneng:uk-master, souneng:uk-leads
An own studio | Often at home. The rent is low and the neighbours know every song. @ souneng:uk-leads, souneng:uk-market
On the road | Most of the jobs are in live sound, and touring pays freelancers best, days of rest included. @ souneng:uk-market, souneng:uk-pay
Management | Somebody has to run the studio, buy the cables and answer the letters of the hopeful. @ souneng:uk-leads
Teaching | The film school in Kolkata pays an assistant professor of sound \\inr{113600} a month. @ artbpay:in-srfti''',
'''Live sound engineer | gets no second take, and applause.
Sound designer | asks for a door that sounds guilty.
Music producer | says what the song should be; the engineer knows where the plug is.
Film and video editor | the same work with pictures.
Lighting technician | says that sound is allowed to sit down.
Acoustics engineer (Book 6) | is responsible for the room itself.''')
