from ed import *
s='chartered-accountant'; cutitem(s,'Leave.'); S(s,' Formal dress is usual.','')
S(s,'British accountants find such posts in industry, public bodies and charities.','British accountants find such posts in industry and charities.')
s='chief-financial-officer'; S(s,' Indonesia: pay by size of company, small, then medium.',' Indonesia: pay by size of company.'); S(s,'counted from the first post as head of finance, after ten to twenty years of work.','counted from the first post as head of finance.')
s='accounts-payable-clerk'; S(s,' Experience with invoices and reconciliations helps in the first examinations.',''); 
p=path(s); t=open(p,encoding='utf8').read(); t,n=re.subn(r' Experienced\s+analysts in large cities state about\s+\\brl\{4500\}\.?','',t); print(n)
t,n=re.subn(r'\\item \\textbf\{Treasury analyst\}[^\n]*\n','',t); print(n); t,n=re.subn(r', and a quarter more\s+than \\usd\{61470\}','',t); print(n); open(p,'w',encoding='utf8').write(t)
s='corporate-tax-manager'
S(s,'to a manager with at least twelve years in company tax.','to a manager with twelve years of practice.')
S(s,'The post usually stands in the finance department, for example in a team of nine in a French group.','The post usually stands in the finance department, in a French group in a team of nine.')
S(s,' A Dutch company asks for Dutch and English and welcomes German or Chinese.','')
S(s,'Colleagues of the same department work on prices inside the group and on the tax figures in the accounts.','Colleagues work on prices inside the group.')
p=path(s); t=open(p,encoding='utf8').read(); i=t.index('Related careers'); t2,n=re.subn(r'\\item \\textbf\{Accounting technician\}[^\n]*\n','',t[i:]); print(n); open(p,'w',encoding='utf8').write(t[:i]+t2)
s='mortgage-underwriter'; cut(s,'France.') if t.count('x')<0 else None
p=path(s); t=open(p,encoding='utf8').read(); t,n=re.subn(r'\\paragraph\{France\.\} A temporary post.*?\n(?=\n)\n','',t,flags=re.S); print(n); open(p,'w',encoding='utf8').write(t)
S(s,' and watches the most important controls','')
S(s,'Allowances come on top.','') if False else None
