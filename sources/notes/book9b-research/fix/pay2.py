from eng import *
def p(*a,**k): pay(*a,**k)
# United Kingdom: a guide's band "with more than five years" stands at five and at ten years
for s in ('fund-administrator','investment-operations-analyst','product-controller','settlements-analyst','regulatory-reporting-analyst','accounts-clerk','bookkeeper','payroll-administrator','credit-controller','accounting-technician','accounts-payable-clerk','financial-controller','chief-financial-officer','tax-adviser'):
    o={r['point']:r for r in readpay(s) if r['cc']=='uk'}; t=o['10']; n=o['0']['note'].rstrip('.')
    p(s,'uk',{'5':(t['low'],t['high'],t['kind'],t['ledger'],t['method'])},note=n+'; the band after more than five years stands at five and at ten years.')
p('management-accountant','uk',{'2-3':(30000,35000,'G','manaacc:uk-mm','')})
p('financial-analyst','uk',{'2-3':(27000,32000,'G','finaanal:uk-mm','')})
p('it-auditor','uk',{'10':(70000,100000,'G','itaud:uk-mm','')})
p('internal-auditor','uk',{'10':(54000,54000,'E','inteaud:uk-pay','upper end of the pay after several years; the next figure is that of managers and directors')},src='UK-PROS-IA')
p('chartered-accountant','uk',{'0':(25000,30000,'G','characc:uk-prospay',''),'2-3':(40000,40000,'G','characc:uk-prospay',''),'5':(50000,60000,'G','characc:uk-mm',''),'10':(65000,75000,'G','characc:uk-mm','')},
  note="Careers service for the three years of training, then a recruiter's guide for London: first years after the title, and more than five years after it.")
p('insurance-broker','uk',{'0':(24780,30000,'E','insubro:uk-pay','pay of trainees, its lower end raised to the legal minimum')},src='UK-PROS-IB')
p('insurance-underwriter','uk',{'0':(24780,35000,'E','insuund:uk-pay','pay of trainees, its lower end raised to the legal minimum')},src='UK-PROS-UW')
p('reinsurance-broker','uk',{'2-3':(35000,60000,'E','insubro:uk-pay reinbro:uk-hfg','pay with experience, its lower end raised to that of the vacancy for a graduate')},src='UK-PROS-IB')
p('corporate-tax-manager','uk',{'10':(85000,130000,'G','corpman:uk-mm','')},note='Recruiter guide for posts inside companies in London: manager, then senior manager.')
# France
p('external-auditor','fr',{'10':(80000,100000,'G','exteaud:fr-big','')},note='Recruiter guide, auditors in audit firms of all sizes; at five and at ten years the four largest firms, at ten years senior managers.')
p('forensic-accountant','fr',{'10':(80000,100000,'G','exteaud:fr-big','')},note='Recruiter guide for auditors in the audit firms that employ forensic accountants; the specialty is not listed apart; at ten years senior managers of the four largest firms.')
nt='Median pay of intermediate staff in insurance by age. INSEE band at the age reached, first post at about %d.'
p('insurance-broker','fr',{'10':(35000,39999,'O','insubro:fr-insee','')},note=nt%21)
p('insurance-underwriter','fr',{'10':(35000,39999,'O','insuund:fr-insee','')},note=nt%21)
p('loss-adjuster','fr',{'10':(35000,39999,'O','lossadj:fr-insee','')},note=nt%23)
p('fraud-investigator','fr',{'2-3':(35000,39999,'O','frauinv:fr-insee','')},note=nt%21)
# Spain
p('financial-controller','es',{'0':(42000,45000,'G','finacon:es-guide',''),'2-3':(42000,45000,'G','finacon:es-guide',''),'5':(45000,62000,'G','finacon:es-guide',''),'10':(62000,80000,'G','finacon:es-guide','')},note='Recruiter guide for financial controllers of large firms, by years in the post.')
p('forensic-accountant','es',{'10':(55000,55000,'E','foreacc:es-guide','upper end of the band for internal auditors after five years, since the next figures are those of heads of audit')},src='ES-MP-2026',note='No figure for forensic accountants was found; bands of a recruiter guide for internal auditors.')
p('tax-adviser','es',{'10':(95000,95000,'E','taxadv:es-guide','upper end of the band of a senior associate')},src='ES-MP-2026',note='Recruiter guide for tax lawyers in national firms, by grade: junior, associate, senior associate; the grade of director is left out.')
p('corporate-tax-manager','es',{'5':(40000,80000,'G','corpman:es-guide',''),'10':(80000,80000,'E','corpman:es-guide','upper end of the band of a tax manager in a large firm')},src='ES-MP-2026',note='Recruiter guide for posts inside companies: tax manager in a small and in a large firm.')
p('insurance-agent','es',{'10':(40000,40000,'E','insuage:es-vit','upper end of the offer for a sales post at an insurer')},src='ES-MP-VIT')
p('insurance-underwriter','es',{'2-3':(40000,50000,'G','insuund:es-sus insuund:es-tcu',''),'5':(40000,50000,'G','insuund:es-sus insuund:es-tcu','')})
ca='claims staff of the same country, whose pay after five years is printed'
p('loss-adjuster','es',{'5':(38000,38000,'E','claihan:es-sen','lower end of the pay of senior claims handlers after five years'),'10':(42000,42000,'E','claihan:es-sen','upper end of the pay of senior claims handlers after five years')},src='ES-MP-CLA',note='A vacancy for a junior expert for homes and buildings, then the pay of senior claims handlers; the offer for a senior expert in civil engineering is left out.')
# Netherlands
p('treasury-analyst','nl',{'10':(6478,6478,'E','inveanal:nl-cbs','highest quarter of financial specialists and economists: 49.70 an hour times 2,080 hours, divided by twelve')},src='CBS-86355',note='Pay offered by three companies, then the national statistics of financial specialists; without holiday pay of 8 \\%.')
p('corporate-tax-manager','nl',{'5':(87420,106428,'G','corpman:nl-vandy',''),'10':(106428,106428,'E','corpman:nl-vandy','upper end of the pay offered to a tax manager')},src='NL-VAND',note='Pay offered by one company to a tax manager; the pay of a head of tax is left out.')
p('financial-planning-and-analysis-analyst','nl',{'2-3':(32205,69600,'G','finaanaly:nl-unit4 finaanaly:nl-jumbo','')})
# Portugal
p('financial-controller','pt',{'0':(37000,41500,'E','finacon:pt-guide','middle of the band, since the post follows years as an accountant or analyst'),'2-3':(39750,44875,'E','finacon:pt-guide','five eighths of the way up the band'),'5':(42500,48250,'E','finacon:pt-guide','three quarters of the way up the band'),'10':(48000,55000,'E','finacon:pt-guide','upper end of the band')},src='PT-ADECCO',note='Recruiter guide without years: financial controllers, Porto and Lisbon, upper half of the band.')
bc='business controllers, the nearest rank in the guide, '
p('cost-accountant','pt',{'0':(28000,30000,'E','manaacc:pt-guide',bc+'lower end of the band'),'2-3':(34750,37500,'E','manaacc:pt-guide',bc+'a quarter of the way up the band'),'5':(41500,45000,'E','manaacc:pt-guide',bc+'middle of the band'),'10':(55000,60000,'E','manaacc:pt-guide',bc+'upper end of the band')},src='PT-ADECCO',note='Recruiter guide without years: business controllers, Porto and Lisbon; the pay of plant controllers is higher.')
# Brazil
p('forensic-accountant','br',{k:(v,v,'E','finbpay:br-cg-auditor-contadores-e-afins bizapay:num-place',m+' of the pay of auditors in new contracts') for k,v,m in (('0',2394,'lowest tenth'),('2-3',2714,'lowest quarter'),('5',4500,'median'),('10',6975,'highest quarter'))},src='BR-CAGED',note='New contracts of auditors in October 2026; forensic accountants are not counted apart, and the federal police pays its experts far more.')
p('chief-financial-officer','br',{'2-3':(19000,19000,'E','chieoff:br-catho chieoff:br-qb','a quarter of the way from the average of the title to the lowest pay in large firms'),'5':(24300,24300,'E','chieoff:br-catho chieoff:br-qb','half way between the same two figures'),'10':(35000,35000,'E','chieoff:br-qb','lowest pay of a chief financial officer in a large firm')},src='BR-QB-GF',note='Average of a job board for financial directors, then the lowest pay in large firms.')
# Indonesia
p('chief-financial-officer','id',{'5':(70e6,70e6,'E','chieoff:id-size','border between small and medium companies'),'10':(70e6,120e6,'E','chieoff:id-size','pay in medium companies, placed at ten years by this book')},src='ID-DEALLS-20',note='Guide of a job site by size of company, which gives no years: small, then medium companies.')
# Saudi Arabia
b='half way between the average and the highest pay of the job board'
for s,x in (('insurance-agent',11500),('insurance-broker',13500),('claims-handler',15000),('loss-adjuster',11250),('reinsurance-broker',18000)):
    p(s,'sa',{'10':(x,x,'E','finins:sa-pay',b)},src='SA-WDEF')
o={r['point']:r for r in readpay('property-valuer') if r['cc']=='sa'}['10']
p('property-valuer','sa',{'10':(13000,13000,'E','propval:sa-guide','half way between the median and the highest pay of the guide')},src='SA-ZENHR')
