import re,csv,textwrap
def ids(slug,extra=''):
    o=[]
    for r in csv.DictReader(open(f'data/pay/{slug}.csv',encoding='utf-8')):
        for x in r['ledger'].split(): 
            if x not in o:o.append(x)
    return ', '.join(o+[x for x in extra.split() if x not in o])
W=lambda t:textwrap.fill(t,130,break_long_words=False,break_on_hyphens=False)
def para(s,name,text,led):
    n,k=re.subn(r'\\paragraph\{'+re.escape(name)+r'\.\}[^%]*?(?:\\%[^%]*?)*% ledger: [^\n]*\n',lambda m:'@@',s[s.index('\\paychart'):],count=1); assert k,name
    return s[:s.index('\\paychart')]+n.replace('@@',W(f'\\paragraph{{{name}.}} {text}')+f' % ledger: {led}\n')
f='parts/book12/careers/school-head.tex'; s=open(f).read()
s=re.sub(r'\\begin\{measure\}.*?\\end\{measure\}',lambda m:'\\begin{measure}\n'+W("Pay before tax. The years are counted from the first post as a head, not from the first year of teaching. Scales of public schools, with the head's supplement in France, Spain and Saudi Arabia; averages by years in office for the United States. The step at which a new head begins is ours: a head of about 45 in France, one with 10 years of service in Spain and Indonesia, 12 in Portugal, 7 in Saudi Arabia. 7 cells (\\textsf{E}) are estimates.")+' % ledger: '+ids('school-head','teach:id-allow humapay:fr-perdir')+'\n\\end{measure}',s,flags=re.S)
s=s.replace("From \\usd{2369} a year (Indonesia) to \\usd{92800} (the United States) in the first year as a head; after ten years, from \\usd{2766} to \\usd{106900}.}% ledger: schohea:us-nces, teach:id-3a-mkg10","From \\usd{2574} a year (Indonesia) to \\usd{92800} (the United States) in the first year as a head; after ten years, from \\usd{3005} to \\usd{106900}.}% ledger: schohea:us-nces, schohea:id-3c")
s=para(s,'France',"The scale of heads and deputies of secondary schools has ten steps in the normal grade, from \\eur{2407} to \\eur{4111} a month, with two years on each of the first seven. A yearly allowance comes on top: at least \\eur{7010} for the head of a small or middle-sized school, \\eur{10389} in the largest ordinary category and \\eur{12292} in the exceptional one. On average heads and deputies received \\eur{5790} gross a month in 2024.","schohea:fr-scale, schohea:fr-ifse, schohea:fr-pay")
s=para(s,'Netherlands',"Heads of primary schools are paid on scale D12 or higher. D12 runs from \\eur{3703} to \\eur{7401} a month from November 2026, and a head can rise by one step a year, depending on assessment. Holiday pay of 8~\\% and a payment of 8.33~\\% in December come on top.","humapay:nl-po-d, schohea:nl-step")
s=para(s,'Saudi Arabia',"A school leader receives \\sar{800} a month on top of the pay of a teacher, a deputy \\sar{500}.","humapay:sa-head").replace("% ledger: humapay:sa-head\n\n\\paragraph{India","% ledger: humapay:sa-head\n\n"+W("\\paragraph{Portugal.} The head keeps the pay of a teacher and receives a supplement, twelve times a year, that depends on the number of pupils. A bank's guide gives \\eur{750} a month for a school of more than 1,800 pupils and \\eur{200} for one of 300. It is not in the table.")+" % ledger: schohea:pt-sup, schohea:pt-supval\n\n\\paragraph{India",1)
open(f,'w').write(s)
f='parts/book12/careers/education-inspector.tex'; s=open(f).read()
s=re.sub(r'\\begin\{measure\}.*?\\end\{measure\}',lambda m:'\\begin{measure}\n'+W("Pay before tax at full time. The years are counted from the first post as an inspector; most have ten to twenty years in schools behind them. Scales and rates of public employers, with the supplement of the post in Spain and Saudi Arabia; for the United States the nearest occupation. The step at which an inspector begins is ours: 12 years of service in Spain, 10 in Indonesia, three as a principal in India. 21 cells (\\textsf{E}) are estimates.")+' % ledger: '+ids('education-inspector','teach:id-allow')+'\n\\end{measure}',s,flags=re.S)
s=s.replace("From \\usd{2369} a year (Indonesia)","From \\usd{2574} a year (Indonesia)").replace("after ten years, from \\usd{2766} to \\usd{118928}.}% ledger: educins:uk-hmi, teach:id-3a-mkg10","after ten years, from \\usd{3005} to \\usd{118928}.}% ledger: educins:uk-hmi, schohea:id-3c")
s=para(s,'France',"Inspectors of the Ministry of Education received \\eur{6130} gross a month on average in 2024, 26.4~\\% of it in allowances. Those aged 50 or more had \\eur{6290}. The scale alone has seven steps in the normal grade, from \\eur{2776} to \\eur{4111} a month, with three years on most of them.","educins:fr-pay, educins:fr-scale")
s=para(s,'India',"An assistant commissioner is paid at level 12, like a principal: \\inr{78800} a month at the first step, before allowances. A principal of three years who moves over is on the fourth step, \\inr{86100}.","humapay:in-kvs-pay, educins:in-l12, educins:in-req")
open(f,'w').write(s)
g='sources/ledger/education-inspector.md'; t=open(g).read()
t=t.replace("has three levels, Ahli Muda, Ahli Madya and Ahli Utama; the entry level of other careers, Ahli Pertama, does not exist;","has three levels, from the lowest to the highest Ahli Muda, Ahli Madya and Ahli Utama;")
open(g,'w').write(t)
