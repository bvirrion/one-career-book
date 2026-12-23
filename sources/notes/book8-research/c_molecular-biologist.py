from mk import C
from paylib import *
c=C('molecular-biologist','molb','molecular biologist',8,intro='Shared rows: study-sciences-pay.md (`scipay`), study-sciences-schools.md (`scist`), biologist.md (`biol`).\nCodes (not printed): O*NET-SOC 19-1029.02; ISCO-08 2131; SOC 2020 2112.')
c.src('ONET-MOLB','O*NET OnLine, details report 19-1029.02 Molecular and Cellular Biologists','https://www.onetonline.org/link/details/19-1029.02')
c.row('us-tasks','United States, molecular and cellular biologists, tasks: design experiments, oversee them and interpret results; laboratory procedures such as DNA sequencing, cloning and extraction, RNA purification, gel electrophoresis; research on gene expression, cell signalling and differentiation; compile data and adjust the design of the experiments; reports, manuscripts and meeting presentations; teach students; evaluate new technologies; supervise technical staff and postdoctoral fellows','list','text','ONET-MOLB')
c.row('us-ctx','United States, molecular biologists, share of workers: more than 40 hours a week 60, 40 hours 36; indoors in a controlled environment every day 88; sitting more than half the time 42, about half 35; standing about half the time 46; using the hands continually or almost 27, more than half the time 31; hazardous conditions every day 15, once a week or more 31; disease or infections every day 12, once a week or more 32, never 16; competition extreme 35, high 46; regular schedule 81; responsibility for the health and safety of others very high 31, high 38; exactness extremely important 54','see quantity','% of workers','ONET-MOLB')
c.row('us-edu',"United States, molecular biologists, what a new hire needs: bachelor's 35, post-doctoral training 35, doctorate 23",'35; 35; 23','% of answers','ONET-MOLB')
c.row('us-jobs','United States, group of biological scientists with molecular biologists, 2025: 59,600 jobs; 4,300 openings a year expected 2025--2035','59600; 4300','jobs','ONET-MOLB')
c.src('UK-NCS-RS','National Careers Service (England), Research scientist','https://nationalcareers.service.gov.uk/job-profiles/research-scientist')
c.row('uk-ncs-rs','United Kingdom, research scientist (all fields): starter 27,000, experienced 48,000 a year; 39 to 41 hours a week, evenings and weekends on shifts; first or upper second class degree usual, most continue to a doctorate, a start as research assistant is possible','27000; 48000; 39--41','GBP a year; hours','UK-NCS-RS')
common(c,'molb','molecular biologist')
us(c,'molb',60430,98920,'scipay:us-191029','biological scientists, all other',"Biological scientists outside the named specialities, percentiles mapped to experience.")
c.est('uk-est-0','UK 0 years: starter pay of a research scientist of any field (molb:uk-ncs-rs), assumed','27000','GBP a year','UK-NCS-RS')
c.est('uk-est-2-3','UK 2--3 years: linear between starter and experienced pay of a research scientist, the latter placed at 10 years, at 2.5 years','32250','GBP a year','UK-NCS-RS')
c.est('uk-est-5','UK 5 years: the same line at 5 years','37500','GBP a year','UK-NCS-RS')
c.est('uk-est-10','UK 10 years: low, median of biological scientists (scipay:uk-2112); high, experienced pay of a research scientist','46473; 48000','GBP a year','UK-NCS-RS; ONS-ASHE-T14')
for pt,l,h,m in (('0',27000,27000,'research scientist of any field assumed'),('2-3',32250,32250,'between starter and experienced pay'),('5',37500,37500,'between starter and experienced pay'),('10',46473,48000,'median of biological scientists (low), experienced pay (high)')):
    c.pay('uk',pt,l,h,'year','',2026,'E','molb:uk-est-'+pt+' molb:uk-ncs-rs',"Careers service, research scientist of any field, with the national median of biological scientists." if pt=='0' else '',m)
c.write()
