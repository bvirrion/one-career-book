from ns import *
D='finons:frau-t1, finons:frau-t2, finons:frau-t3'; I='inteaud:uk-task, inteaud:fr-dau, finonet:acct-t1, finonet:acct-t3'
recite('chartered-accountant','characc:fr-rncp, characc:pt-occ, characc:br-crc, characc:id-reg','characc:fr-cidj, characc:pt-occ, characc:br-ufsc, characc:id-reg')
S('external-auditor','Three ways lead to a trainee post','Two ways lead to a trainee post')
def after(s,frag,old,new):
    p=path(s); t=open(p).read(); m=re.search(r'\s+'.join(re.escape(w) for w in frag.split()),t); i=t.index('% ledger: ',m.end()); j=t.index('\n',i)
    if t[i:j]!='% ledger: '+old: print('!! after',s,frag,t[i:j]); return
    open(p,'w').write(t[:i]+'% ledger: '+new+t[j:])
s='internal-auditor'
after(s,'a selection of transactions is checked, and work',I,'inteaud:uk-task, finonet:acct-t2')
after(s,'Other audits test a computer system before',I,'finonet:acct-t1, finonet:acct-t3')
after(s,'agrees on recommendations with the managers',I,'inteaud:uk-task, inteaud:fr-dau')
after(s,'The auditor also advises the leadership',I,'inteaud:iia-what')
after(s,'The State of Washington asks its internal auditors',I,'finwa:auditor-4')
after('it-auditor','Office hours, partly from home.','itaud:nl-adr','itaud:nl-uwv')
S('it-auditor','The tests of the day are described so that another auditor could repeat them. The senior auditor reviews the file and asks for one more document.','The findings of the day are written down and compared with the documents. One point is still open, and the auditor puts it on the list for the next talk with the administrator.')
s='forensic-accountant'
after(s,'payments to their receiver.',D,'foreacc:uk-task')
S(s,"\\textbf{Rebuilding accounts:} missing or false books are put together again from bank papers.","\\textbf{Searching for irregularities:} bills, payments and links between firms are compared.")
after(s,'links between firms are compared.',D,'finons:frau-t1')
after(s,'written so that a court can use them.',D,'foreacc:uk-task, finons:frau-t2')
after(s,'still needed from the bank.',D,'finons:frau-t1, finons:frau-t2')
