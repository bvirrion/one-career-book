"""One-time fixes of Book 13 after the page look of 2026-12-24."""
import re,glob,os
D='parts/book13/careers/'
T={os.path.basename(f)[:-4]:open(f).read() for f in glob.glob(D+'*.tex')}; O=dict(T)
def r(s,a,b,n=1):
    c=T[s].count(a)
    if c<1 or (n and c!=n): print('MISS',s,c,a[:60]); return
    T[s]=T[s].replace(a,b)
r('3d-modeller',r'\usd{50827}',r'\gbp{50827}');r('3d-modeller',r'\usd{52970}',r'\gbp{52970}');r('3d-modeller',r'\usd{63899}',r'\gbp{63899}')
r('concept-artist',r'\usd{59427}',r'\gbp{59427}');r('concept-artist',r'\usd{50827}',r'\gbp{50827}')
for s in T:
    T[s]=re.sub(r'\\paragraph\{0(\d\.\d\d\.)\}',r'\\paragraph{\1}',T[s])
    T[s]=T[s].replace('Common moves. Dashed: neighbouring fields.','Common moves. The dashed boxes are neighbouring fields.')
    T[s]=T[s].replace('Common moves. Dashed: neighbouring work, often at the same time.','Common moves. The dashed boxes are neighbouring work, often done at the same time.')
    T[s]=T[s].replace('Common moves. Dashed: other forms of work.','Common moves. The dashed boxes are other forms of work.')
    T[s]=T[s].replace('Common moves. Dashed: where designers go on.','Common moves. The dashed boxes are neighbouring fields.')
    T[s]=T[s].replace('Common moves. Dashed: where they lead.','Common moves. The dashed boxes are neighbouring fields.')
    T[s]=T[s].replace(r'1\textonehalf{} to 3 years','1.5 to 3 years').replace('web sites','websites').replace('web site','website').replace('} Emails','} E-mails')
    # school column with a capital letter
    m=re.search(r'Country & (School|Agency|Vocational)[^\n]*\n',T[s])
    if m:
        a=m.end(); b=T[s].index('\\end{tab',a); seg=T[s][a:b]
        seg2=re.sub(r'(?m)^((?:France|Netherlands|Spain|Portugal|Brazil|India|Indonesia|Saudi Arabia|United States|United Kingdom) & )([a-z])',lambda k:k[1]+k[2].upper(),seg)
        T[s]=T[s][:a]+seg2+T[s][b:]
for s,l in {'ceramicist':['1100 hours','2000 hours','1150 ceram'],'jeweller':['1280 hours','3875 hours','1875 hours','1168 firms','2729 people'],'makeup-artist':['1510 hours'],'glassblower':['1860 square']}.items():
    for x in l: r(s,x,x[0]+','+x[1:],0)
r('playwright',r'\num{7848}','7,848')
C={'photographer':('A photographer at work.','A photographer makes a portrait of a potter while an assistant holds a reflector.'),
'camera-operator':('A camera operator at work.','A camera operator films a football match in the rain.'),
'cinematographer':('A cinematographer on a film set.','A cinematographer measures the light at the window of a film set.'),
'film-and-video-editor':('A film and video editor in an editing suite.','A film and video editor and the director look at a scene in the editing suite.'),
'film-director':('A film director at work with the crew.','A film director talks with two actors in the rain while the crew waits.'),
'screenwriter':('A screenwriter working on a script.','A screenwriter arranges the scenes of a film on cards on the kitchen wall.'),
'radio-and-tv-presenter':('A presenter in a radio studio.','A presenter in a radio studio; a colleague waves from behind the glass.'),
'production-designer':('A production designer with the scale model of a street.','A production designer and an assistant choose colours for the scale model of a street.'),
'sound-designer':('A sound designer recording a sound effect in a studio.','A sound designer breaks a stick of celery before the microphone for a sound effect.'),
'sound-engineer':('A sound engineer at a mixing desk.','A sound engineer sets the levels at the mixing desk while a drummer plays behind the glass.'),
'drone-camera-operator':('A drone camera operator flying a camera drone.','A drone camera operator flies a camera drone on a cliff; a sheep stands on the landing pad.'),
'circus-artist':('Circus artists in a training hall.','Circus artists train in a hall: one juggles and another walks on the wire.'),
'singer':('A singer in a recording studio.','A singer records a song; the sound engineer listens behind the glass.'),
'choreographer':('A choreographer teaching a movement to four dancers.','A choreographer shows a movement to four dancers.'),
'talent-agent':('A talent agent on the telephone beside a theatre stage.','A talent agent telephones in the wings while an actor bows to the audience.'),
'film-and-tv-producer':('A film and TV producer on the telephone at a planning wall.','A film and TV producer telephones and moves a card on the shooting plan.'),
'lighting-technician':('A lighting technician adjusting a spotlight above a stage.','A lighting technician adjusts a spotlight above a stage.'),
'stage-manager':('A stage manager following the script from the desk in the wings.','A stage manager follows the script at the desk in the wings.'),
'makeup-artist':('A makeup artist attaching a false moustache before a performance.','A makeup artist attaches a false moustache before a performance.'),
'documentary-maker':('A documentary maker filming a boatbuilder at work.','A documentary maker films a boatbuilder at work.'),
'actor':('Two actors rehearsing a scene while the director watches.','Two actors rehearse a scene while the director watches.'),
'dancer':('Dancers of a company in rehearsal with the rehearsal director.','Dancers of a company work with the rehearsal director.'),
'orchestral-musician':('Orchestral musicians at a rehearsal.','Orchestral musicians play at a rehearsal.')}
for s,(a,b) in C.items(): r(s,a,b)
r('makeup-artist','Prospects writes that','The British university careers guide writes that')
r('sound-engineer',"A production sound engineer in a large commercial theatre in Britain should ask for \\gbp{420} a day, a sound operator for\n\\gbp{340}. The union regards \\gbp{320} and \\gbp{260} as the lowest professional rates.","The British union recommends \\gbp{420} a day for a production sound engineer in a large commercial theatre and\n\\gbp{340} for a sound operator. It regards \\gbp{320} and \\gbp{260} as the lowest professional rates.")
r('piano-tuner',r'\paragraph{Demand.}',r'\paragraph{Few newcomers.}')
r('tattoo-artist','The narrow door is the studio, because a beginner needs an','The studios decide, because a beginner needs an')
r('documentary-maker','gives the best figures.','gives the pay by film.')
r('set-designer',r'\textbf{Carpenter} (Book 1)',r'\textbf{Carpenter and joiner} (Book 1)')
r('concert-promoter',r'\paragraph{How thin the margin is.}',r'\paragraph{Margins.}')
r('live-sound-engineer','The singer wants more of her own voice on the stage.','The singer wants a louder voice in the loudspeaker on the stage.')
r('art-dealer','34.8 thousand million dollars','34.8 billion dollars')
for s in T:
    if T[s]!=O[s]: open(D+s+'.tex','w').write(T[s])
print(sum(T[s]!=O[s] for s in T),'files')
