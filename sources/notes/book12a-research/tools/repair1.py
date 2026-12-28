import re
D='2026-12-23'
def csvset(slug,new):
    f=f'data/pay/{slug}.csv'; L=open(f,encoding='utf-8').read().rstrip('\n').split('\n')
    new={tuple(x.split(',')[:2]):x for x in new.strip().split('\n')}
    out=[new.pop(tuple(l.split(',')[:2]),l) for l in L]; assert not new,new
    open(f,'w',encoding='utf-8').write('\n'.join(out)+'\n')
def led(slug,src,rows):
    f=f'sources/ledger/{slug}.md'; s=open(f,encoding='utf-8').read()
    i=s.index('\n\n## Rows'); s=s[:i]+''.join('\n'+x for x in src)+s[i:]
    i=s.index('\n\n<!-- estimates -->'); s=s[:i]+''.join('\n'+x+f' | {D} |' for x in rows)+s[i:]
    open(f,'w',encoding='utf-8').write(s)
csvset('school-head','''fr,0,47714,47714,year,,2026,S,total,schohea:fr-scale schohea:fr-ifse schohea:fr-calc,"Secondary schools: scale of the heads (\\loc{personnels de direction}), step 6 on appointment, and the allowance for a head of a school of category 1 or 2.",
fr,2-3,49718,49718,year,,2026,S,total,schohea:fr-scale schohea:fr-ifse schohea:fr-calc,,
fr,5,51962,51962,year,,2026,S,total,schohea:fr-scale schohea:fr-ifse schohea:fr-calc,,
fr,10,56342,56342,year,,2026,S,total,schohea:fr-scale schohea:fr-ifse schohea:fr-calc,,
nl,0,4968,4968,month,12,2026,S,base,schohea:nl-d12 schohea:nl-step,"Primary schools, scale D12, step 6 on appointment, a step a year.",
nl,2-3,5644,6031,month,12,2026,S,base,schohea:nl-d12 schohea:nl-step,,
nl,5,6910,6910,month,12,2026,S,base,schohea:nl-d12 schohea:nl-step,,
nl,10,7401,7401,month,12,2026,S,base,schohea:nl-d12 schohea:nl-step,,
es,0,48786.98,48786.98,year,,2026,S,total,schohea:es-calc humapay:es-s humapay:es-dir,"Castile and León, secondary school of up to 600 pupils, head with 10 years of service on appointment.",
es,2-3,49493.58,49493.58,year,,2026,S,total,schohea:es-calc humapay:es-s humapay:es-dir,,
es,5,50200.18,50200.18,year,,2026,S,total,schohea:es-calc humapay:es-s humapay:es-dir,,
es,10,50906.78,50906.78,year,,2026,S,total,schohea:es-calc humapay:es-s humapay:es-dir,,
pt,0,2254.47,2254.47,month,14,2026,S,base,humapay:pt-doc teach:pt-steps,"Teacher's scale after 12 years of service; the supplement of the head is not in the figures.",
pt,2-3,2254.47,2254.47,month,14,2026,S,base,humapay:pt-doc teach:pt-steps,,
pt,5,2417.23,2417.23,month,14,2026,S,base,humapay:pt-doc teach:pt-steps,,
pt,10,2773.83,2773.83,month,14,2026,S,base,humapay:pt-doc teach:pt-steps,,
id,0,3533900,3533900,month,12,2024,S,base,schohea:id-3c,"Civil servant of grade III/c after 10 years of service, basic pay only; the certified teacher's allowance doubles it.",
id,2-3,3645200,3645200,month,12,2024,S,base,schohea:id-3c,,
id,5,3760100,3760100,month,12,2024,S,base,schohea:id-3c,,
id,10,4126600,4126600,month,12,2024,S,base,schohea:id-3c,,
sa,0,11890,11890,month,12,2026,S,total,humapay:sa-prac humapay:sa-head schohea:sa-rule schohea:sa-calc,"Teacher's scale after 7 years, a step a year, and the monthly 800 of a school leader.",
sa,2-3,12930,13450,month,12,2026,S,total,humapay:sa-prac humapay:sa-head schohea:sa-calc,,
sa,5,13970,13970,month,12,2026,S,total,humapay:sa-prac humapay:sa-head schohea:sa-calc,,''')
led('school-head',[
"| SH-RDV | RDV Emploi Public, pay scale of the ``personnel de direction d'établissement d'enseignement ou de formation'', 2026 (17 steps in two grades, with index and time on each step) | https://rdvemploipublic.fr/grilles-indiciaires/etat/personnel-de-direction-d-etablissement-d-enseignement-ou-de-formation |",
"| SH-SNALC | Ministère de l'Éducation nationale, direction de l'encadrement, presentation of the allowance (IFSE) of heads and deputies, 5 June 2024, published by SNALC | https://snalc.fr/wp-content/uploads/SNALC_DIAPORAMA_MEN_RIFSEEP_PERDIR_20240605.pdf |",
"| SH-AMB | Ambtenarensalaris.nl, ``Wat is het salaris van een directeur in het basisonderwijs?'' (updated 20 October 2026) | https://ambtenarensalaris.nl/kennisbank/onderwijs/wat-is-het-salaris-van-een-directeur-in-het-basisonderwijs/ |",
"| SH-IGEFE | IGeFE (Portugal, education finance), Nota Informativa 04/IGeFE/2025, processing of pay 2025 | https://www.igefe.mec.pt/Files/DownloadDocument/571 |",
"| SH-SANT | Santander Portugal, ``Quanto ganha um professor em Portugal'' (guide, 2026) | https://www.santander.pt/salto/quanto-ganha-um-professor-em-portugal |"],[
"| schohea:fr-scale | France 2026, heads and deputies of secondary schools (personnels de direction), normal grade, gross a month, steps 1 to 10: 2,407; 2,550; 2,737; 2,909; 3,160; 3,392; 3,559; 3,746; 3,968; 4,111; 24 months on each of steps 1 to 7, 30 months on steps 8 and 9 | 2407; 2550; 2737; 2909; 3160; 3392; 3559; 3746; 3968; 4111; 24; 30 | EUR a month; months | SH-RDV",
"| schohea:fr-ifse | France, yearly allowance (IFSE) of heads of secondary schools from 2024, lowest rate: schools of category 1 and 2 7,010; category 3 9,156; category 4 10,389; exceptional 12,292; deputies 5,000 to 6,950 | 7010; 9156; 10389; 12292; 5000; 6950 | EUR a year | SH-SNALC",
"| schohea:fr-calc | France, head of a school of category 1 or 2 who enters on step 6 (step assumed: mean age 45 on admission, humapay:fr-perdir): 12 x scale + 7,010; step 6 on appointment 47,714; step 7 after 2 years 49,718; step 8 after 4 years 51,962; step 10 after 9 years 56,342 | 47714; 49718; 51962; 56342 | EUR a year | SH-RDV",
"| schohea:nl-step | Netherlands, heads of primary schools can rise by one step a year, depending on assessment; 8 % holiday pay in May and 8.33 % in December on top; market allowance of 220 a month in D11 and D12 until the end of 2026 | 1; 8; 8.33; 220 | step; %; EUR a month | SH-AMB",
"| schohea:es-calc | Spain, Castile and León 2026, head of a secondary school of up to 600 pupils: pay of a teacher after 10 years 42,060.02 + 12 x 560.58 = 48,786.98; with one more three-year supplement of 706.60 49,493.58; two 50,200.18; three 50,906.78 | 48786.98; 49493.58; 50200.18; 50906.78 | EUR a year | UGT-CYL",
"| schohea:pt-sup | Portugal: heads, deputies and assistants receive a monthly supplement, twelve times a year, by the number of pupils; not raised in 2025 | 12 | payments a year | SH-IGEFE",
"| schohea:pt-supval | Portugal: supplement of a head: school of more than 1,800 pupils 750 a month, of 300 pupils 200 | 750; 200 | EUR a month | SH-SANT",
"| schohea:id-3c | Indonesia, civil-service basic pay a month (PP 5/2024), grade III/c with 10; 12; 14; 20 years of service: 3,533,900; 3,645,200; 3,760,100; 4,126,600 | 3533900; 3645200; 3760100; 4126600 | IDR a month | ID-BKN-PP5",
"| schohea:sa-calc | Saudi Arabia, practitioner after the seven years the rule asks for (four as a teacher, three as a deputy), one step a year, and 800 for the leader: level 2 step 2 11,890; steps 4 and 5 12,930 and 13,450; step 6 (last given) 13,970 | 11890; 12930; 13450; 13970 | SAR a month | WDEFT-SA"])
csvset('education-inspector','''es,0,53112.00,53112.00,year,,2026,S,total,educins:es-calc humapay:es-i humapay:es-s,"Castile and León, with the supplement of the inspector's post, 12 years of service on appointment.",
es,2-3,53818.60,53818.60,year,,2026,S,total,educins:es-calc humapay:es-i humapay:es-s,,
es,5,53818.60,53818.60,year,,2026,S,total,educins:es-calc humapay:es-i humapay:es-s,,
es,10,55231.80,55231.80,year,,2026,S,total,educins:es-calc humapay:es-i humapay:es-s,,
in,0,86100,86100,month,12,2026,S,base,educins:in-l12 educins:in-req humapay:in-kvs-pay,"Assistant commissioner of the central schools, pay level 12, after three years as a principal on the same level, without allowances.",
in,2-3,91400,91400,month,12,2026,S,base,educins:in-l12 humapay:in-kvs-pay,,
in,5,99800,99800,month,12,2026,S,base,educins:in-l12 humapay:in-kvs-pay,,
in,10,115800,115800,month,12,2026,S,base,educins:in-l12 humapay:in-kvs-pay,,
id,0,3533900,3533900,month,12,2024,S,base,schohea:id-3c educins:id-level,"Civil servant of grade III/c, the lowest of the supervisors, after 10 years of service, basic pay only.",
id,2-3,3645200,3645200,month,12,2024,S,base,schohea:id-3c educins:id-level,,
id,5,3760100,3760100,month,12,2024,S,base,schohea:id-3c educins:id-level,,
id,10,4126600,4126600,month,12,2024,S,base,schohea:id-3c educins:id-level,,
sa,0,12070,12070,month,12,2026,S,total,educins:sa-calc humapay:sa-adv educins:sa-rule,"Scale of the advanced teacher after three years in the rank, and the monthly 500 of a supervisor.",
sa,2-3,13150,13150,month,12,2026,S,total,educins:sa-calc humapay:sa-adv educins:sa-rule,,''')
led('education-inspector',[
"| EI-PARA | Paralegal.id (Indonesia), ``Pengawas Sekolah'', after ministerial regulation PANRB 7/2026 | https://paralegal.id/jabatan-fungsional/pengawas-sekolah/ |",
"| EI-RDV | RDV Emploi Public, pay scale of the inspecteurs de l'éducation nationale, 2026 | https://rdvemploipublic.fr/grilles-indiciaires/etat/inspecteur-de-l-education-nationale-ien |"],[
"| educins:es-calc | Spain, Castile and León 2026, inspector with 12 years of service: twelve months of pay and supplement, two extra payments, four three-year supplements and one for training 53,112.00; one more three-year supplement (706.60) 53,818.60; three more 55,231.80 | 53112; 53818.60; 55231.80 | EUR a year | UGT-CYL",
"| educins:in-l12 | India, pay matrix level 12, cells 4; 6; 9; 14, one cell a year | 86100; 91400; 99800; 115800 | INR a month | IN-7CPC-RULES",
"| educins:id-level | Indonesia: the school supervisor (pengawas sekolah) has three levels, Ahli Muda, Ahli Madya and Ahli Utama; the entry level of other careers, Ahli Pertama, does not exist; supervision of the management and the teaching of nursery, primary and secondary schools: monitoring, assessment, coaching | 3 | levels | EI-PARA",
"| educins:sa-calc | Saudi Arabia, advanced teacher after three years in the rank, one step a year, and 500: level 1 step 4 12,070; step 6 13,150 | 12070; 13150 | SAR a month | WDEFT-SA",
"| educins:fr-scale | France 2026, inspecteurs de l'éducation nationale, normal grade, gross a month, steps 1 to 7: 2,776; 3,116; 3,308; 3,569; 3,682; 3,923; 4,111; 24 months on step 1, 36 on steps 2 to 6 | 2776; 3116; 3308; 3569; 3682; 3923; 4111; 24; 36 | EUR a month; months | EI-RDV"])
