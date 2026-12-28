from career import *; import tex as T
c=C('lighting-technician','lightec',14,'lighting technicians','O*NET-SOC 27-4015.00; ISCO-08 3521; ROME L1504; CBO 3721-10; PCS 637C, 465B','')
c.source('UK-PROSP-LIG','Prospects, job profile, lighting technician, broadcasting/film/video','https://www.prospects.ac.uk/job-profiles/lighting-technician-broadcasting-film-video')
c.source('UK-NCS-LIG','National Careers Service, lighting technician','https://nationalcareers.service.gov.uk/job-profiles/lighting-technician')
c.source('UK-NT-L4','National Theatre, London, vacancy, lighting technician grade 4, June 2026','https://jobs.nationaltheatre.org.uk/job/lighting-technician-grade-4-5887131')
c.source('UK-NT-L5','National Theatre, London, vacancy, lighting technician grade 5, February 2025','https://jobs.nationaltheatre.org.uk/job/lighting-technician-g5')
c.source('US-ONET-LIG','O*NET OnLine, details report, lighting technicians 27-4015.00','https://www.onetonline.org/link/details/27-4015.00')
r=c.row
r('uk-tasks','United Kingdom, tasks: assembling, setting up and rigging the lights; safety tests; scaffolding and cranes; placing the light and running the cables; checking the focus at rehearsals; programming and operating the console; changes between two shots; finding faults; taking everything down again','list','text','UK-PROSP-LIG')
r('uk-senior','United Kingdom, same page, in senior posts: looking at locations; meetings before the shoot; turning the wishes of the director of photography into light; budget, crew and hire of equipment; training the others','list','text','UK-PROSP-LIG')
r('uk-boss','United Kingdom, same page: on film sets instructions come from the gaffer, the head electrician, and from the best boy, the gaffer\'s assistant','rule','text','UK-PROSP-LIG')
r('uk-pay','United Kingdom, same page: from about 16,000 for trainees to 40,000 for experienced technicians; union day rates: television drama 324.70 to 368.11, big films 416.55, commercials 443; mostly freelance','16000; 40000; 324.70-368.11; 416.55; 443','GBP a year; GBP a day','UK-PROSP-LIG')
r('uk-hours','United Kingdom, same page: a standard day of 10 hours and one for lunch, beginning between 7 and 10; long and irregular in film, television and at concerts; hot studios, open air, heights; hard hat and safety boots; long periods away, sometimes months abroad','10; 7-10','hours a day; o\'clock','UK-PROSP-LIG')
r('uk-route','United Kingdom, same page: no degree needed; lighting courses at drama schools; or a level 3 qualification as an electrician; or an apprenticeship as production technician; some come from theatre electrics, camera or hire firms; experience beforehand essential; a driving licence often required','rule','text','UK-PROSP-LIG')
r('ncs-tasks','United Kingdom, careers service: following the plans of the lighting designer; risk assessments; cues from the stage manager in the theatre and from the floor manager in television; manual and computer-controlled systems','list','text','UK-NCS-LIG')
r('ncs-hours','United Kingdom, same page: 42 to 44 hours a week, evenings, weekends, holidays, away from home; salary given only as variable: a weekly rate on tour, a yearly salary at a venue','42-44','hours a week','UK-NCS-LIG')
r('ncs-route','United Kingdom, same page: university, college, apprenticeships at levels 3 and 5, training schemes of the broadcasters, volunteering with hire firms, venues, amateur theatre; or qualify as an electrician first','list','text','UK-NCS-LIG')
r('ncs-leads','United Kingdom, same page: larger set-ups, lighting design, electrical safety and testing, pyrotechnics, rigging','list','text','UK-NCS-LIG')
r('nt-4','United Kingdom, National Theatre 2026: lighting technician grade 4, permanent, 49,784.23 a year: rigging, focusing, consoles, follow-spots; certificates for rigging and work at height, knowledge of electricity, or the willingness to get them','49784.23','GBP a year','UK-NT-L4')
r('nt-5','United Kingdom, National Theatre 2025: lighting technician grade 5, a contract of 22 months for learning, three stages, 34,310.64 a year; at the end ready for a post of grade 4','34310.64; 22','GBP a year; months','UK-NT-L5')
r('us-def','United States: lighting technicians set up, maintain and take down lights, consoles and the electrical and rigging equipment that goes with them, for photography, film, television and live shows','definition','text','US-ONET-LIG')
r('fr-bts','France, INSEE 2023, workers of the shows (637C: electricians, stagehands and others), median band of gross yearly pay by age: 27 years 28,000--29,999; 31 and 35 years 30,000--34,999; technical assistants (465B), 43 years 35,000--39,999','28000-39999','EUR a year','INSEE-BTS2023')
r('fr-est','Estimate, France: first post at 27 assumed; entry, 2--3 and 5 years unit 637C at 27, 31 and 35; 10 years unit 465B at 43','28000-39999','EUR a year','INSEE-BTS2023')
r('es-est','Estimate, Spain, from artbpay:es-venue: entry and 2--3 years light jockey 1,554.32; 5 and 10 years lighting officer 1,787.46; the move is assumed','1554.32; 1787.46','EUR a month','B13B-SHARED')
r('br-est','Estimate, Brazil, from artbpay:br-cg-light (lighting technicians, wages at hiring): lowest tenth 1,811; lowest quarter 2,825; median 3,784; highest quarter 4,946','1811; 2825; 3784; 4946','BRL a month','B13B-SHARED')
r('in-est','Estimate, India: no pay of lighting technicians found: assistants of public television booked by the assignment 24,500 and 35,000 a month (artbpay:in-dd-calc); 5 years shooting coordinator of the film school in Pune 61,240 (artbpay:in-ftii-rec); 10 years technical coordinator of the National School of Drama 75,000 (artbpay:in-nsd-brm)','24500; 35000; 61240; 75000','INR a month','B13B-SHARED')
r('us-est','Estimate, United States (artbpay:us-lw-light, hosp:us-years): entry the tenth percentile 42,310; 2--3 years 42,310 + 0.5056 x 25,750 = 55,329; 5 years the median 68,060; 10 years 68,060 x 1.0745 = 73,130','42310; 55329; 68060; 73130','USD a year','B13B-SHARED')
r('uk-est','Estimate, United Kingdom, from artbpay:uk-solt-calc: entry junior technician 34,476.00; 2--3 years technician 36,347.48; 5 years senior technician 37,441.04; 10 years deputy head of electrics 40,591.20; the promotions are assumed','34476; 36347.48; 37441.04; 40591.20','GBP a year','B13B-SHARED')
for p,lo,hi,u,a in (('0',28000,29999,'637C',27),('2-3',30000,34999,'637C',31),('5',30000,34999,'637C',35),('10',35000,39999,'465B',43)): c.csv.append(['fr',p,lo,hi,'year','',2023,'E','base','lightec:fr-est lightec:fr-bts','Workers of the shows, then technical assistants, by age.' if p=='0' else '',f'INSEE 2023, unit {u}, band of the {a}-year-olds'])
c.pay('nl',[2897,(3075,3164),3342,3802],'month',12,2026,'A','artbpay:nl-td artbpay:nl-td-jobs','Agreement of the theatre and dance companies, scale of the technicians; holiday pay left out.')
c.pay('es',[1554.32,1554.32,1787.46,1787.46],'month',14,2026,'E','es-est artbpay:es-venue','Agreement for nightclubs and entertainment venues, 14 payments.',['light jockey','light jockey','lighting officer','lighting officer'])
c.pay('pt',[1067.5,1067.5,1067.5,1128.5],'month',14,2022,'A','artbpay:pt-rtp artbpay:pt-rtp-jobs artbpay:pt-rtp-step','Lighting technician of the public broadcaster, amounts of 2022, 14 payments; one step after six years.')
c.pay('br',[1811,2825,3784,4946],'month',13,2026,'E','br-est artbpay:br-cg-light','Lighting technicians hired in August 2026.',['lowest tenth at hiring','lowest quarter','median','highest quarter'])
c.pay('in',[24500,35000,61240,75000],'month',12,2026,'E','in-est artbpay:in-dd-calc artbpay:in-ftii-rec artbpay:in-nsd-brm','Contract posts of public institutes near the job.',['assistant by the assignment','assistant by the assignment, higher rate','shooting coordinator','technical coordinator of a festival'])
c.idn('2a','assumed for a public theatre or broadcaster')
c.sa(4,'assumed for a public theatre or broadcaster')
c.pay('us',[42310,55329,68060,73130],'year','',2025,'E','us-est artbpay:us-lw-light hosp:us-years','National wages of employed lighting technicians.',['10th percentile','between the 10th percentile and the median','median','the median times the Dutch 5-to-10-year rise'])
c.pay('uk',[34476,36347.48,37441.04,40591.2],'year','',2026,['A','E','E','E'],['artbpay:uk-solt artbpay:uk-solt-calc']+['uk-est artbpay:uk-solt-calc']*3,'Permanent staff of West End theatres, 52 weeks of 40 hours at the minimum.',['','technician','senior technician','deputy head of electrics'])
c.save()
T.people('lighting-technician','lighting technicians','a practical person without fear of ladders, who can wait in the dark for two hours and then be exactly on time',T.oc(60,62,43,52,41),106,99)
T.prompt('lighting-technician','lighting-technician-bridge','''High above a theatre stage on a narrow steel bridge: a lighting technician, a broad woman in her thirties of West African appearance in black clothes with a safety harness, turns a large spotlight with both gloved hands. Far below on the empty stage a colleague stands on a taped cross pretending to be the leading actor, one arm raised dramatically, holding a mug. A strong beam of light cuts through the dark, cables neatly tied along the railing, no readable text.''')
T.write('lighting-technician','Lighting technician',14,c.codes,'lighting-technician-bridge','Somebody has to be Hamlet until the actor arrives.',
'''The job | Hangs, points and operates the lights of a play, a concert or a shoot. @ lightec:us-def, lightec:uk-tasks
Route in | A technical course, an electrician's training, or helping until it is a job. @ lightec:uk-route, lightec:ncs-route
Licence | None for the job; certificates for height, rigging and electricity. @ lightec:uk-route, lightec:nt-4
Pay | Employees: <<PAY>>. @ lightec:id-est-0, lightec:uk-est, lightec:us-est
Hours | 42 to 44 a week in Britain, most of them when others go out. @ lightec:ncs-hours
Status | Employed in theatres; freelance in film and at concerts. @ lightec:uk-pay, lightec:nt-4''',
'''The audience believes that it looks where it wants. It looks where there is light. Up on a bridge sits the person who has decided this with a spanner. @ lightec:ncs-tasks, lightec:nt-4
The lighting designer, in the other half of this book, draws the light. The technician makes it: hangs it, connects it, points it, and gives it on the right word. On small tours the two of them are one person with a van. @ lightec:ncs-tasks, lightec:uk-tasks
Rigging | Lights go up first, on bars, bridges and cranes. Every cable is fastened, and hidden if it can be. @ lightec:uk-tasks, lightec:nt-4
Focusing | One person above with a spotlight, one below pretending to be the cast. ``Left. More. Too much. Who are you again?'' @ lightec:uk-tasks, lightec:nt-4
The console | Hundreds of states are stored in it, and each waits for its cue. In the theatre the cue comes from the stage manager, in television from the floor manager. @ lightec:ncs-tasks, lightec:uk-tasks
The follow-spot | A light that walks with a singer. The operator learns which singers walk back. @ lightec:nt-4, artbpay:uk-solt
On a film set | The boss is called the gaffer, the deputy the best boy, whatever they are. Both report to the cinematographer, who is looking at the sky. @ lightec:uk-boss, lightec:uk-senior
The plan | The designer's drawing says which lamp hangs where. The building says where it cannot. The technician carries the news from one to the other. @ lightec:ncs-tasks, lightec:uk-tasks
Between two shots | On a film set the light is changed again and again during the day, by people who have just been told that there is no time for it. @ lightec:uk-tasks
Safety | Electricity, height, heat, and people underneath. The tests are done every time, also the time when there is no time. @ lightec:uk-tasks, lightec:ncs-tasks
Down again | After the last show everything comes down, is coiled, counted and loaded. At two in the morning a good knot is a thing of beauty. @ lightec:uk-tasks''',
'''12.00 | Beginning of a concert day in a city hall. The lorry is here, the loading door is not where the plan says. @ lightec:uk-hours, lightec:uk-tasks
12.40 | Four towers, sixty lights, 900 metres of cable. Everybody lifts, and everybody has a back. @ lightec:uk-tasks
14.30 | Up. First light on: nothing. A plug. It is always a plug, and one checks everything else first. @ lightec:uk-tasks
15.30 | Focusing. A colleague plays the band, all five of them. @ lightec:uk-tasks
16.45 | The real band is here and is shorter. @ lightec:uk-tasks
17.30 | Programme of the evening once through on the console. Song seven gets blue. The singer hates blue; song seven gets a different blue. @ lightec:uk-tasks
18.30 | Pasta in a corridor, standing. @ lightec:uk-hours
20.05 | House lights out. Four thousand people shout, and one finger lies on a button. @ lightec:uk-tasks
22.20 | Last chord, all lights, dark. That was the whole trade in two seconds. @ lightec:uk-tasks
22.40 | Down with it. The lorry leaves at 1.15; the next hall has the same loading door, in a third place. @ lightec:uk-tasks, lightec:uk-hours''',
'''A degree is not needed. A head for heights is, and so is something to show from before. @ lightec:uk-route
As an electrician | The craft first, then the stage: a full training as an electrician is a way in of its own, and useful on every day after it. @ lightec:uk-route, lightec:ncs-route
By apprenticeship | Britain has one for production technicians, at the level of the end of school. @ lightec:ncs-route
By certificate | Height, rigging, electricity: the National Theatre asks for the papers, or for the willingness to get them. The willingness has to include the height. @ lightec:nt-4
By helping | Amateur theatre, festivals, a firm that hires out equipment. Whoever knows the shelves knows the lights. @ lightec:ncs-route, lightec:uk-route
In Spain | Two years of a higher vocational course in lighting and image capture, 2000 hours. @ artbsch:es-ilum
In São Paulo | Four semesters at the theatre school: consoles, colour, rigging, drawing by computer, and small scenes with one's own light. @ artbsch:br-spet-ilu
In Porto | The theatre degree has light as a field of its own, next to sound and set design. @ artbsch:pt-esmae
In Lyon | ENSATT trains designers rather than technicians: three years after two of higher education, with a practical test at the entrance. @ artbsch:fr-ensatt-lum
At the National Theatre | London takes people for 22 months to learn on real productions. At the end they should be ready for a permanent post. @ lightec:nt-5''',
T.route([['Secondary\\\\ school'],['Electrician','Technical course\\\\ in lighting','Helping at a venue\\\\ or hire firm'],['Junior\\\\ technician'],['Lighting\\\\ technician']],None,'Three ways up the ladder.','lightec:uk-route, lightec:ncs-route, artbpay:uk-solt'),
T.tab('routes',['\\loc{BTS} for the audiovisual trades, or training as an electrician & 2 years & \\loc{baccalauréat} @ artbsch:fr-bts, artbpay:fr-av',
'\\loc{bachelor} Design and Technology, light & 4 years & \\loc{havo}, \\loc{vwo} or \\loc{mbo} level 4, selection @ artbsch:nl-dt, scideg:nl-ba',
'\\loc{técnico superior} in lighting and image & 2 years & \\loc{Bachillerato} or entrance test @ artbsch:es-ilum',
'degree in theatre, field of light & 3 years & selection by the school @ artbsch:pt-esmae, artbsch:pt-lic',
'course in lighting, São Paulo & 2 years & selection by the school @ artbsch:br-spet-ilu',
'diploma, theatre techniques and design & 3 years & none found @ artbsch:in-nsd',
'vocational secondary school, electrical installation & 3 years & none found @ indrt:id-smk-prog',
'diploma or practice & none found & none found @ lightec:sa-est-0',
'training on the job, or a certificate & none found & secondary school or more @ bls:broadcast-and-sound-engineering-technicians',
'none required; apprenticeship, electrician or drama school & 3 years for a degree & 5 GCSEs; 2 to 3 A levels @ lightec:ncs-route, lightec:uk-route, scideg:uk-york']),
'''Amsterdam | At most twelve students a year for light, sound and technical production together. It is the only course of its kind at a Dutch university of applied sciences. @ artbsch:nl-dt
Not on knowledge | They are chosen on one day, by a workshop and two talks. Technical knowledge is not tested, because the school means to supply it. @ artbsch:nl-dt
Paris | ENS Louis-Lumière teaches light through the camera: 16 were admitted to cinema in 2025, of 328. @ artbsch:fr-ensll
Delhi | At the National School of Drama light belongs to theatre techniques and design, chosen in the second year. @ artbsch:in-nsd
Television | The training schemes of the large British broadcasters are very sought after. @ lightec:uk-route
The licence | A driving licence is often asked for in film. The lamps do not come by train. @ lightec:uk-route
Before the first day | Some experience is essential, paid or not. A hire firm, a small venue and a student film all count. @ lightec:uk-route, lightec:nt-4''',
T.tab('sel',['ENS Louis-Lumière, cinema & 16 of 328 candidates (2025) @ artbsch:fr-ensll','Academy of theatre and dance, Amsterdam & at most 12 students a year @ artbsch:nl-dt','Vocational centres & \\loc{Bachillerato}, title or entrance test @ artbsch:es-ilum',
'ESMAE, Porto, theatre & field of light, one of six @ artbsch:pt-esmae','SP Escola de Teatro & four semesters, selection @ artbsch:br-spet-ilu','National School of Drama, Delhi & specialisation from the second year @ artbsch:in-nsd',
'ISI Yogyakarta, film and television & 100 places (2024) @ artbsch:id-isi','Public broadcaster or theatre & no figure found @ lightec:sa-est-0','Theatres and hire firms & training on the job @ bls:broadcast-and-sound-engineering-technicians','National Theatre, grade 5 & contract of 22 months, three stages @ lightec:nt-5']),
'''Pay before tax of employed lighting technicians, from the first post. The British figures are the minimum wages of the permanent staff in London's West End; the Spanish ones come from nightclubs and entertainment venues. Freelance day rates are shown below and are not turned into a year. In India, Indonesia and Saudi Arabia neighbouring posts of the public service stand in. Portugal's amounts are of 2022. <<NN>> cells
(\\textsf{E}) are estimates. @ artbpay:uk-solt, artbpay:es-venue, lightec:uk-pay, lightec:in-est''',
'an employed lighting technician',
'''The National Theatre | \\gbp{34310.64} a year for the learners, \\gbp{49784.23} for a permanent technician. A good deal above the minimum on the other bank. @ lightec:nt-5, lightec:nt-4, artbpay:uk-solt
West End, by the show | \\gbp{53.96} for a show at the console, \\gbp{52.42} at the follow-spot. @ artbpay:uk-solt
Film, by the day | On big films the British union asks \\gbp{416.55}, for commercials \\gbp{443}, for television drama \\gbp{324.70} to \\gbp{368.11}. @ lightec:uk-pay
Concerts | At London's large venues a day of ten hours should bring \\gbp{475}; below \\gbp{325}, says the union, it is not professional. @ artbpay:uk-live
France, minimum rates | Electrician and follow-spot operator \\eur{1851} a month, chief electrician \\eur{2535}. @ artbpay:fr-av
By the hour in France | People hired for one job have a separate minimum, \\eur{18.05} an hour for an electrician and \\eur{21.73} for the chief, because the next job is not certain. @ artbpay:fr-av-hour
Rio de Janeiro | The operator of the console at least \\brl{5240.76} a month, the assistant electrician \\brl{2794.71}. @ artbpay:br-sated
United States | A tenth earns \\usd{42310} or less a year, a tenth \\usd{130760} or more. @ artbpay:us-lw-light''',
'''Hours | On a shoot ten a day and one for lunch, beginning between seven and ten. At a concert until the lorry is full. @ lightec:uk-hours
Evenings | The curtain rises when other people have finished. @ lightec:ncs-hours
Heights | Ladders, scaffolding, bridges above the stage. @ lightec:uk-hours
Heat | Television studios are hot and crowded. Open-air shoots have weather instead. @ lightec:uk-hours
Precision | A cue is a second long. The evening before it is not. @ lightec:ncs-tasks
Clothes | Black for the show, hard hat and safety boots before it. @ lightec:uk-hours
Weight | Lamps, cables, cases. Fitness is in the job description. @ lightec:uk-tasks, lightec:uk-route
Away | Long periods from home, for big films sometimes months abroad. @ lightec:uk-hours
Pressure | The time to repair something is before anybody notices. @ lightec:uk-route
The team | Large, and it talks through headsets all evening. Much of it is about food. @ lightec:uk-boss, lightec:uk-hours
The review | It names the actors and the director. If the light is mentioned, something was either wonderful or on fire. @ lightec:ncs-tasks''',
T.mp(['Assistant','Lighting\\\\ technician','Senior technician,\\\\ programmer','Deputy or head\\\\ of electrics'],['Lighting designer','Gaffer in film','Rigging,\\\\ pyrotechnics','Electrical safety'],3,'Common moves. Dashed: where they lead.','artbpay:uk-solt, artbpay:uk-free, lightec:ncs-leads, lightec:uk-boss'),
'''Head of electrics | Plans, people, budget. In the West End at least \\gbp{914.78} a week. @ artbpay:uk-solt
The console | The union puts the day of a freelance lighting programmer at \\gbp{420} in large commercial theatres. @ artbpay:uk-free
Designer | From hanging the light to inventing it: a short way up the stairs, and it takes years. @ lightec:ncs-leads
Film | The way leads from the theatre to the shoots as well. The head is called gaffer there. @ lightec:uk-route, lightec:uk-boss
Fire and height | Pyrotechnics and rigging are professions of their own, with their own certificates and very few jokes. @ lightec:ncs-leads
Safety | Testing and inspecting installations, by day, on the ground. @ lightec:ncs-leads''',
'''Lighting designer (this book) | draws it, sits in row H, and says ``warmer''.
Stage manager | says ``go''.
Sound engineer | is allowed to sit down.
Electrician (Book 1) | goes home at five, with the lights on.
Cinematographer | wants the sun moved.
Camera operator | sees what is left of it.''')
