HEAD = '''# Ledger --- bookkeeper (prefix `bookke`), Book 9, half B, no. 8, written 2026-12-23

Pay counts from the first post as a bookkeeper; employees only, the self-employed set their own fees. Shared rows: study-9b-accounting.md (`finacc`), study-9b-schools.md (`finbsch`), study-science-degrees.md (`scideg`), software developer (`dev`), central pay matrix (`humbpay`), dearness allowance (`lawbpay`), US wages (`bls`).
Codes (not printed): O*NET-SOC 43-3031.00; ISCO-08 3313; SOC 2020 4122; ROME M1203; CBO 3511-05.
Not read or not used: charityjob.co.uk (403), roberthalf.com (barred by its terms), aat.org.uk/membership/bookkeeping (404), cfc.org.br (403), jooble.org (barred).'''
SOURCES = {
'US-ELKO': ('Elko County (Nevada), vacancy, library bookkeeper, 2026 (GovernmentJobs.com)', 'https://www.governmentjobs.com/jobs/5583501-0/bookkeeper'),
'UK-IAB': ('International Association of Bookkeepers, home page with questions on membership and anti-money-laundering supervision', 'https://www.iab.org.uk/'),
'BR-CRCCE': ('Conselho Regional de Contabilidade do Ceará, perguntas frequentes, registro (PDF)', 'https://www.crc-ce.org.br/crcnovo/files/Perguntas_Frequentes_registro.pdf'),
'ID-BOGOR': ('Vacancy, staff accounting, PT Amanah Media Pro, Bogor (on kitalulus.com, closed)', 'https://kitalulus.com/lowongan/detail/staff-accounting-kza1'),
}
ROWS = [
('us-elko', 'United States, Elko (Nevada), county library, bookkeeper, 30 hours a week: daily cash receipts, claims for payment with invoices, payroll claims, records of leave, inventory of equipment, grants, reconciliation with the county ledger, petty cash of the bookmobile driver, orders of cleaning supplies, figures for the budget and the state library; high school degree', '30', 'hours a week', 'US-ELKO'),
('us-elkopay', 'United States, Elko, the same post: 21.57 to 31.28 an hour', '21.57--31.28', 'USD an hour', 'US-ELKO'),
('uk-iab', 'United Kingdom: whoever offers bookkeeping, payroll or tax services to the public as a business must be supervised against money laundering before starting, by the tax office or an approved professional body; three grades of professional membership', 'rule', 'text', 'UK-IAB'),
('br-crc', 'Brazil: accounting technicians could ask for registration with the regional council until 1 June 2015; since then only holders of a bachelor in accounting are registered; technicians registered by then keep their right to practise', '2015', 'year', 'BR-CRCCE'),
('fr-chef', 'France, recruiter\'s guide 2026, Paris region, chief accountant (chef comptable), fixed pay with 0--2 years in the post: 45,000 to 55,000', '45000--55000', 'EUR a year', 'MP-FR'),
('id-bogor', 'Indonesia, Bogor, media company: financial statements, invoices and notes, transactions in the general ledger, files, closing of the month and of the year; vocational school (SMK) in accounting at least; one year of experience, but beginners may apply; knowledge of taxes; Excel', 'list', 'text', 'ID-BOGOR'),
]
fr_mp('sole accountant of a firm (comptable unique)', [(32,35),(35,40),(40,50),(50,60)], 'Recruiter\'s guide, Paris region, fixed pay of the sole accountant of a small firm.')
nl_cbs('0421', 'Hourly pay of employed bookkeepers, times 2,080 hours; quartiles stand for years.')
es_mp3('accountant (contable)', [(25,35),(35,42),(42,48)], [(35,42),(42,45),(45,55)], 'Recruiter\'s guide, contable in small and medium firms.', pick='sme')
pt_adecco('accountant', (25.2,40), (21,35), 'Recruiter\'s guide: accountants without the certified title, Porto and Lisbon.')
br_catho([('técnico contábil',2231.52),('assistente contábil',2712.02),('contador',3356.02),('analista contábil',4024.13)], 'Averages of a job board, from accounting technician to accountant and analyst; 13 payments.')
manual('in', [(29200*1.63,29200*1.63,'E','first cell of level 5 with the dearness allowance of 63 %'),(31000*1.63,31900*1.63,'E','third and fourth cell'),(33900*1.63,33900*1.63,'E','sixth cell'),(39200*1.63,39200*1.63,'E','eleventh cell')], 'month', 12, 2026, 'IN-7CPC-NII', 'INR a month', 'humbpay:in-l5 lawbpay:in-da', 'Level 5 of the central pay matrix with dearness allowance, assumed here for a bookkeeper in public service; small firms publish nothing.')
row('id-guide', 'Indonesia, salary guide 2026, pay a month: accountant with 2 to 5 years 6 to 10 million; professional services, middle level, 9 to 16 million', '6000000--16000000', 'IDR a month', 'ID-ANIDAY')
manual('id', [(5729876,5729876,'E','legal minimum of Jakarta, assumed for a beginner'),(6000000,10000000,'G',''),(6000000,10000000,'G',''),(12500000,16000000,'E','upper half of the middle band of professional services')], 'month', 13, 2026, 'ID-ANIDAY', 'IDR a month', f'{P}:id-guide minw:id-ump', 'Salary guide, accountants with 2 to 5 years; the first and the last point are estimates.')
row('sa-guide', 'Saudi Arabia, salary guide 2024--2025, accountant, middle level (3 to 7 years), gross pay a month: lowest 7,000, median 10,000, highest 16,000', '7000; 10000; 16000', 'SAR a month', 'SA-ZENHR')
manual('sa', [(6000,6000,'E','legal minimum for accounting posts with a bachelor\'s degree'),(7000,7000,'E','lowest pay of an accountant with 3 to 7 years'),(8500,8500,'E','half way from that lowest pay to the median'),(10000,10000,'E','median of an accountant with 3 to 7 years')], 'month', 12, 2025, 'SA-ZENHR', 'SAR a month', f'finacc:sa-hrsd {P}:sa-guide', 'Legal minimum of the localisation rule for graduates, then a salary guide for accountants.')
us_wa([('fiscal-technician-2','A'),('fiscal-technician-3','A'),('fiscal-specialist-1','A'),('fiscal-specialist-2','AL')], 'Pay scale of the State of Washington: fiscal technicians 2 and 3, then fiscal specialists 1 and 2, the staff who keep the financial records of a state office.')
uk_mm('bookkeeper in smaller firms', [(28,32),(32,35),(35,40)], 'Recruiter\'s guide, London, bookkeepers in small and medium firms.', 'accounting-finance')
