from h import *
from fin import fin
S='viticulturist'; p='vitic'
c=C(S,p,'viticulturist',66,intro="Pay counts from the first year as a trained vineyard worker who is on the way to running a vineyard. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 11-9013.00, 45-1011.00, 45-2092.00; ISCO-08 6112, 6111; SOC 2020 5111, 1211; ROME A1405; CBO 6125, 6120.\nNot read: plumpton.ac.uk vacancies (403), agriculture.gouv.fr/telecharger links (downloads).")
s=c.src; r=c.row
L='L\'Aventure du vivant (French Ministry of Agriculture), job page, '; U='https://www.laventureduvivant.fr/metiers/'
s('FR-LAV-CVIT',L+'head of viticulture',U+'chef-de-culture-viticole')
s('FR-LAV-AVIT',L+'vineyard worker',U+'agent-viticole')
s('FR-LAV-TVIT',L+'tractor driver in the vineyard',U+'agent-tractoriste-en-viticulture')
s('FR-LAV-DVIT',L+'director of a wine estate',U+'directeur-dexploitation-viticole')
s('FR-LAV-TEVI',L+'vineyard technician',U+'technicien-vignoble')
s('OIV-2025','International Organisation of Vine and Wine, State of the World Wine Sector in 2025, May 2026','https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf')
s('FR-AGR-PDL','Agreste Pays de la Loire, growing practices in vineyards 2019, February 2024','https://draaf.pays-de-la-loire.agriculture.gouv.fr/IMG/pdf/essentiel_2024_02_pkviti.pdf')
s('FR-AGR-OCC','Agreste Occitanie, survey of vineyards: plant protection in 2016, 2019','https://draaf.occitanie.agriculture.gouv.fr/IMG/pdf/presentation_enquete_viti2019_cle85d6c1.pdf')
s('FR-AGR-NA','Agreste Nouvelle-Aquitaine, plant protection in vineyards 2016, March 2019','https://draaf.nouvelle-aquitaine.agriculture.gouv.fr/IMG/pdf/AgresteNA_AR_64_201903phytoviti_cle4951bc.pdf')
s('US-DOL-NAPA','US Department of Labor, seasonal jobs, field worker (wine grapes), Napa, April to October 2026','https://seasonaljobs.dol.gov/jobs/H-300-26044-638675')
s('EU-WINE','European Commission, wine: planting authorisations','https://agriculture.ec.europa.eu/farming/crops/wine_en')
s('PT-BTE26','Portuguese labour bulletin 26 of 2026, farm agreement of Baixo Alentejo','https://bte.dgcp.mtsss.gov.pt/completos/2026/bte26_2026.pdf')
s('IP-ID-JT','Governor of Central Java, district minimum wages 2026, decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
r('fr-head','France, head of viticulture: in charge of the vineyard; plans all work after the growth of the vine and the weather, judges the state of vines and grapes, adjusts the work together with the cellar master or oenologist, leads permanent and seasonal workers, buys material, sprays and fertiliser, keeps the records; mostly outdoors in all seasons, variable hours in busy times','list','text','FR-LAV-CVIT')
r('fr-work','France, vineyard worker: prunes in winter by a fixed method, with pneumatic or electric shears; soil work and treatments from spring to the end of summer; lifts and ties shoots into the wires, removes surplus buds and suckers, trims, thins bunches, takes off leaves; harvest in September or October as cutter, carrier or driver; ridges the soil against frost; plants','list','text','FR-LAV-AVIT')
r('fr-trac','France, vineyard tractor driver: pruning in winter, then all machine work from spring to harvest: soil, weeds, spraying; pruning decides the quality of the wine and how long the vine lives','list','text','FR-LAV-TVIT')
r('fr-dir','France, director of a wine estate: follows vine and wine in quantity and quality, decides on new techniques with the head of viticulture and the cellar master, sets sales policy where the wine is not sold to a merchant, may travel to promote it','list','text','FR-LAV-DVIT')
r('fr-tech','France, vineyard technician of a cooperative: visits the members, recommends measures, follows traceability, keeps up with the rules','list','text','FR-LAV-TEVI')
r('fr-spray','France, vineyards, mean number of plant protection treatments a year: 20.0 in 2016, 18.0 in 2019, of which 12.7 and 10.1 against fungi; two products in one mix count as two; Loire basin 20.7 and 14.5; organic vineyards there 15 to 16 in 2019','20.0; 18.0; 12.7; 10.1; 14.5; 15-16','treatments','FR-AGR-PDL')
r('fr-spray2','France 2016: from 12 treatments a year in the Pyrénées-Orientales to 26 in the Gers, 20 in the country; mildew and powdery mildew are the target of almost all treatments against fungi in the basins of Occitanie','12; 26; 20','treatments','FR-AGR-OCC')
r('fr-spray3','France 2016: about 80 % of the treatment index is protection against fungi','80','%','FR-AGR-NA')
r('fr-yield','France, vineyards surveyed: 57 hectolitres a hectare in 2016 and 50.5 in 2019; Loire basin 42 and 39; the Loire harvest of 2019 was strongly reduced and very uneven','57; 50.5; 42; 39','hl a hectare','FR-AGR-PDL')
r('oiv','World 2025: 7.0 million hectares of vines, 0.8 % less than in 2024, the sixth year of decline; Spain 919,000; France 740,000 (4.4 % less); Portugal 171,000; India 197,000 (2.1 % more); Brazil 91,000 (9.6 % more); United States 415,000','7.0; 919; 740; 171; 197; 91; 415','million ha; thousand ha','OIV-2025')
r('oiv2','World 2025: vines are being pulled out in several large countries; the harvest was marked by early frost, too much rain and long drought in some countries','text','text','OIV-2025')
r('eu-auth','European Union: a new vineyard for wine needs a planting authorisation; the area may grow by at most 1 % a year in each country; the scheme runs until 2045','1; 2045','%; year','EU-WINE')
r('us-napa','United States, Napa, seasonal vineyard work April to October 2026: 18.71 an hour, 40 hours a week, from 7.00 to 14.30; three months of experience; suckering, leaf removal, thinning, moving wires, picking with knives by lamp light, repair of posts and trellis; frequent lifting up to 50 pounds, bending, rain, cold and wind','18.71; 40; 3; 50','USD an hour; hours; months; pounds','US-DOL-NAPA')
r('us-napac','Calculation from vitic:us-napa: 18.71 x 2,080 hours','38916.80','USD a year','US-DOL-NAPA')
r('pt-tec','Portugal, vine and wine technician of the Baixo Alentejo agreement (level 2, 1,023 a month): leads and shares all work from planting to bottling; with 9.50 more after each five years: 1,032.50; 1,042','1023; 1032.50; 1042','EUR a month','PT-BTE26')
a=2633700; ids=[round(a*x) for x in (1.0315,1.064,1.1677)]
r('id-pek','Calculation from indpay:id-jt-dist (Pekalongan district, 2,633,700) and indpay:id-sen: '+'; '.join(f'{x:,}' for x in ids),f'2633700-{ids[2]}','IDR a month','IP-ID-JT')
four(c,'fr',(12.51,16.48,(16.48,19.23),19.23),'hour',1820,2026,'SEEE',('minw:fr-smic','farmp:fr-insee','farmp:fr-insee','farmp:fr-insee'),'Legal minimum at the start; 35 hours a week.',('','lower end of the most frequent pay band of vine and fruit workers','the most frequent pay band of vine and fruit workers','upper end of the band'),desc=('','30,000 a year (farmp:fr-insee) divided by 1,820 hours','30,000 to 34,999 a year (farmp:fr-insee) divided by 1,820 hours','34,999 a year divided by 1,820 hours'),src='INSEE-BTS2023',unit='EUR an hour')
four(c,'nl',(2636.54,(2788.61,2864.65),3208.47,3924.22),'month',12,2026,'AAEE','farmp:nl-ot farmp:nl-otf','Agreement for open cultivation, worker II, one step a year; holiday allowance left out.',('','','all-round worker assumed','top of the working foreman assumed'),desc=('','','agreement for open cultivation (farmp:nl-ot), group F after five years, assumed','group G, top step, assumed for whoever leads the vineyard work'),src='NL-CAO-OT',unit='EUR a month')
four(c,'es',(17094,17440,17440,18054.76),'year','',2026,'AAAE',('farmp:es-cadc minw:es-smi','farmp:es-cadc','farmp:es-cadc','farmp:es-cadc'),'Agreement of the vineyards of Cádiz: specialist of the second class, raised to the legal minimum, then of the first.',('','','','foreman assumed'),desc='foreman of the agreement for the vineyards of Cádiz (farmp:es-cadc), assumed',src='ES-CADIZ-VID',unit='EUR a year')
four(c,'pt',(1023,1023,1032.5,1042),'month',14,2026,'AAAA','farmp:pt-al vitic:pt-tec','Agreement of the farmers of Baixo Alentejo, vine and wine technician; 14 payments, meal allowance left out.')
four(c,'br',(1884.75,1884.75,(2443,2972),2972),'month',13,2026,'SSEE',('farmp:br-rs','farmp:br-rs','farmp:br-cna','farmp:br-cna'),'Regional minimum of Rio Grande do Sul for farm workers.',('','','from the mean of the self-employed to that of employees','mean of employees in agribusiness'),desc=('','','from the mean of the self-employed to that of employees in agribusiness (farmp:br-cna)','mean of employees in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((12896,15262),(13988,16562),(13988,16562),(15262,18330)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('semi-skilled class assumed','skilled class assumed','skilled class assumed','highly skilled class assumed'),desc=('legal minimum of the semi-skilled class (farmp:in-month), assumed','legal minimum of the skilled class, assumed','the same','legal minimum of the highly skilled class, assumed'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(2633700,*ids),'month',12,2026,'SEEE',('indpay:id-jt-dist','vitic:id-pek','vitic:id-pek','vitic:id-pek'),'Legal minimum of the district of Pekalongan in Central Java, first year of work.',('','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service','minimum of the district times the seniority of the civil service'),desc='minimum of the district of Pekalongan times the seniority growth of the civil-service scale (vitic:id-pek)',src='IP-ID-JT',unit='IDR a month')
c.P.append(['sa','none','','','','','','','','barten:sa-ban','',''])
four(c,'us',(38916.80,46670,59320,75290),'year','',2025,'EEEE',('vitic:us-napac','farmp:us-w1','farmp:us-w1','farmp:us-w1'),'Then national wages of supervisors of farm crews.',('one seasonal post in Napa, 2026','25th percentile','median','75th percentile'),desc=('advertised rate of one seasonal post in Napa (vitic:us-napac)','25th percentile of supervisors of farm crews (farmp:us-w1)','median (farmp:us-w1)','75th percentile (farmp:us-w1)'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(25775.88,29964,(35004.4,36016.7),38716.7),'year','',2026,'SEEE',('minw:uk-nlw cropf:uk-basis','farmp:uk-ashe','farmp:uk-ashe','farmp:uk-ashe'),'Legal minimum for 39 hours a week.',('','median of farm workers, 2025','median of farmers in employment to the upper quarter of farm workers','median of farm managers'),desc=('','median of farm workers (farmp:uk-ashe)','median of farmers in employment to the 75th percentile of farm workers (farmp:uk-ashe)','median of managers in farming and horticulture (farmp:uk-ashe)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Viticulturist',no=66,prefix=p,codes='O*NET-SOC 11-9013.00, 45-1011.00, 45-2092.00; ISCO-08 6112, 6111; SOC 2020 5111, 1211; ROME A1405; CBO 6125, 6120',art='a viticulturist',plural='viticulturists',
img='viticulturist-pruning',cap='Winter pruning. Which cane stays decides next autumn\'s grapes.',
glance=[('The job','Grows grapes: prunes, trains and protects the vines until the harvest.','vitic:fr-head, vitic:fr-work'),
('Route in','Wine school or practice in the vineyard; for the post of head usually two years after school.','farmst:fr-vb, farmst:pt-esac'),
('Licence','None; in France a certificate for spraying. In Saudi Arabia the job does not exist: making alcohol is illegal.','farmst:fr-certi, barten:sa-ban'),
('Pay','From GLANCE0; ten years on, from GLANCE10.',''),
('Hours','Outdoors all year; long days in spring and at harvest.','vitic:fr-head'),
('Workplace','Wine estates, cooperatives, vine nurseries, contractors, one\'s own vines.','vitic:fr-head, vitic:fr-tech')],
job=[("The winemaker works from the press onwards. Everything before that belongs to the viticulturist: the plant, the soil, the leaves, and grapes that are ripe and healthy on the right day.",'vitic:fr-head'),
('Winter.',"Pruning, for weeks, vine after vine, with electric or pneumatic shears. It follows a fixed method for each region. The French job page puts it plainly: the cut decides the quality of the wine and how long the vine will live.",'vitic:fr-work, vitic:fr-trac'),
('Spring.',"Buds that would crowd the plant are rubbed off, suckers at the foot removed. The shoots grow fast now and are lifted between the wires before the wind breaks them.",'vitic:fr-work'),
('Summer.',"Trimming the tops, plucking leaves so that air and light reach the bunches, sometimes cutting off part of the crop so that the rest ripens better.",'vitic:fr-work'),
('Mildew.',"The great enemy is a fungus, or rather two. French vineyards received 18 treatments on average in 2019, after 20 three years earlier. Four fifths of the treatment index was protection against fungi. In the dry Roussillon it was 12 in 2016, in the wetter Gers 26.",'vitic:fr-spray, vitic:fr-spray2, vitic:fr-spray3'),
('Judging the grapes.',"All summer the viticulturist walks the rows and asks the same questions. Are the leaves healthy? Is the plant thirsty? Will this plot ripen before that one? The work is changed accordingly, and an adviser may be called in for a second opinion.",'vitic:fr-head'),
('Soil.',"Ploughing, mowing between the rows, heaping earth over the feet of the vines against the frost.",'vitic:fr-work, vitic:fr-trac'),
('Harvest.',"By hand with cutters and carriers, or with a machine that straddles the row. The viticulturist and the winemaker settle the day together.",'vitic:fr-work, vitic:fr-head'),
('People and paper.',"The head of a vineyard hires the seasonal crew, trains it, buys shears, posts and sprays, and records what was done on every plot.",'vitic:fr-head')],
people='48/80/64, 28/58/42, 24/62/42, 32/70/52, 30/64/46',reason=(98,13,102,12),why='judging plants and weather, planning a season, reading labels and rules',
day=[('6.45.',"May. Dew on the leaves, wet boots after two rows.",'vitic:fr-head'),
('7.15.',"First the bottom plot, where the fog sits. Turn a leaf: a pale, oily spot. Another one three vines on. Mildew.",'vitic:fr-head, vitic:fr-spray2'),
('8.00.',"Weather map, rain on Thursday. So the sprayer goes out tomorrow at five, before the wind.",'vitic:fr-head, vitic:fr-trac'),
('9.00.',"The crew is lifting wires. A new worker ties too tight; one demonstration, slowly, then another by the worker.",'vitic:fr-head, vitic:fr-work'),
('11.30.',"Phone: the box of clips is still at the dealer's.",'vitic:fr-head'),
('13.30.',"With the winemaker through the old Carignan. How many bunches a vine? Eight. Two too many.",'vitic:fr-head'),
('15.45.',"One tractor drips oil. Cardboard under it, a look at the hose.",'vitic:fr-head'),
('17.00.',"Today's plots go into the record: who, what, which product. Swallows over the yard.",'vitic:fr-head')],
routes=[("The vineyard takes people at several levels: with a pair of shears and no papers, with a school certificate, or with a degree.",'vitic:fr-work, farmst:fr-vb'),
('School.',"France trains for the vineyard at every level: an apprenticeship of two years for the \\loc{CAPA}, three for the vocational baccalaureate, then the \\loc{BTSA} in vines and wine. In Spain the general course for farm crops takes 2,000 hours.",'farmst:fr-len, farmst:fr-vb, farmst:es-tpa'),
('Machines.',"Tractor work is a branch of its own in the vineyard. The driver prunes with the others in winter and then looks after soil, weeds and spraying from spring to the harvest.",'vitic:fr-trac'),
('Portugal.',"Coimbra offers two years on vines and wine after secondary school, with 30 places a year.",'farmst:pt-esac'),
('Practice first.',"In Napa a seasonal vineyard post for 2026 asked for three months of experience with wine grapes, and no diploma. Whoever returns season after season learns every task of the year.",'vitic:us-napa'),
('University.',"Heads of larger vineyards often have a degree in agronomy or in vines and wine. They answer for the technical side and must hold their own in a talk with the oenologist.",'vitic:fr-head'),
('A vineyard of one\'s own.',"In the European Union nobody may simply plant one. A new vineyard for wine needs an authorisation, and in each country the area may grow by one per cent a year at most. Whoever has none can buy or rent vines that already stand.",'vitic:eu-auth')],
fig1=routes(['Lower\\\\ secondary school','Wine or\\\\ farm school','Seasons in\\\\ the vineyard','Two years of\\\\ vines and wine','Viticulturist','Head of\\\\ viticulture','Own estate']),
fig1led='farmst:fr-len, farmst:fr-vb, vitic:us-napa',fig1cap='Usual routes in countries with wine schools.',
rt=dict(fr=(r"\loc{CAPA}, \loc{bac pro} or \loc{BTSA} in vines and wine",'2 to 3 years each','lower secondary school','farmst:fr-len, farmst:fr-vb'),
nl=(r"\loc{mbo} in plant production; practice",'2 to 4 years','school certificate, or none','stappr:nl-roa-bbl3-level, farmp:nl-otf'),
es=(r"\loc{Técnico en Producción Agropecuaria}",'2,000 hours','lower secondary certificate or test','farmst:es-tpa'),
pt=("technical course, vines and wine",'2 years','secondary school, or test from 23','farmst:pt-esac'),
br=(r"\loc{Técnico em Fruticultura}, or practice",'1,350 hours','secondary school','farmst:br-senar'),
**{'in':("degree in agriculture or horticulture",'4 years','national entrance test','farmst:in-icar')},
id=("degree in agronomy, or practice",'4 years','test of the university','scist:id-ugm, dev:id-s1'),
sa=("none: making alcohol is illegal",'--','--','barten:sa-ban'),
us=("seasons in the vineyard; degree",'months to 4 years','none for seasonal work','vitic:us-napa, scist:us-calpoly-agr'),
uk=("apprenticeship or college course",'18 months','some GCSEs','farmst:uk-gfw, farmst:uk-ncsfr')),
sel=[("The name of the place counts for something here.",'farmst:fr-vb'),
('Beaune.',"The wine school in Burgundy had 32 places in its \\loc{BTSA} and 276 candidates in 2026. 168 could be offered a place; 29 enrolled.",'farmst:fr-vb'),
('Libourne-Montagne.',"Close to Saint-Émilion 179 candidates applied for 27 places. All 126 who were ranked could have had an offer, and nine of them enrolled.",'farmst:fr-vl'),
('Carcassonne.',"135 candidates, 28 places, 118 could be offered one, 18 enrolled.",'farmst:fr-vc'),
('Coimbra.',"30 places for vines and wine; at least 15 students are needed for the course to run.",'farmst:pt-esac'),
('California.',"The state polytechnic at San Luis Obispo selected 2,922 of 7,038 first-year applicants to its college of agriculture in 2025.",'scist:us-calpoly-agr'),
('What schools cannot give.',"A good pruner is quick and still thinks before each cut. The method can be taught in a day or two; the eye for a plant comes with thousands of cuts.",'vitic:fr-work, vitic:fr-trac')],
st=dict(fr=(r"Wine school of Beaune, \loc{BTSA}",'32 places; 168 of 276 could be offered one (2026)','farmst:fr-vb'),
nl=(r'\loc{mbo} colleges, plant production','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'\loc{Producción Agropecuaria}, middle grade','certificate, or test from 17','farmst:es-tpa'),
pt=('Escola Superior Agrária de Coimbra','30 places, vines and wine','farmst:pt-esac'),
br=('Unesp, agronomy','6.8 candidates a place at one campus','scist:br-unesp'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, agronomy','80 places','scist:id-ugm'),
sa=('none','--','barten:sa-ban'),
us=('Cal Poly, agriculture and environment','2,922 of 7,038 selected (2025)','scist:us-calpoly-agr'),
uk=('Apprenticeship, general farm worker','18 months; crop option','farmst:uk-gfw')),
meas="Pay before tax of trained people employed in vineyards, or in farm crops where a country has no figure for vines. Owners' incomes are in the text. In Saudi Arabia, where making alcohol is illegal, the job does not exist. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger.",
measled=meas(c),
pay=[('Owners.',"In 2024 French estates with vines for quality wine made \\eur{32100} for each full-time farmer, before social contributions. Those with other wine made \\eur{19000}. Bottles sold under one's own label and grapes sold to a cooperative are different businesses.",'farmp:fr-rica, vitic:fr-dir'),
('A bad year.',"In 2019 French vineyards gave 50.5 hectolitres a hectare, after 57 in 2016. On the Loire the harvest was 39, and very uneven from one plot to the next.",'vitic:fr-yield'),
('Employees in France.',"Workers for vines and fruit most often earn between \\eur{30000} and \\eur{34999} a year. That is one step above vegetable growers, whose most frequent band ends at \\eur{25999}.",'farmp:fr-insee'),
('Cádiz.',"The sherry vineyards have an agreement of their own. In 2026 a permanent specialist of the first class earns \\eur{40.00} a day, a casual worker \\eur{10.13} an hour, and \\eur{9.36} in the harvest.",'farmp:es-cad'),
('Portugal.',"The farm agreement of Baixo Alentejo names a vine and wine technician, who leads the work from the planting to the bottling: \\eur{1023} a month, 14 times a year.",'vitic:pt-tec'),
('Napa.',"\\usd{18.71} an hour was offered for a season of vineyard work in 2026.",'vitic:us-napa'),
('The Netherlands.',"The few Dutch wine growers work under the agreement for open cultivation. A second-level worker starts at \\eur{2636.54} a month, a working foreman ends at \\eur{3924.22}.",'farmp:nl-ot, farmp:nl-otf'),
('Supervisors.',"American supervisors of farm crews earned \\usd{59320} in the middle in 2025. One in ten had more than \\usd{91770}.",'farmp:us-w1')],
cond=[('Outside.',"The vineyard is a workplace for all seasons. Pruning goes on in frost and drizzle, leaf work in full July sun.",'vitic:fr-head, vitic:fr-work'),
('The body.',"Bending, kneeling, walking slopes, lifting: the Napa post names loads up to 50 pounds, nearly 23 kilograms, and work in rain, cold and strong wind.",'vitic:us-napa'),
('The hours.',"In that post the day ran from seven to half past two. At harvest some grapes are picked at night by lamplight, with a small vehicle carrying the lamps.",'vitic:us-napa'),
('Sprays.',"Mixtures against mildew and insects go out many times a year, organic vineyards included: on the Loire those needed 15 to 16 treatments in 2019, mainly with sulphur and copper. In France whoever handles them holds a certificate that is valid for five years.",'vitic:fr-spray, vitic:fr-cu, farmst:fr-certi'),
('Alone or in a crew.',"A small estate leaves one person alone with the vines for much of the winter. A large one has a permanent team with a foreman, and at peak times a second team of seasonal workers who must be shown everything.",'vitic:fr-work, vitic:fr-head'),
('Seasons and contracts.',"The crew is small in February and large in September. The Spanish agreements list permanent, seasonal and casual workers separately.",'farmp:es-cad, vitic:fr-head'),
('Weather and market.',"Frost, too much rain and drought all cut harvests somewhere in 2025. The world's vineyards have shrunk for six years in a row, and in 2025 France alone had 4.4 per cent less than the year before.",'vitic:oiv, vitic:oiv2')],
fig2=moves(['Seasonal\\\\ worker','Vineyard\\\\ worker','Head of\\\\ viticulture','Estate\\\\ director'],['Tractor\\\\ driver','Adviser of a\\\\ cooperative','Winemaker','Own\\\\ vines']),
fig2led='vitic:fr-head, vitic:fr-dir, vitic:fr-tech',fig2cap='Common moves. Dashed: beside the vineyard work.',
lead=[('Head of viticulture.',"In charge of all plots of an estate, between the crew and the technical director. The post is also called \\loc{régisseur} in France.",'vitic:fr-head'),
('Director.',"Runs vines, cellar, sales and accounts for the owners, and may travel to present the wine.",'vitic:fr-dir'),
('Adviser.',"Cooperatives employ technicians who visit the members' vineyards, recommend what to do and check that the grapes meet the rules of the label.",'vitic:fr-tech'),
('The cellar.',"With a further course in winemaking some change sides. The Portuguese agreement does not separate the two: its technician works from planting the vine to filling the bottles.",'vitic:fr-dir, vitic:pt-tec'),
('Nurseries and contractors.',"Young vines come from nurseries, which employ heads of cultivation too. Harvesting firms such as the one in Napa send their crews from estate to estate.",'vitic:fr-head, vitic:us-napa'),
('Where vines are planted.',"Not everywhere is shrinking. Brazil's vineyards grew by 9.6 per cent in 2025 to 91,000 hectares, India's by 2.1 per cent to 197,000.",'vitic:oiv')],
rel=[r"\textbf{Oenologist and winemaker} (\cref{ch:winemaker}): takes over when the grapes reach the press.",r"\textbf{Market gardener} (\cref{ch:market-gardener}): many crops, sold fresh.",
r"\textbf{Crop farmer} (\cref{ch:crop-farmer}): yearly crops on large fields.",r"\textbf{Agricultural adviser} (this book): visits growers and tells them what to try.",
r"\textbf{Agronomist} (this book): studies soils, plants and their diseases."],
prompt="""A sloping vineyard in winter, low morning sun and a little frost on the grass: a viticulturist of about fifty, of southern European appearance, in a plain work jacket, woollen hat and gloves, prunes a bare vine with
electric shears, a wire trellis running away behind; cut canes on the ground. Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('fr-cu','France, Loire 2019: organic vineyards use mainly copper and sulphur against fungi','text','text','FR-AGR-PDL')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
