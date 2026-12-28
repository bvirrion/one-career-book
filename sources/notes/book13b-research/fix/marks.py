import sys; sys.path.insert(0,'sources/notes/book13b-research/fix'); from h import mark,add
F,L,R='FIXED','LEFT','REJECTED'
A={107:(F,'both boxes say what the Indian row is: basic pay without allowances in 35, contracts in 36'),108:(F,'the box names the steadicam rate and the film-school videographer'),
109:(F,'both on grade 5, the boxes say it is a choice of this book'),110:(F,'glance names "all artistic specialists", the box gives the placing'),111:(F,'the box says the rate of supervisors'),
112:(F,'paragraph dropped'),113:(F,'told once'),114:(F,'"decides the rates"'),115:(F,'the text says what the wider group is; the ages were wrong (INSEE codes) and are corrected'),
116:(F,'UK and India rows changed: camera operators\' figures, no producers, no professors; box rewritten'),117:(F,'professor and assistant out of the row; box and glance follow'),
118:(F,'same percentiles, 10/25/50/75, for every American row'),119:(F,'the boxes of 37 to 39 name the rows they share'),120:(F,'"5 to 6 years"'),121:(F,'row of the University of São Paulo'),
122:(F,'the same course in text and tables'),123:(F,'dropped'),124:(F,'each school fact once; chapter 39 owns the common ones, 45 those on sound, the others refer to them'),
125:(F,'the pay of film-school teachers once, in chapter 39, and out of every Indian row'),126:(F,'dropped')}
for n,(w,t) in A.items(): mark('a',n,w,t)
for n,t in {6:'the boxes of the Dutch agreement rows say that the 8 % holiday pay is left out',7:'one placing of the official French ages; INSEE codes read right (23 = ages 19 to 22, 27 = 23 to 26, ...)',
8:'the boxes name the percentiles, the same for one official group',21:'the Saudi grade or base is said to be a choice of this book',27:'one placing for the Dutch statistics rows, named in the box',
127:'the boxes name the class of the Brazilian federal scale',128:'the glance pay lines open with "For a post held all year" or with what the row is',129:'all 35 boxes rewritten: every country, how each E cell was made, number of E cells'}.items(): add('a',n,'13B done: '+t)
B={5:(F,'the row is the supervising producer, INR 900 000 at five years; no teachers'),6:(F,'glance rebuilt from the table'),7:(F,'"the monthly minimum for a production director"'),8:(F,'one kept'),
9:(F,'the glance names the guarantee of 20 weeks'),10:(F,'professor out of the row; box says what it is'),11:(F,'the two rates stand together: 9 weeks or fewer, 20 weeks guaranteed'),12:(F,'table taken out; a paragraph has the few real figures'),
13:(F,'box names the ceiling of 84 assignments, the glance follows'),14:(F,'deleted'),15:(F,'study dated; the minimum is that of directors employed by programme firms'),16:(F,'once each'),17:(F,'text and table name the same schools'),
18:(F,'own routes: Lussas, research posts'),19:(F,'same Dutch steps in both chapters, said in the box'),20:(F,'"times 0.89, the ratio of broadcasting to all branches"'),21:(F,'row re-placed, the box says that the group is mixed and lower than the day and week rates of heads'),
22:(F,'the box names the post of each step; no professors'),23:(F,'rows dropped, countries named in the note'),24:(F,'only in chapter 39'),25:(F,'US row dropped or a figure; schools told once'),26:(F,'teachers\' pay out of all Indian rows'),27:(F,'once'),
28:(F,'Dutch row now the theatres\' agreement, as for the artist manager'),29:(F,'paragraph on India and the school table dropped'),30:(F,'added'),32:(F,'the box names the sellers of advertising time'),
33:(F,'"in the seven countries whose rules were found", in text and glance'),34:(F,'once each'),35:(F,'cells moved and completed'),36:(F,'deleted'),37:(F,'deleted'),38:(F,'same warning as in the neighbours'),39:(F,'added, with a reference in 48.8'),
40:(F,'one way, the vocational school'),41:(F,'professor out of the row'),42:(F,'one rate for the same post, the second rate one step later'),43:(F,'reference to chapter 45, table shortened'),44:(F,'FloatBarrier before both sections'),45:(F,'dropped'),46:(F,'"many stay in one of the posts"'),
47:(F,'the box says that the jump is not a rise in the pay of one person'),48:(F,'rows dropped, countries named in the note'),
50:(F,'the grant is out of every row, box and glance line; the text tells it as a contribution, not a wage'),
51:(F,'explained in chapter 52 from France Travail (507 hours in 12 months, 12 hours a fee, 12 months, lowest daily allowance; row actor:fr-507); one sentence and a reference in 43, 48, 49, 50, 51, 53 to 57, 63, 65 and 67. Royalties of performers in recordings stay as they were'),
52:(F,'law 6.533 of 1978 read (actor:br-law): same licence line in 52 to 55 and 63, a stage-technician line in 48 and 50; paragraph in 52, references elsewhere'),
53:(F,'box and text name Madrid (rates of 2025) and Rio de Janeiro; first Spanish cell raised to the legal minimum'),54:(F,'"one company of a few actors in Delhi", without the grant'),
55:(F,'American row now the national hourly percentiles; Milwaukee only in the text, with the warning that such a contract does not cover the year'),
57:(F,'says that the sources give no figure; no open official figure was found (one French PDF and the American study could not be read)'),58:(F,'the box names the post of each step'),
59:(F,'schools named at first use; the seven hours once'),60:(F,'glance names the army band'),61:(F,'raised to the legal minimum, E'),62:(F,'risk kept, advice cut'),63:(F,'raised to the minimum of 2026; "level of 2024" in the box'),
64:(F,'the box says pay at hiring, part-time contracts among them, and the placing'),65:(F,'new day of the musician (studio session, then deputy in a theatre band); own rows in route and school tables; Rotterdam and Boston only with the singer'),
66:(F,'glance names Baltimore, the box the four orchestras'),67:(F,'the box says it'),68:(F,'€201.74 for the start, €287.30 for the second stage'),69:(F,'highest quarter at ten years everywhere in 35 to 69; boxes say so. Other half: its agent'),
70:(F,'raised; the text says that the first steps lie below the minimum'),71:(F,'one name'),72:(F,'fees out of the row; the band master of the conductor\'s chapter, said to be a neighbouring post'),73:(F,'box says "no official statistics"; the text says why the survey is not used'),
74:(F,'both cut'),76:(F,'glance and box name the posts and the fees of 2023'),77:(F,'vacancies out: India dropped, the American row is a school'),78:(F,'grant and head of the centre out of the row, both told in the text'),79:(F,'cut'),80:(F,'paragraph deleted'),
81:(F,'once'),82:(F,'professor out of the row'),83:(F,'half a sentence each'),84:(F,'the box says it'),85:(F,'risk kept, advice cut'),86:(F,'the text says what the agreement separates: the resident, and another disc jockey paid like a solo act'),
87:(F,'the sentence on under twenty hours is out; the source gives no size of the study'),89:(F,'the box names India\'s sellers of advertising time and the year of Spain'),90:(F,'rows dropped, countries named in the note'),91:(F,'once each'),92:(F,'kept in chapter 67, references in 66 and 69'),94:(F,'cut')}
for n,(w,t) in B.items(): mark('b',n,w,t)
for n,t in {49:'dropped in 50 to 66, Indonesia named in the note below the table',93:'one placing for each official group in 40 to 69 (Dutch, British and American)',
125:'35 to 69 use the comma in counts and the thin space of the money commands in amounts, as the other books do',126:'35 to 69: rows without a figure or a real selection dropped and the country named in the note',127:'the boxes of 40 to 69 explain Brazil at hiring, India and the army band'}.items(): add('b',n,'13B done: '+t)
