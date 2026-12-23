# Ledger --- ERP consultant (prefix `erp`), Book 7, written 2026-12-12

Ids of other ledgers (dev:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| SAL-SAPJR | Salary.com, Junior SAP Consultant salary in the United States (``as of December 01, 2026''; average by years of experience) | https://www.salary.com/research/salary/position/junior-sap-consultant-salary |
| MM-UK-PERM | Morgan McKinley (recruiter), 2026 Technology UK Permanent Salaries, London, bands 0--3, 3--5 and 5+ years | https://www.morganmckinley.com/uk/salary-guide/technology/permanent-salaries |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología, Business Applications (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| MP-FR-TECH | Michael Page France, Étude de rémunérations 2026, Technologies grids (fixed gross, Paris region, bands 0--2, 2--5, 5--10, 10--15+ years; freelance day rates) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| PT-LJ-2025 | Landing.Jobs, Tech Talent Trends Report 2025 -- Portugal, 7th edition (survey; gross annual salaries, full-time employees) | https://campaign.landing.jobs/hubfs/Tech%20Talent%20Trends%20Report%202025.pdf?hsLang=en |
| BLS-OOH-CSA | US Bureau of Labor Statistics, Occupational Outlook Handbook, Computer Systems Analysts | https://www.bls.gov/ooh/computer-and-information-technology/computer-systems-analysts.htm |
| SAP-BS7 | SAP News Center, ``Beyond 2030: SAP Business Suite 7, SAP NetWeaver customers, third-party databases and Java'' (7 October 2026) | https://news.sap.com/2026/10/beyond-2030-sap-business-suite-7-sap-netweaver-customers-third-party-databases-java/ |
| SAP-CERT-FI | SAP Learning, SAP Certified -- SAP S/4HANA Cloud Private Edition, Financial Accounting (C\_TS4FI) | https://learning.sap.com/certifications/sap-certified-associate-sap-s-4hana-for-financial-accounting |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| erp:us-g-0 | Average salary, junior SAP consultants (salary-data firm's page by years), US, less than 1 year | 63977 | USD a year | SAL-SAPJR | 2026-12-12 |
| erp:us-g-1 | Same, 1--2 years | 92063 | USD a year | SAL-SAPJR | 2026-12-12 |
| erp:us-g-2 | Same, 2--4 years | 104052 | USD a year | SAL-SAPJR | 2026-12-12 |
| erp:us-g-5 | Same, 5--8 years | 123324 | USD a year | SAL-SAPJR | 2026-12-12 |
| erp:us-g-10 | Same, more than 8 years | 136758 | USD a year | SAL-SAPJR | 2026-12-12 |
| erp:uk-g-3 | SAP FICO Consultant, London, permanent, 0--3 years (2026) | 55000--65000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| erp:uk-g-5 | SAP FICO Consultant, London, permanent, 3--5 years (2026) | 65000--75000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| erp:uk-g-10 | SAP FICO Consultant, London, permanent, 5+ years (2026) | 75000--85000 | GBP a year | MM-UK-PERM | 2026-12-12 |
| erp:uk-g-other | London, permanent, 0--3 / 3--5 / 5+ years (2026): SAP Solutions Architect 90--100 / 100--125 / 125--155; SAP HANA Consultant 60--70 / 70--75 / 80--85; Dynamics AX Consultant 65--75 / 75--85 / 85--95 (thousand GBP) | 90000--155000 | GBP a year (SAP solutions architect) | MM-UK-PERM | 2026-12-12 |
| erp:es-g-1 | SAP SD/MM Consultant, 1--3 years in the position, Spain, 2026 | 35000--45000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| erp:es-g-4 | SAP SD/MM Consultant, 4--7 years, Spain, 2026 | 45000--65000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| erp:es-g-8 | SAP SD/MM Consultant, 8 years or more, Spain, 2026 | 65000--80000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| erp:es-g-other | Spain, 2026, 1--3 / 4--7 / 8+ years (thousand EUR): SAP FICO consultant 35--45 / 45--65 / over 65; Microsoft Dynamics 365/BC 25--35 / 35--48 / 48--70; functional consultant 25--35 / 35--45 / 45--63; SAP project manager 50--65 / 65--75 / 75--90 (bonus 10--15 %) | 25000--90000 | EUR a year | ES-MP-2026 | 2026-12-12 |
| erp:fr-g-0 | Chef de projet fonctionnel (ERP, CRM, BI), Paris region, fixed gross, 0--2 years (2026) | 40000--45000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| erp:fr-g-2 | Same, 2--5 years | 45000--60000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| erp:fr-g-5 | Same, 5--10 years | 60000--70000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| erp:fr-g-10 | Same, 10--15 years and more: over 70,000 (open band); Chef de projet SAP 45--55 / 55--70 / 70--90 / over 90 thousand | 70000 | EUR a year (lower bound) | MP-FR-TECH | 2026-12-12 |
| erp:fr-tjm | Freelance day rate, ERP project manager or consultant, Paris, excluding VAT, by experience band (0--2 / 2--5 / 5--10 / 10--15+): 650--750 / 750--850 / 850--950 / 950--1,100 | 650--1100 | EUR a day | MP-FR-TECH | 2026-12-12 |
| erp:pt-r-0 | Average gross annual salary, business applications (BI/CRM/ERP), full-time employees, Portugal, less than 3 years, 2025 | 25000 | EUR a year | PT-LJ-2025 | 2026-12-12 |
| erp:pt-r-5 | Same, 3 to 6 years | 30000 | EUR a year | PT-LJ-2025 | 2026-12-12 |
| erp:pt-r-10 | Same, more than 6 years | 43068 | EUR a year | PT-LJ-2025 | 2026-12-12 |
| erp:us-csa-pay | Median annual pay, computer systems analysts, US, May 2025 (lowest 10 % under 67,340; highest 10 % over 167,710) | 105850 | USD a year | BLS-OOH-CSA | 2026-12-12 |
| erp:us-csa-jobs | Computer systems analysts, US: jobs 2025; projected growth 2025--2035 8 % (about 42,900 jobs); about 32,900 openings a year | 544400 | jobs | BLS-OOH-CSA | 2026-12-12 |
| erp:us-csa-employers | Computer systems analysts, US, largest employers: computer systems design and related services 23 %; finance and insurance 13 %; management of companies 10 %; government 7 %; health care and social assistance 7 % | 23 | % (systems design) | BLS-OOH-CSA | 2026-12-12 |
| erp:us-csa-tasks | Computer systems analysts, US, duties: consult managers on the role of IT systems; research technologies and analyse costs and benefits; design systems by configuring hardware and software; oversee installation and customisation and test systems; write instruction manuals and train end users; many specialise in systems for one industry (financial, engineering) | 6 | duties listed | BLS-OOH-CSA | 2026-12-12 |
| erp:us-csa-route | Computer systems analysts, US: typically a bachelor's degree in computer science or information systems; some firms hire business or liberal arts graduates; business courses or a management information systems major may help; some employers prefer an MBA with an information systems concentration; industry knowledge helpful; most work full time | 4 | years (bachelor's) | BLS-OOH-CSA | 2026-12-12 |
| erp:us-csa-adv | Computer systems analysts, US, advancement: project manager, IT director or chief technology officer | 3 | roles named | BLS-OOH-CSA | 2026-12-12 |
| erp:all-bs7 | SAP Business Suite 7: mainstream maintenance through 31 December 2027, optional extended maintenance through 31 December 2030 | 2027; 2030 | year | SAP-BS7 | 2026-12-12 |
| erp:all-cert-fi | SAP Certified -- S/4HANA Cloud Private Edition, Financial Accounting (C\_TS4FI): 3 hours, pass score 60 %, English; attempts bought through a Learning Hub subscription | 60 | % pass score | SAP-CERT-FI | 2026-12-12 |
| erp:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 4120--5660 | EUR a month | ES-MP-2026 | 2026-12-12 |
| erp:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 4490--6150 | EUR a month | ES-MP-2026 | 2026-12-12 |
| erp:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200 a month) $\times$ (erp:es-g-4 mid 55 / dev:es-g-5 mid 50 = 1.1000), rounded to three significant figures | 5000--6820 | EUR a month | ES-MP-2026 | 2026-12-12 |
| erp:br-est-0 | Estimate (E): dev:br-g-0 (4400--4400 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 5420--5420 | BRL a month | ES-MP-2026 | 2026-12-12 |
| erp:br-est-2-3 | Estimate (E): dev:br-g-2 (7000--7000 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 8620--8620 | BRL a month | ES-MP-2026 | 2026-12-12 |
| erp:br-est-5 | Estimate (E): dev:br-g-5 (9500--9500 a month) $\times$ (erp:es-g-4 mid 55 / dev:es-g-5 mid 50 = 1.1000), rounded to three significant figures | 10400--10400 | BRL a month | ES-MP-2026 | 2026-12-12 |
| erp:br-est-10 | Estimate (E): dev:br-g-10 (12000--12000 a month) $\times$ (erp:es-g-8 mid 72.5 / dev:es-g-10 mid 65 = 1.1154), rounded to three significant figures | 13400--13400 | BRL a month | ES-MP-2026 | 2026-12-12 |
| erp:in-est-0 | Estimate (E): dev:in-est-0 (380000--836000 a year) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 468000--1030000 | INR a year | ES-MP-2026 | 2026-12-12 |
| erp:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 615000--1350000 | INR a year | ES-MP-2026 | 2026-12-12 |
| erp:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (erp:es-g-4 mid 55 / dev:es-g-5 mid 50 = 1.1000), rounded to three significant figures | 1100000--2200000 | INR a year | ES-MP-2026 | 2026-12-12 |
| erp:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (erp:es-g-8 mid 72.5 / dev:es-g-10 mid 65 = 1.1154), rounded to three significant figures | 2900000--3900000 | INR a year | ES-MP-2026 | 2026-12-12 |
| erp:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 6150000--9850000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| erp:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 6150000--9850000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| erp:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (erp:es-g-4 mid 55 / dev:es-g-5 mid 50 = 1.1000), rounded to three significant figures | 11000000--19800000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| erp:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (erp:es-g-8 mid 72.5 / dev:es-g-10 mid 65 = 1.1154), rounded to three significant figures | 20100000--39000000 | IDR a month | ES-MP-2026 | 2026-12-12 |
| erp:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 14800--22200 | SAR a month | ES-MP-2026 | 2026-12-12 |
| erp:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (erp:es-g-1 mid 40 / dev:es-g-2 mid 32.5 = 1.2308), rounded to three significant figures | 14800--22200 | SAR a month | ES-MP-2026 | 2026-12-12 |
| erp:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (erp:es-g-4 mid 55 / dev:es-g-5 mid 50 = 1.1000), rounded to three significant figures | 19800--30800 | SAR a month | ES-MP-2026 | 2026-12-12 |
| erp:sa-est-10 | Estimate (E): dev:sa-est-10 (23900--37200 a month) $\times$ (erp:es-g-8 mid 72.5 / dev:es-g-10 mid 65 = 1.1154), rounded to three significant figures | 26700--41500 | SAR a month | ES-MP-2026 | 2026-12-12 |
| erp:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (erp:fr-g-5 mid 65 / dev:fr-g-5 mid 67.5 = 0.9630), rounded to three significant figures | 72800--91000 | EUR a year | MP-FR-TECH | 2026-12-12 |
| erp:nl-cbs | Netherlands, CBS 86355, BRC 0813 systems analysts and ICT advisers, 2025: gross hourly pay P25 30.4, median 39.4, P75 48.2 (special payments such as the 8 % holiday allowance excluded); 155 thousand employees | 39.4 | EUR an hour | CBS-86355 | 2026-12-12 |
| erp:nl-est-cbs | Estimate, Netherlands, 10 years: the occupation's 2025 median hourly pay over all ages (erp:nl-cbs) standing for 10 years, times 2,080 hours (40 a week); the holiday allowance is not added | 39.4 | EUR an hour | CBS-86355 | 2026-12-12 |
| erp:uk-ashe | UK, ASHE 2025 Table 14, SOC 2020 2133 IT business analysts, architects and systems designers, full-time employee jobs: median gross annual pay (p10 35,537, 161 thousand jobs) | 60380 | GBP a year | ONS-ASHE-T14 | 2026-12-12 |
