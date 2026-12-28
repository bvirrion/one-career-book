import importlib.util,re,sys
sp=importlib.util.spec_from_file_location('swap','sources/notes/book10b-research/scripts/swap.py'); w=importlib.util.module_from_spec(sp); sp.loader.exec_module(w)
def tex(slug,reps):
    f=f'parts/book10/careers/{slug}.tex'; t=open(f,encoding='utf8').read()
    for a,b in reps:
        if t.count(a)!=1: print('COUNT',slug,t.count(a),a[:70]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf8').write(t)
def spec(slug,reps):
    f=f'sources/notes/book10b-research/specs/{slug}.py'; t=open(f,encoding='utf8').read()
    for a,b in reps:
        if t.count(a)!=1: print('COUNT',slug,t.count(a),a[:70]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf8').write(t)
BG="A Brazilian job board gives the pay of a junior, middle and senior"
tex('sales-representative',[
 ("In Brazil, the US and the UK the figure at 5 years is the official median, in Brazil at hiring and without commission; the British","A Brazilian job board gives the pay of commercial representatives at three levels with years of experience. In the US and the UK the figure at 5 years is the official median; the British"),
 ("bizbpay:br-cg-vp, bizbpay:br-cg-how, bizbpay:us-onw-rep, bizbpay:uk-ashe-3552","bizbpay:br-em-rco, bizbpay:place-em, bizbpay:us-onw-rep, bizbpay:uk-ashe-3552")])
tex('account-manager',[
 ("In the Netherlands, the US and the UK the figure at 5 years is the official median of the group that holds account managers; there the group also contains buyers, all representatives of services, or business development managers.","In the US and the UK the figure at 5 years is the official median of the group that holds account managers; the group also contains all representatives of services, or business development managers."),
 ("Spain (technology firms), India (key accounts in chemicals) and Indonesia have recruiters' or payroll firms' guides with years of experience.","The Netherlands, Spain (technology firms), Brazil (account executives), India (key accounts in chemicals) and Indonesia have guides of recruiters, a job board or a payroll firm with years of experience."),
 (" Brazil shows sales technicians at hiring.",""),
 ("bizbpay:nl-0321, bizbpay:us-onw-rep-serv, bizbpay:uk-ashe-3556, accoman:uk-pay","bizbpay:nl-wr-am, bizbpay:place-wr, bizbpay:us-onw-rep-serv, bizbpay:uk-ashe-3556, accoman:uk-pay"),
 ("bizbpay:br-cg-tv, bizbpay:br-cg-how, bizbpay:sa-zen-sal","bizbpay:br-em-exc, bizbpay:place-em, bizbpay:sa-zen-sal")])
tex('business-development-manager',[
 ("the Brazilian ones for commercial managers at hiring.","and a Brazilian job board gives managers of new business at three levels with years of experience."),
 ("bizbpay:br-cg-gc, bizbpay:br-cg-how, bizbpay:sa-zen-sal","bizbpay:br-em-gnn, bizbpay:place-em, bizbpay:sa-zen-sal")])
tex('sales-manager',[
 ("In the Netherlands, Brazil and the US the figure at 5 years is the official median, in Brazil at hiring.","In the Netherlands and the US the figure at 5 years is the official median. A Brazilian job board gives commercial managers at three levels with years of experience."),
 ("bizbpay:br-cg-gv, bizbpay:br-cg-how, bizbpay:us-onw-sm","bizbpay:br-em-gco, bizbpay:place-em, bizbpay:us-onw-sm")])
tex('e-commerce-manager',[
 ("The Portuguese guide names the job without years.","A Brazilian job board gives the job at three levels with years. The Portuguese guide names it without years."),
 ("marketing managers in Brazil and Saudi Arabia","marketing managers in Saudi Arabia"),
 ("bizbpay:br-cg-gmk, bizbpay:br-cg-how, bizapay:sa-zen-mm","bizbpay:br-em-gec, bizbpay:place-em, bizapay:sa-zen-mm")])
tex('inside-sales-representative',[
 ("and India (enterprise software) with years of experience","Brazil and India (enterprise software) with years of experience"),
 ("Guides name inside sales in Spain (industry and technology) Brazil","Guides name inside sales in Spain (industry and technology), Brazil"),
 ("In Brazil, the US and the UK the figure at 5 years is the official median of telephone sellers, in Brazil at hiring.","In the US and the UK the figure at 5 years is the official median of telephone sellers."),
 ("Commission is left out in Brazil and Indonesia.","Commission is left out in Indonesia."),
 ("bizbpay:br-cg-otv, bizbpay:br-cg-how, bizbpay:us-onw-tel","bizbpay:br-em-ins, bizbpay:place-em, bizbpay:us-onw-tel")])
tex('pre-sales-consultant',[
 ("Four countries publish pay for this job.","Four countries publish pay for this job, and two more for sales engineers."),
 ("The British figures are a careers service's steps for technical sales engineers. Elsewhere neighbours are used: system analysts and ICT advisers (Netherlands), business developers (Portugal), sales technicians (Brazil),","The British figures are a careers service's steps for technical sales engineers. A Dutch recruiter and a Brazilian job board give sales engineers by years of experience, the Dutch ones in machines and technical products. Elsewhere neighbours are used: business developers (Portugal),"),
 (" The Dutch entry figure is probably high, because its group holds many experienced people.",""),
 ("bizbpay:nl-0813, bizbpay:pt-ad-bd","bizbpay:nl-wr-se, bizbpay:place-wr, bizbpay:pt-ad-bd"),
 ("bizbpay:br-cg-tv, bizbpay:br-cg-how, bizbpay:in-mp-fssw","bizbpay:br-em-env, bizbpay:place-em, bizbpay:in-mp-fssw")])
tex('medical-sales-representative',[
 ("Brazil shows the median wage of medical representatives at hiring.","A Brazilian job board gives medical representatives at three levels with years of experience."),
 ("bizbpay:br-cg-prop, bizbpay:br-cg-how, bizbpay:us-onw-rep-tech","bizbpay:br-em-prg, bizbpay:place-em, bizbpay:us-onw-rep-tech")])
spec('export-manager',[
 ("Two countries publish pay by experience for export area managers in industry, both in the guide of a recruiter: France for the Paris region and Spain for smaller and large firms.","Two countries publish pay by experience for export area managers in industry, both in the guide of a recruiter: France for the Paris region and Spain for smaller and large firms. A Brazilian job board gives export managers at three levels, with a very wide middle one."),
 ("a point halfway between sales representatives and sales managers in Saudi Arabia, sales managers in Brazil, where export managers are counted in this group, and","a point halfway between sales representatives and sales managers in Saudi Arabia, and"),
 ("b:br-cg-gv b:us-onw-rep-tech","b:br-em-gex b:place-em b:us-onw-rep-tech")])
spec('import-export-clerk',[
 ("The US, the UK and Brazil have official national figures without years: for cargo and freight agents, for transport and distribution clerks, and for newly hired assistants in export and import.","A Brazilian job board gives assistants in foreign trade at three levels with years. The US and the UK have official national figures without years: for cargo and freight agents, and for transport and distribution clerks."),
 ("b:br-cg-xei b:place-own b:place bizapay:in-dl","b:br-em-ace b:place-em b:place-own b:place bizapay:in-dl")])
spec('customs-broker',[
 ("The US figures cover all compliance officers, and the Brazilian ones are wages at hiring of customs clearance analysts; both are given without years.","A Brazilian job board gives customs brokers at three levels with years. The US figures cover all compliance officers and are given without years."),
 ("b:place b:br-cg-desa impocle:uk-pay","b:place b:br-em-dea b:place-em impocle:uk-pay")])
spec('logistics-coordinator',[
 ("France, Spain, India, Indonesia and Saudi Arabia have pay guides;","France, Spain, Brazil, India, Indonesia and Saudi Arabia have pay guides;"),
 ("The US figures are national ones for logisticians, and the Brazilian ones are wages at hiring of logistics analysts; both are given without years.","The US figures are national ones for logisticians, given without years."),
 ("b:place b:br-cg-alog'","b:place b:br-em-clo b:place-em'")])
spec('purchasing-officer',[
 ("France, the Netherlands, Spain, India, Indonesia and Saudi Arabia have recruiters\\' figures; the French ones","France, the Netherlands, Spain, Brazil, India, Indonesia and Saudi Arabia have figures of recruiters or job boards; the Dutch ones are for buyers in industry and rest on 16 vacancies, the French ones"),
 (" The Brazilian ones are wages at hiring.",""),
 ("b:place-mp nl-pay b:es-mp-buy","b:place-mp b:nl-wr-ti b:place-wr b:es-mp-buy"),
 ("b:br-cg-comp b:us-onw-buy","b:br-em-cpr2 b:place-em b:us-onw-buy"),
 ("('Portugal.','The agreement gives only the least pay.","('Netherlands.','Another recruiter names €2200 to €3500 a month for junior buyers, €3500 to €4800 with two to five years of experience and €4800 to €6500 for senior ones.','nl-pay'),\n('Portugal.','The agreement gives only the least pay.")])
spec('warehouse-manager',[
 ("The British and American figures are national wages; the American group also holds managers of transport and of whole supply chains, which raises it. The Brazilian ones are wages at hiring of warehouse supervisors.","The British figures are national wages. The American ones are the federal scale for managers of storage and distribution, from its lowest grade; firms pay more, with a median of $102010 for the group that also holds managers of transport and of whole supply chains. A Brazilian job board gives warehouse managers at three levels with years."),
 ("b:us-onw-tsd b:br-cg-salm","b:us-gs2030 b:us-gs-step b:us-onw-tsd b:br-em-gar b:place-em")])
spec('production-planner',[
 ("The Brazilian figures are wages at hiring. The British and American ones are national wages of groups that also hold other planning and production staff.","A Brazilian job board gives production planners at three levels with years. The American figures are the federal scale for specialised production controllers, from its lowest grade. The British ones are national wages of a group that also holds other production staff."),
 ("b:br-cg-pcp b:uk-ashe-3116","b:br-em-ppr b:place-em b:uk-ashe-3116"),("b:us-onw-ppc b:in-cwc-je b:id-kk-sc","b:us-gs1152 b:us-gs-step b:in-cwc-je b:id-kk-sc")])
spec('supply-chain-manager',[
 ("The Brazilian figures are wages of supply managers at hiring.","A Brazilian job board gives supply managers at three levels with years, and the last British figure is a careers service\\'s for managers with experience."),
 ("b:br-cg-gsu b:in-cwc-am","b:br-em-gsp b:place-em b:in-cwc-am"),
 ("The British and American ones are national wages","The other British and the American ones are national wages"),
 ("(61410,61410,'E','ASHE SOC 1243, full-time, highest quarter')","(41000,65000,'G','','ldm-pay')")])
