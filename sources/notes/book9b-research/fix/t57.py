from ns import *
D="for one insurer, sometimes several, under a contract with them"
s='insurance-agent'
S(s,"\\glance{The job}{Sells the policies of one insurer to households","\\glance{The job}{Sells the policies of one insurer, sometimes several, to households")
S(s,"An insurance agent represents an insurer and sells its policies: car,","An insurance agent sells policies "+D+": car,")
cite(s,"An insurance agent sells policies","insuage:fr-what")
S(s,"A French general agent runs an agency under a mandate of one insurer.","A French general agent runs an agency under a mandate of one or more insurers.")
S(s,"The customers are usually taken over from a predecessor and cost \\eur{16000} on average.","The customers are usually taken over from a predecessor, against a payment.")
S(s,"The post in Tarragona pays \\eur{26000} to \\eur{27000} and commissions, and a head of sales near Seville receives \\eur{40000} to \\eur{50000}.","The post in Tarragona pays \\eur{26000} to \\eur{27000} and commissions. A head of sales, one step higher, receives \\eur{40000} to \\eur{50000} near Seville.")
s='insurance-broker'
S(s,"An insurance agent sells for one insurer (\\cref{ch:insurance-agent});","An insurance agent sells "+D+" (\\cref{ch:insurance-agent});")
S(s,"A bakery has had no electricity for two days, and the insurer has a question about the lost goods.","A flower wholesaler has had no electricity for two days, and the insurer has a question about the spoilt goods.")
t=open(path(s)).read(); m=re.search(r'\\paragraph\{Portugal\.\} The agreement of agents and brokers.*?\n\n',t,re.S); t=t.replace(m[0],''); m2=re.search(r'\\paragraph\{Netherlands\.\} One employer pays',t); t=t[:m2.start()]+m[0]+t[m2.start():]; open(path(s),'w').write(t)
S(s,"The agreement covers 2,130 employers and 7,608 workers, which is fewer than four for each employer.","The agreement covers 2,130 employers and 7,608 workers.")
S(s,"From April to December 2023, 47.2~\\% of the 1,546 examinations for a first diploma in business non-life insurance were passed. For private non-life insurance the figure was 43.7~\\%, and for the basic diploma 65.9~\\%.","From April to December 2023, 47.2~\\% of the 1,546 examinations for a first diploma in business non-life insurance were passed. The results of the other diplomas are given in \\cref{ch:insurance-agent}.")
S(s,"their staff must pass the examination of insurance fundamentals with 70~\\%.","their staff must pass the examination of insurance fundamentals.")
S(s,"For trainees","For trainees",0)
s='insurance-underwriter'
S(s," Technical fields want engineers, who have other offers.","")
S(s,"The diploma for private non-life insurance is a real hurdle: 43.7~\\% of 3,472 examinations were passed from April to December 2023. For business non-life insurance the rate was 47.2~\\% of 1,546. People who sat the examination again are included.","Fewer than half of the examinations for the diplomas in non-life insurance are passed (\\cref{ch:insurance-agent}, \\cref{ch:insurance-broker}). Employers accept people who take them after they have started.")
S(s,"Internships at large insurers are a good test of the work, and the competition for them can be strong.","Large insurers offer internships, and the competition for them can be strong.")
S(s,"All technical staff of insurers, underwriters included, must pass an examination of 120 minutes with at least 70~\\%. The same examination is compulsory in claims, reinsurance, sales and control departments.","All technical staff of insurers, underwriters included, must pass the examination of insurance fundamentals. It is compulsory in claims, reinsurance, sales and control departments as well.")
s='claims-handler'
S(s,"The state reinsurer GIC Re announced 110 officer posts at the end of 2024, nine of them for lawyers. Graduates need 60~\\% of the marks in their degree and pass an online test, a group discussion and an interview.","Among the officer posts of the state reinsurer GIC Re at the end of 2024, nine were for lawyers. The selection is described in \\cref{ch:insurance-underwriter}.")
S(s,"The diploma for private non-life insurance was passed in 43.7~\\% of the examinations from April to December 2023. The basic diploma was passed in 65.9~\\%. Both figures include people who sat the examination again.","The two diplomas that claims departments ask for are the basic one and that for private non-life insurance. Their results are given in \\cref{ch:insurance-agent}.")
S(s,"must pass the examination of insurance fundamentals. It takes 120 minutes, and the pass mark is 70~\\%. Claims","must pass the examination of insurance fundamentals. Claims")
