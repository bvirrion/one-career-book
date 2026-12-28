HEAD = '''# Ledger --- management accountant (prefix `manaacc`), Book 9, half B, no. 12, written 2026-12-23

Pay counts from the first post in management accounts, with the professional examinations taken beside the work. Shared rows: study-9b-accounting.md (`finacc`), study-9b-schools.md (`finbsch`), study-science-degrees.md (`scideg`), software developer (`dev`), bank pay (`finapay`), minimum pay (`minw`).
Codes (not printed): O*NET-SOC 13-2011.00; ISCO-08 2411; SOC 2020 2421; ROME M1204; CBO 2522-10.
Not read or not used: findajob.dwp.gov.uk (closed), robertwalters.co.uk and michaelpage.co.uk (barred or refused), jobs.service.gov.uk (vacancy removed), aicpa-cima.com qualification page (not found), icmai.in (no text).'''
SOURCES = {
'UK-PROS-MA': ('Prospects (Jisc), job profile, chartered management accountant', 'https://www.prospects.ac.uk/job-profiles/chartered-management-accountant'),
'UK-NCS-MA': ('National Careers Service (England), management accountant', 'https://nationalcareers.service.gov.uk/job-profiles/management-accountant'),
'FR-EDF': ('EDF group, vacancy FRA-REC-2026-28192, contrôleur de gestion industriel, Lyon, November 2026', 'https://www.edf.fr/en/edf-join-us/offer/detail/FRA-REC-2026-28192'),
'MNM-ACC': ('My Next Move (US Department of Labor sponsored), accountants and auditors', 'https://www.mynextmove.org/profile/summary/13-2011.00'),
}
ROWS = [
('uk-pros', 'United Kingdom, chartered management accountant: analyses operations and costs, prepares budgets, cash flows, profit and loss accounts, variance analysis with commentary, reports on products and markets; keeps spending within the budget; puts figures to managers who are not trained in finance; sometimes internal checks, grants and loans', 'list', 'text', 'UK-PROS-MA'),
('uk-hours', 'United Kingdom, same page: about 40 to 45 hours, Monday to Friday; extra hours at the end of the month and of the year; no weekends or shifts as a rule; some part-time and hybrid work; meetings across the organisation', '40--45', 'hours a week', 'UK-PROS-MA'),
('uk-cgma', 'United Kingdom, same page: professional qualification of CIMA (CGMA) with at least three years of practical experience; open to graduates of any subject, exemptions for relevant degrees, a certificate in business accounting first for those without; ACCA as the other body; apprenticeships of levels 4 and 7', '3', 'years', 'UK-PROS-MA'),
('uk-pay', 'United Kingdom, same page, data of AICPA and CIMA: part-qualified 30,000 to 42,000 a year; qualified 45,000 to 60,000; senior posts such as finance director 100,000 and more', '30000--42000; 45000--60000; 100000', 'GBP a year', 'UK-PROS-MA'),
('uk-scheme', 'United Kingdom, same page: graduate schemes can be highly competitive; larger employers recruit in autumn and may ask for a 2:1 degree, high school marks, good English and mathematics', 'rule', 'text', 'UK-PROS-MA'),
('uk-where', 'United Kingdom, same page: employers in banking, consultancy, health, insurance, government, manufacturing, retail, technology, transport, tourism, utilities; also accountancy firms and own practices', 'list', 'text', 'UK-PROS-MA'),
('uk-ncs', 'England, management accountant: degree in any subject and a graduate training scheme, or apprenticeships of level 4 and level 7; professional bodies CIMA, ACCA and IFA', '4; 7', 'level', 'UK-NCS-MA'),
('fr-edf', 'France, EDF group, Lyon, industrial management controller in a centre of about 60 people: reports of the factories, operational and financial indicators, budget and labour costs, new forecasts, monthly variances, common methods for 12 plants, visits to them at least once a month; SAP and Power BI; master\'s level in engineering or management and at least four to five years in a factory', '60; 12', 'people; plants', 'FR-EDF'),
('uk-mm', 'United Kingdom, London, recruiter guide 2026: part-qualified management accountant (bank) 30,000 to 35,000 / 35,000 to 40,000 / 40,000 to 45,000; management accountant in large corporations 55,000 to 70,000, then 70,000 to 75,000; in a bank 65,000 to 75,000 / 75,000 to 90,000 / 90,000 to 120,000', '30000--120000', 'GBP a year', 'MM-UK-ACC'),
('us-mnm', 'United States, accountants and auditors: median 83,680 a year, lowest tenth 56,020, highest tenth 144,090', '83680; 56020; 144090', 'USD a year', 'MNM-ACC'),
]
uk_mm('x', [(1,1),(1,1),(1,1)], 'x', 'accounting-finance') if False else SOURCES.setdefault('MM-UK-ACC', ('Morgan McKinley (recruiter), 2026 UK permanent salaries, accounting finance, London', 'https://www.morganmckinley.com/uk/salary-guide/accounting-finance/permanent-salaries'))
fr_mp('commercial and marketing management controller', [(35,45),(45,55),(55,80),(70,90)], 'Recruiter\'s guide, Paris region, contrôleur de gestion commercial.')
nl_cbs('0412', 'Hourly pay of financial specialists, times 2,080 hours; the first years on the group of trained business staff.', entry='042')
es_mp3('financial controller (controller financiero)', [(38,40),(40,48),(48,55)], [(42,45),(45,62),(62,80)], 'Recruiter\'s guide, financial controllers in small and large firms.')
pt_adecco('business controller', (30,60), (28,55), 'Recruiter\'s guide: business controllers, Porto and Lisbon.')
br_catho([('analista financeiro',3496.37),('analista de controladoria',4649.67),('analista de controladoria',4649.67),('controller',6164.21)], 'Averages of a job board: financial analyst, controlling analyst, controller; 13 payments.')
in_mp((48480*12,50480*12,'first two steps of the officers\' scale of the public banks, as a stand-in for a graduate'), [(10,25),(15,40),(30,75)], 'shared service centres, management information, decision support and planning', 'Officers\' scale of the public banks at the start, then a recruiter\'s guide for shared service centres.', 'FP-IN-PO', 'finapay:in-po')
id_aniday('professional services', (5,8), (9,16), (16,30), 'Salary guide: general bands of professional services.')
sa_zen('accountant', 7000, 10000, 16000, 'Salary guide, accountants with 3 to 7 years, spread over the four points.')
us_wa([('fiscal-analyst-1','A'),('fiscal-analyst-2','A'),('budget-analyst-3','A'),('budget-analyst-4','AL')], 'Pay scale of the State of Washington: fiscal analysts 1 and 2, budget analyst 3 (five to six years wanted), budget analyst 4, the supervisor.')
manual('uk', [(30000,35000,'G',''),(35000,40000,'G',''),(55000,70000,'G',''),(70000,75000,'G','')], 'year', '', 2026, 'MM-UK-ACC', 'GBP a year', f'{P}:uk-mm', 'Recruiter\'s guide, London: part-qualified in the first years, then qualified management accountants in large corporations.')
