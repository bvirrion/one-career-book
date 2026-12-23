from h import *
from fin import fin
S='crop-farmer'; p='cropf'
c=C(S,p,'crop farmer',62,intro="Pay counts from the first year as a trained worker who runs a crop, or as head of one's own farm. Shared rows: `farmp`, `farmst`, `minw`, `indpay`, `scist`.\nCodes (not printed): O*NET-SOC 11-9013.00, 45-2091.00; ISCO-08 6111, 6114, 1311; SOC 2020 5111, 1211; ROME A1416; CBO 6120, 3211-05.\nNot read: nass.usda.gov (closed by robots.txt), bps.go.id (403), jobs.rothamsted.ac.uk (410).")
s=c.src; r=c.row
s('FR-LAV-CCG','L\'Aventure du vivant (French Ministry of Agriculture), job page, head of cultivation, field crops','https://www.laventureduvivant.fr/metiers/chef-de-culture-grande-culture')
s('US-ONET-9013','O*NET OnLine, farmers, ranchers and other agricultural managers (11-9013), details','https://www.onetonline.org/link/details/11-9013.00')
s('US-ONET-9013S','O*NET OnLine, farmers, ranchers and other agricultural managers (11-9013), summary','https://www.onetonline.org/link/summary/11-9013.00')
s('US-ONET-4521','O*NET OnLine, agricultural equipment operators (45-2091)','https://www.onetonline.org/link/summary/45-2091.00')
s('SA-IRSHAD-MC','Human Resources Development Fund, careers guide, mixed crops grower (611401)','https://irshad.hrdf.org.sa/en/careers/search-job/4116')
r('fr-ccg','France, head of cultivation on field crops: draws up the cropping plan; watches the crops and programmes the work; respects the specifications signed; runs irrigation; gives instructions and targets to workers and drivers; copes with bad weather and breakdowns; makes trials (early sowing, later treatment); at harvest organises combines, tractors and lorries with the cooperative','list','text','FR-LAV-CCG')
r('fr-ccg2','France, the same: a large part of the time in the office with plans and data; records soil analyses, fertiliser, water, yields; stocks of fertiliser and fuel; orders spare parts, proposes new machines with quotations; hours, leave and safety of the staff','list','text','FR-LAV-CCG')
r('us-tasks','United States, farmers and farm managers: keep records of growth and production (importance 86 of 100), react to pests, drought and fire (78), reports asked by law (74), accounts (72), negotiate with buyers (69), analyse soil for fertiliser (68), analyse markets to decide how much land goes to each crop (61)','86; 78; 74; 72; 69; 68; 61','of 100','US-ONET-9013')
r('us-cond','United States, farmers and farm managers, scores of 0 to 100: work outdoors in all weathers 95; freedom to take decisions 89; freedom to set tasks and goals 88','95; 89; 88','of 100','US-ONET-9013')
r('us-n','United States, farmers, ranchers and other managers of farms: 788,700 in 2025; decline of one per cent or more to 2035; 70,800 openings a year','788700; 70800','persons; openings','US-ONET-9013S')
r('us-eq','United States, operators of farm machines: 66,900 in 2025; growth of 7 per cent or more to 2035; mix chemicals and seed into sprayer and drill, attach implements, adjust and repair, drive trucks','66900; 7','persons; %','US-ONET-4521')
r('nl-allr','Netherlands, all-round worker: prepares the soil with several machines in one pass; sows, plants and harvests by machine; controls growth and climate; maintains tractors and records data; guides new and temporary workers; plans the day after an agreed schedule','list','text','NL-CAO-OT')
r('sa-mc','Saudi Arabia, careers guide of the state fund, mixed crops grower: soil fertility, disease and pest control, machinery, storage, staff; intermediate school','list','text','SA-IRSHAD-MC')
r('uk-basis','Calculation: legal minimum of 12.71 an hour (minw:uk-nlw) for 39 hours x 52 weeks: 25,775.88','25775.88','GBP a year','UK-WAL-AG')
r('id-dem','Calculation from indpay:id-jt-dist (district minimum of Demak, 3,122,805) and indpay:id-sen: 3,221,173; 3,322,665; 3,646,499','3122805-3646499','IDR a month','IP-ID-JT')
s('IP-ID-JT','Government of Central Java, district minimum wages 2026 by decision 100.3.3.1/505 of 2025','https://jdih.jatengprov.go.id/inventarisasi-hukum/file/kepgub_100-3-3-1-505_th_2025/sk_100.3.3.1-505_th_2025_auten.pdf')
four(c,'fr',((13.37,13.99),14.79,15.79,17.07),'hour',1820,2026,'EEEE','farmp:fr-pay farmp:fr-steps farmp:fr-guide','Farm agreement of July 2026, 35 hours a week, for an employee who runs the crop.',('steps 5 and 6 assumed','step 7 assumed','step 8 assumed','step 9 assumed'),desc=('farm agreement (farmp:fr-pay), steps 5 and 6, assumed for a trained worker','farm agreement, step 7, assumed','farm agreement, step 8, the step of the head of an orchard in the official guide (farmp:fr-guide)','farm agreement, step 9, assumed'),src='FR-IDCC7024-11',unit='EUR an hour')
four(c,'nl',(2712.57,(2909.28,3008.46),3208.47,3506.01),'month',12,2026,'AAAA','farmp:nl-ot farmp:nl-otf','Agreement for open cultivation, all-round worker, one step a year up to the eighth; holiday allowance left out.')
four(c,'es',(17399.20,17399.20,18269.16,19139.12),'year','',2026,'AAAA',('farmp:es-av','farmp:es-av','farmp:es-avc','farmp:es-avc'),'Farm agreement of the province of Ávila, group of the drivers of tractors and combines, with 5 per cent more after each four years.')
four(c,'pt',(975,975,984.50,994),'month',14,2026,'AAAA','farmp:pt-al','Agreement of the farmers of the Baixo Alentejo, operator for crops; 14 payments, with 9.50 euros more after each five years; meal allowance left out.')
four(c,'br',(2407.90,2407.90,2972,(2972,8502)),'month',13,2026,'SSEE',('farmp:br-pr','farmp:br-pr','farmp:br-cna','farmp:br-cna'),'Regional minimum of Paraná for technicians of middle level.',('','','mean of the employees of agribusiness','from the mean of the employees to that of the employers of agribusiness'),desc=('','','mean income of agribusiness employees (farmp:br-cna)','from the mean of employees to the mean of employers in agribusiness (farmp:br-cna)'),src='BR-CNA-2T26',unit='BRL a month')
four(c,'in',((13988,16562),(13988,16562),(15262,18330),(15262,18330)),'month',12,2026,'EEEE','farmp:in-month minw:in-agri','Legal minimum for farm work in the central sphere, 26 days a month.',('skilled class assumed','skilled class assumed','highly skilled class assumed','highly skilled class assumed'),desc=('legal minimum of the skilled class (farmp:in-month), assumed','the same','legal minimum of the highly skilled class (farmp:in-month), assumed','the same'),src='MW-IN-SGC',unit='INR a month')
four(c,'id',(3122805,3221173,3322665,3646499),'month',12,2026,'SEEE',('indpay:id-jt-dist','cropf:id-dem','cropf:id-dem','cropf:id-dem'),'Legal minimum of the district of Demak in Central Java, first year of work.',('','minimum of Demak times the seniority of the civil service','minimum of Demak times the seniority of the civil service','minimum of Demak times the seniority of the civil service'),desc='minimum of Demak times the seniority growth of the civil-service scale (cropf:id-dem)',src='IP-ID-JT',unit='IDR a month')
r('sa-c','Calculation from indpay:sa-a, indpay:sa-c and farmp:sa-ord for a farm worker with a school certificate: class A at the start 3,000; class C after two years 4,280; three years later 4,895; eight years later 5,920','3000; 4280; 4895; 5920','SAR a month','IP-SA-WAGE')
s('IP-SA-WAGE','Ministry of Human Resources (Saudi Arabia), rules and pay table of government wage earners, with the list of job titles','https://www.hrsd.gov.sa/sites/default/files/2025-11/layht-alm-ynyn--ly-bnd-alajwr-fy-aljhat-aladaryt.pdf')
four(c,'sa',(3000,4280,4895,5920),'month',12,2026,'SSSS','cropf:sa-c farmp:sa-ord','Pay table of government wage earners, farm worker with a school certificate, who moves up to class C after two years; for Saudi nationals only.')
four(c,'us',((36810,41730),41730,(66300,89900),89900),'year','',2025,'EEEE','farmp:us-w1','National wages: operators of farm machines first, managers of farms later.',('25th percentile to the median of machine operators','median of machine operators','25th percentile to the median of farm managers','median of farm managers'),desc=('25th percentile to the median of machine operators (farmp:us-w1)','median of machine operators (farmp:us-w1)','25th percentile to the median of farm managers (farmp:us-w1)','median of farm managers (farmp:us-w1)'),src='US-ONET-LW',unit='USD a year')
four(c,'uk',(25775.88,(25775.88,35004.40),35004.40,(38716.70,50000)),'year','',2026,'SEEE',('minw:uk-nlw cropf:uk-basis','farmp:uk-ashe','farmp:uk-ashe','farmp:uk-ashe farmst:uk-ncsfr'),'Legal minimum for 39 hours a week, above the starting pay named by the careers service.',('','from the legal minimum to the median of farmers in employment','median of farmers in employment','from the median of farm managers to the careers service\'s figure for experienced farmers'),desc=('','from the legal minimum to the median of farmers in employment (farmp:uk-ashe)','median of farmers in employment (farmp:uk-ashe)','from the median of farm managers (farmp:uk-ashe) to the careers service (farmst:uk-ncsfr)'),src='ONS-ASHE-T14',unit='GBP a year')
d=dict(slug=S,title='Crop farmer',no=62,prefix=p,codes='O*NET-SOC 11-9013.00, 45-2091.00; ISCO-08 6111, 6114, 1311; SOC 2020 5111, 1211; ROME A1416; CBO 6120, 3211-05',art='a crop farmer',plural='crop farmers',
img='crop-farmer-wheat',cap='Rubbing out an ear of wheat in the hand. Hard grains mean that the combine can come.',
glance=[('The job','Grows cereals, oilseeds, potatoes, beet or fodder on open fields, and decides what goes where and when.','cropf:fr-ccg, cropf:us-tasks'),
('Route in','Agricultural school or college, or years of practice at home. Most European farmers have only the second.','farmst:es-tpa, farmst:uk-ncsfr, farmst:eu-train'),
('Licence','A certificate for spraying pesticides in France and, for restricted products, in the United States.','farmst:fr-certi, farmst:us-pest'),
('Pay','As an employee, from GLANCE0; ten years on, from GLANCE10. Self-employed farmers live on what is left over.',''),
('Hours','38 a week in the Dutch agreement; French farmers on their own account work 53.','farmp:nl-otf, farmst:fr-hrs'),
('Status','Often self-employed on a family farm; salaried on large ones.','cropf:fr-ccg, farmst:fr-hrs')],
job=[("Wheat, maize, rapeseed, potatoes, sugar beet: the seed goes into the ground in autumn or spring, and the year is decided on a few days in summer or autumn. In between lies a long row of decisions.",'cropf:fr-ccg, cropf:us-tasks'),
('The plan.',"Which crop on which field? The cropping plan answers this months ahead. It depends on the soil, on what grew there before, on contracts, and on what the market is likely to pay.",'cropf:fr-ccg, cropf:us-tasks'),
('Soil.',"Samples go to a laboratory. The result tells how much fertiliser a field needs, and how much would be money thrown away.",'cropf:us-tasks, cropf:fr-ccg2'),
('Sowing.',"Several implements work behind one tractor in a single pass. The seed drill has to be set to the right depth and distance. The all-round worker who sits in the cab also notes what was done, and hands the figures on.",'cropf:nl-allr, cropf:us-eq'),
('Watching.',"The farmer walks the fields. Weeds, fungi, beetles, dry corners: each has its moment at which something can still be done.",'cropf:fr-ccg, cropf:us-tasks'),
('Spraying and spreading.',"Products are mixed, the sprayer is filled, the wind is checked. What was used, how much and where goes into the records.",'cropf:us-eq, cropf:fr-ccg2'),
('Water.',"Where it is dry, irrigation has to be set, moved and paid for.",'cropf:fr-ccg'),
('Harvest.',"Combines, tractors and lorries must be in the right place on the few dry days. The head of cultivation arranges this with the cooperative that takes the grain.",'cropf:fr-ccg'),
('Selling.',"Farmers negotiate with buyers over sale, storage and transport. They follow prices, and prices also decide how much land each crop gets next year.",'cropf:us-tasks'),
('Machines and people.',"Spare parts, quotations for a new drill, fuel. On larger farms also working hours, leave and safety of the staff.",'cropf:fr-ccg2'),
('The desk.',"A French head of cultivation spends a large part of the week on plans and data. In the United States record keeping comes out as the most important task of all.",'cropf:fr-ccg2, cropf:us-tasks'),
('Trials.',"One strip is sown ten days early, another treated later. In August the weighbridge gives the answer.",'cropf:fr-ccg')],
people='58/90/76, 36/72/54, 28/72/50, 30/72/52, 26/58/42',reason=(100,14,108,12),why='planning a year ahead, mechanics, dealing with risk that nobody controls',
day=[('6.10.',"End of July. The dew is still on the wheat. An ear rubbed out in the palm: the grains are hard. Perhaps at noon.",'cropf:fr-ccg'),
('7.00.',"Grease the combine, clean the filters, check the knives. One belt looks tired. The spare part is in the shed, for once.",'cropf:us-eq'),
('9.00.',"At the desk: invoices, the spraying record for the beet, a call from the grain merchant. The price has fallen by four euros a tonne since Friday.",'cropf:us-tasks, cropf:fr-ccg2'),
('11.45.',"The first sample shows 15.2 per cent moisture. Too wet for the store. Another hour of sun.",'cropf:fr-ccg'),
('13.00.',"Off. The combine crawls along the long side, two trailers take turns. Dust, noise, the radio.",'cropf:fr-ccg'),
('16.20.',"Stop. Something is knocking in the header. A stone. Twenty minutes with a spanner, one bruised knuckle.",'cropf:us-eq, cropf:fr-ccg'),
('19.30.',"Sandwiches on the tailgate. Thunderstorms are forecast for the night, and nine hectares are still standing.",'cropf:fr-ccg, farmst:uk-ncsfw'),
('23.10.',"The last trailer rolls into the yard with its lights on. The first drops fall on the concrete.",'cropf:fr-ccg, farmst:fr-hrs')],
routes=[("Many crop farmers were born on the farm they run. Of the farm managers in the European Union, 71 per cent have learnt by practice alone. One in ten has a full agricultural training.",'farmst:eu-train'),
('Vocational school.',"Spain's \\loc{Producción Agropecuaria} takes 2,000 hours, and India has skill courses for growers of cereals and of rice by several methods. In Brazil the rural service Senar trains technicians free of charge.",'farmst:es-tpa, farmst:in-cer, farmst:in-pad, farmst:br-senar'),
('Two years after secondary school.',"In France that means the \\loc{BTSA}. 70 per cent of its holders have work one year later. Portugal has two-year courses too, with a test for those over 23.",'farmst:fr-res, farmst:pt-esac'),
('University.',"A degree in agriculture is common among those who run large American farms: O*NET puts the job among those that mostly need a bachelor's degree.",'cropf:us-deg, scist:us-calpoly-agr'),
('Later in life.',"The French \\loc{BPREA} is made for adults who want to take over a farm. 156 public centres teach it, and the certificate opens the right to start-up aid.",'farmst:fr-bprea'),
('Land.',"Training is the smaller obstacle. Land, machines and stock have to be bought, rented or inherited. In Burgundy and Franche-Comté the start-up grant for farmers under 41 runs from \\eur{25500} to \\eur{72000}; it is paid in parts, the last after four years.",'farmst:fr-dja'),
('Spraying.',"France asks for the \\loc{Certiphyto}, valid for five years. It comes with a recent diploma, after a course, or by a test of an hour and a half.",'farmst:fr-certi')],
fig1=routes(['Secondary\\\\ school','Agricultural college,\\\\ 2 to 4 years','Vocational school\\\\ or apprenticeship','Work on\\\\ several farms','Crop farmer','Head of a\\\\ larger farm','Adviser or\\\\ merchant']),
fig1led='farmst:uk-ncsfr, farmst:es-tpa, cropf:fr-ccg',fig1cap='Usual routes. The family farm runs beside all of them.',
rt=dict(fr=(r"\loc{bac pro} or \loc{BTSA} in crop production; \loc{BPREA} for adults",'3 to 5 years','lower secondary school','farmst:fr-res, farmst:fr-bprea'),
nl=(r"\loc{mbo} in plant production",'3 to 4 years','school certificate','stappr:nl-roa-bbl3-level, cropf:nl-allr'),
es=(r"\loc{Técnico en Producción Agropecuaria}",'2,000 hours','lower secondary certificate or test','farmst:es-tpa'),
pt=("higher technical course or degree in farming",'2 to 3 years','secondary school, or test from 23','farmst:pt-esac'),
br=(r"\loc{Técnico em Agropecuária}",'1,400 hours','secondary school','farmst:br-senar'),
**{'in':("family farm; skill course; B.Sc. Agriculture",'months to 4 years','school, or practice','farmst:in-cer, farmst:in-icar')},
id=("family farm; degree in agronomy",'4 years','national or own test of the university','scist:id-ugm, dev:id-s1'),
sa=("intermediate or vocational school",'3 years','primary school','cropf:sa-mc'),
us=("practice; bachelor in agriculture",'4 years','high school','cropf:us-deg, scist:us-calpoly-agr'),
uk=("college, apprenticeship or degree",'2 to 4 years','GCSEs or A levels','farmst:uk-ncsfr')),
sel=[("Nobody selects a farmer's child for the family farm. Schools and universities do choose, some of them strictly.",'scist:fr-acse-genech, farmst:fr-dja'),
('France.',"479 candidates applied for the 78 places of the \\loc{BTSA} in farm management at Genech in 2026. The school could have made an offer to 358 of them.",'scist:fr-acse-genech'),
('Brazil.',"The agronomy degree of the São Paulo state university drew 6.8 candidates a place.",'scist:br-unesp'),
('United States.',"Cal Poly in California selected 2,922 of 7,038 applicants for its college of agriculture and environment in 2025.",'scist:us-calpoly-agr'),
('Indonesia.',"Gadjah Mada in Yogyakarta offers 80 places in agronomy.",'scist:id-ugm'),
('India.',"One national test leads to 13 bachelor degrees around farming. 6,002 places were filled through it for 2025--26.",'farmst:in-icar'),
('Those who come after.',"In England 6.8 per cent of the principal farmers are under 35 years old, and 36 per cent are 65 or older. In the Netherlands one farm in ten has a farmer under 40.",'farmst:uk-wf, farmst:nl-young')],
st=dict(fr=(r"Institut agricole de Genech, \loc{BTSA}",'78 places; 358 of 479 could be offered one (2026)','scist:fr-acse-genech'),
nl=(r'\loc{mbo} colleges, plant production','open entry with a school certificate','stappr:nl-roa-bbl3-level'),
es=(r'\loc{Producción Agropecuaria}, middle grade','certificate, or test from 17','farmst:es-tpa'),
pt=('Universidade de Lisboa, agronomic engineering','national competition','scist:pt-ul-engenharia-agronomica'),
br=('UNESP, agronomy','6.8 applicants a place','scist:br-unesp'),
**{'in':('Agricultural universities, common test','6,002 places (2025--26)','farmst:in-icar')},
id=('Universitas Gadjah Mada, agronomy','80 places','scist:id-ugm'),
sa=('Vocational and intermediate schools','no figure found','cropf:sa-mc'),
us=('Cal Poly, agriculture and environment','2,922 of 7,038 selected (2025)','scist:us-calpoly-agr'),
uk=('Agricultural colleges','no national figure','farmst:uk-ncsfr')),
meas="Pay before tax of employees who run a crop. Farmers on their own account have no wage, and their income is told in the text below. NCELLS cells (\\textsf{E}) are estimates, the method of each in the ledger; in India the class is assumed, in Indonesia the growth with the years.",
measled=meas(c),
pay=[("A crop farmer with a farm of one's own does not earn a salary. What remains after seed, fuel, rent, repairs and interest is the income, and some years nothing remains.",'farmp:uk-fbi, farmp:nl-inc'),
('France, 2024.',"A bad harvest with low prices left farms with cereals and oilseeds \\eur{2700} for each full-time farmer. The mean of all farms was \\eur{29400}. Out of it the farmer still pays social contributions.",'farmp:fr-rica'),
('England.',"Cereal farms had an income of \\gbp{48900} in 2025/26. On the crops they lost \\gbp{29700}. Payments for the care of land and nature, together with other business, made up for it.",'farmp:uk-fbi'),
('The Netherlands.',"Researchers expect \\eur{48000} for each unpaid full-time worker on arable farms in 2026. One Dutch farm in five, of all kinds, is likely to lose more than \\eur{21000}.",'farmp:nl-inc'),
('United States.',"The typical farm family has \\usd{107001} a year, almost all of it from jobs outside. The farm itself brought the family in the middle a loss of \\usd{703}.",'farmp:us-ers'),
('India.',"A farming household had \\inr{10218} a month from all sources in the last national survey, for 2018--19.",'farmp:in-hh'),
('Brazil.',"Employers in agribusiness made \\brl{8502} a month on average in spring 2026, people working alone \\brl{2443}.",'farmp:br-cna'),
('Employees.',"Their pay is steadier. A Dutch all-round worker starts at \\eur{2713} a month and reaches \\eur{3506} after eight years. In France the official guide gives the head of an orchard 122 points, step 8 of twelve, \\eur{15.79} an hour.",'farmp:nl-ot, farmp:fr-guide, farmp:fr-pay')],
cond=[('Hours.',"French farmers work 53 hours in a usual week, against 36 in most other jobs. Three in four had worked on a Sunday in the last four weeks.",'farmst:fr-hrs'),
('Europe.',"Among all groups of occupations, skilled farm, forest and fishery workers have the longest week in the European Union: 42 hours really worked.",'farmst:eu-hrs'),
('Alone in the cab.',"The couple who farm together has become rare. In 1982 nearly 60 per cent of French farmers had a wife who farmed too; in 2019 it was 19 per cent.",'farmst:fr-wife'),
('Danger.',"The accident figures of British farming, with vehicles high among the causes, are in \\cref{ch:farm-worker}.",'farmp:uk-hse'),
('Dust and chemicals.',"Mouldy grain and hay carry spores that can damage the lungs for good. For pesticides the law demands a certificate, in France for every professional user.",'farmp:uk-hse, farmst:fr-certi, farmst:us-pest'),
('Freedom.',"On a scale of 100 American farmers score 89 for the freedom to decide. They score 95 for work outdoors in all weathers.",'cropf:us-cond'),
('Worry.',"Rain, hail, prices, rules from the capital: most of what decides a year lies outside the gate.",'cropf:us-tasks, farmp:uk-fbi')],
fig2=moves(['Farm\\\\ worker','Head of\\\\ cultivation','Crop\\\\ farmer','Larger farm or\\\\ partnership'],['Contractor\\\\ with machines','Farm\\\\ consultant','Grain or seed\\\\ trade','Seed or energy\\\\ production']),
fig2led='farmst:uk-ncsfr2, farmst:uk-ncsfw3, cropf:fr-ccg',fig2cap='Common moves. Dashed: outside the farm.',
lead=[('Onto one\'s own land.',"The step from employee to farmer often passes through a partnership or a lease, with a professional plan and a bank. The French grant demands both a diploma and such a plan.",'farmst:fr-dja'),
('Head of a large farm.',"In the United States farm managers earned \\usd{89900} in the middle in 2025.",'farmp:us-w1'),
('Advice.',"Experienced farmers advise others: on new technology, feed, fertiliser, or a second source of income.",'farmst:uk-ncsfr2'),
('A second leg.',"English cereal farms got \\gbp{38400} each from schemes that pay for hedges, flower strips and clean water.",'farmp:uk-fbi'),
('Numbers.',"The United States had 788,700 farmers, ranchers and farm managers in 2025.",'cropf:us-n')],
rel=[r"\textbf{Farm worker} (\cref{ch:farm-worker}): does the work of the season without carrying the risk.",r"\textbf{Livestock farmer} (\cref{ch:livestock-farmer}): grows fodder too, but lives by the herd.",
r"\textbf{Agricultural adviser} (this book): visits many farms and owns none.",r"\textbf{Agronomist} (this book): studies soils and crops with trials and figures.",
r"\textbf{Agricultural machinery technician} (Book 2): is called when the combine stands still."],
prompt="""Late July on a gentle plain: a farmer of about fifty, of southern European appearance, in a faded checked shirt and work trousers, stands at the edge of a ripe wheat field and rubs an ear
of wheat between the palms, looking down at the grains. A combine harvester with plain unmarked panels waits on the stubble behind, with a grain trailer. Warm late-morning light, a few clouds.
Landscape format, realistic photograph style, ordinary natural face, not any real person. No readable text, no logo or brand.""")
r('us-deg','United States, farmers and farm managers: most of the occupations of this group require a four-year bachelor\'s degree, but some do not','degree','text','US-ONET-9013')
if __name__=='__main__':
    u=finish(c); fin(d,c,u)
