# Ledger --- database administrator (prefix `dba`), Book 7, written 2026-12-11

Ids of other ledgers (dev:, stitdip:, stcomp:, netadm:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| BLS-OOH-DBA | US Bureau of Labor Statistics, Occupational Outlook Handbook, Database Administrators and Architects (pay of May 2025) | https://www.bls.gov/ooh/computer-and-information-technology/database-administrators.htm |
| NCS-DBA | National Careers Service (Department for Education), job profile Database administrator | https://nationalcareers.service.gov.uk/job-profiles/database-administrator |
| FR-TPC-DBA | The Product Crew (recruitment firm), salary study 2026, Database Administrator (updated March 2026) | https://tpc-recrutement.com/ressources/salaires/data/database-administrator |
| MM-UK-PERM | Morgan McKinley (recruiter), 2026 Technology UK Permanent Salaries, London, bands 0--3, 3--5 and 5+ years | https://www.morganmckinley.com/uk/salary-guide/technology/permanent-salaries |
| MP-FR-TECH | Michael Page (PageGroup France), Étude de rémunérations 2026, Technology grids (fixed gross annual salary, Paris region, by years of experience in the post: 0--2, 2--5, 5--10, 10--15 and more), pp.\ 77--78 (PDF copy hosted on a business school's alumni site) | https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf |
| ID-PP5-2024 | Peraturan Pemerintah No. 5 Tahun 2024, Lampiran: Daftar gaji pokok pegawai negeri sipil (in force from 1 January 2024; certified copy hosted by Universitas Gadjah Mada) | https://luk.tsipil.ugm.ac.id/atur/PP5-2024GajiPNS.pdf |
| ID-PERPRES9-2017 | Peraturan Presiden No. 9 Tahun 2017 tentang Tunjangan Jabatan Fungsional Pranata Komputer (copy hosted by the Ministry of Defence) | https://www.kemhan.go.id/itjen/wp-content/uploads/2017/08/ps9-2017.pdf |
| BLS-OOH-MGR | US Bureau of Labor Statistics, Occupational Outlook Handbook, Computer and Information Systems Managers (pay of May 2025; last modified 30 November 2026) | https://www.bls.gov/ooh/management/computer-and-information-systems-managers.htm |
| BLS-CPS11 | US Bureau of Labor Statistics, Labor Force Statistics from the Current Population Survey, tables 11 and 11b, employed persons by detailed occupation, 2025 annual averages | https://www.bls.gov/cps/cpsaat11.htm |
| BLS-CPS39 | US Bureau of Labor Statistics, Current Population Survey, table 39, median weekly earnings of full-time wage and salary workers by detailed occupation, 2025 | https://www.bls.gov/cps/cpsaat39.htm |
| ONET-1242 | O*NET OnLine, 15-1242.00 Database Administrators, work context and education (US Department of Labor; updated 2026) | https://www.onetonline.org/link/details/15-1242.00 |
| PROSP-DBA | Prospects (Jisc), job profile Database administrator (February 2026) | https://www.prospects.ac.uk/job-profiles/database-administrator |
| UWV-ICT25 | UWV, ICT-beroepen in beeld (27 May 2025) | https://www.uwv.nl/assets-kai/files/7bb39f40-eed5-4c0f-a869-c417416f0bf4/ICT-beroepen-in-beeld.pdf |
| UWV-ICT | UWV, Arbeidsmarktinformatie sector ICT (figures to July 2026) | https://www.uwv.nl/nl/arbeidsmarktinformatie/sector/ict |
| INSEE-NUM | Insee, L'économie et la société à l'ère du numérique, Insee Références, Métiers du numérique (14 October 2025) | https://www.insee.fr/fr/statistiques/8616855 |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |
| BR-EMPREGOS | Empregos.com.br (as read for `brpay`) | sources/ledger/study-brazil-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| dba:us-pay | Median annual wage, database administrators, May 2025 (database architects 139,500) | 104620 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-jobs | Jobs, US, 2025: database administrators 75,000, database architects 69,500 | 75000; 69500 | jobs | BLS-OOH-DBA | 2026-12-11 |
| dba:us-tasks | Database administrators ensure databases run efficiently: back up and restore data, keep data secure, monitor performance, manage user permissions; system DBAs (physical and technical upkeep) and application DBAs (one application's database); database architects design and build new databases, build data models, integrate existing databases | list | text | BLS-OOH-DBA | 2026-12-11 |
| dba:us-ind | Largest employers of database administrators: computer systems design 14 %, finance and insurance 12 %, educational services 11 %, state and local government 9 %, information 8 % | 14; 12; 11; 9; 8 | % | BLS-OOH-DBA | 2026-12-11 |
| dba:us-hours | Most database administrators and architects work full time | statement | text | BLS-OOH-DBA | 2026-12-11 |
| dba:us-edu | Typical entry: bachelor's degree in computer and information technology or a related field such as engineering; some study business; employers may prefer a master's in data or database management; SQL needed; certification offered by software vendors or vendor-neutral providers, which employers may require | rule | text | BLS-OOH-DBA | 2026-12-11 |
| dba:us-adv | Database administrators and architects may advance to computer and information systems managers; experienced DBAs may become database architects | statement | text | BLS-OOH-DBA | 2026-12-11 |
| dba:uk-pay | Average salary, database administrator, UK: starter 28,000, experienced 62,000 | 28000; 62000 | GBP a year | NCS-DBA | 2026-12-11 |
| dba:uk-pay-usd | dba:uk-pay / fx:uk-2025 (0.759474): 28,000 = USD 36,900; 62,000 = USD 81,600 | 36900; 81600 | USD a year | NCS-DBA | 2026-12-11 |
| dba:uk-hours | Typical hours 37 to 39 a week; on call | 37; 39 | hours a week | NCS-DBA | 2026-12-11 |
| dba:uk-routes | Routes: HND, degree or postgraduate qualification then a company training scheme (useful subjects: computer science, business information systems, software engineering, IT management, mathematics); apprenticeships: data engineer (level 5), digital and technology solutions professional (level 6) and specialist (level 7); a level 2 foundation apprenticeship for a junior or assistant start; graduate training schemes | list | text | NCS-DBA | 2026-12-11 |
| dba:uk-tasks | Duties: consult clients on their database needs and work with developers on design; decide what data to use and how to structure it; test prototypes for faults; maintain, back up and correct data; manage user access and security; make sure systems meet storage and security standards; support users | list | text | NCS-DBA | 2026-12-11 |
| dba:uk-env | Workplace: an office or a client's business | list | text | NCS-DBA | 2026-12-11 |
| dba:uk-prog | Career path: systems analyst, IT project manager, web developer, network manager; consultancy or self-employment | list | text | NCS-DBA | 2026-12-11 |
| dba:fr-r-all | Database administrators, France, all levels, 2026: median 56,000, 25th percentile 48,000, 90th percentile 64,000 | 56000 | EUR a year | FR-TPC-DBA | 2026-12-11 |
| dba:fr-r-usd | dba:fr-r-all / fx:eur-2025 (0.884969) | 63300 | USD a year | FR-TPC-DBA | 2026-12-11 |
| dba:uk-g-3 | Database Administrator, London, permanent, 0--3 years (2026); SQL developer 45,000--60,000 | 50000--60000 | GBP a year | MM-UK-PERM | 2026-12-11 |
| dba:uk-g-5 | Database Administrator, London, permanent, 3--5 years (2026) | 60000--80000 | GBP a year | MM-UK-PERM | 2026-12-11 |
| dba:uk-g-10 | Database Administrator, London, permanent, 5+ years (2026) | 80000--105000 | GBP a year | MM-UK-PERM | 2026-12-11 |
| dba:fr-dev-0 | Ingénieur d'études et développement (C\#/.Net, Java, PHP, JS), Paris region, fixed gross, 0--2 years (2026) | 42000--50000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:fr-dev-2 | Ingénieur d'études et développement, Paris region, fixed gross, 2--5 years (2026) | 47000--60000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (dba:fr-g-0 mid 46000 / dba:fr-dev-0 mid 46000 = 1.0000), rounded to three significant figures | 30700--30700 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (dba:fr-g-2 mid 55000 / dba:fr-dev-2 mid 53500 = 1.0280), rounded to three significant figures | 31600--31600 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 40000--40000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 56800--56800 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (dba:fr-g-2 mid 55000 / dba:fr-dev-2 mid 53500 = 1.0280), rounded to three significant figures | 514000--1130000 | INR a year | MP-FR-TECH | 2026-12-11 |
| dba:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 1000000--2000000 | INR a year | MP-FR-TECH | 2026-12-11 |
| dba:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 2600000--3500000 | INR a year | MP-FR-TECH | 2026-12-11 |
| dba:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (dba:fr-g-0 mid 46000 / dba:fr-dev-0 mid 46000 = 1.0000), rounded to three significant figures | 5000000--8000000 | IDR a month | MP-FR-TECH | 2026-12-11 |
| dba:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 18000000--35000000 | IDR a month | MP-FR-TECH | 2026-12-11 |
| dba:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (dba:fr-g-0 mid 46000 / dba:fr-dev-0 mid 46000 = 1.0000), rounded to three significant figures | 12000--18000 | SAR a month | MP-FR-TECH | 2026-12-11 |
| dba:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (dba:fr-g-2 mid 55000 / dba:fr-dev-2 mid 53500 = 1.0280), rounded to three significant figures | 12300--18500 | SAR a month | MP-FR-TECH | 2026-12-11 |
| dba:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 18000--28000 | SAR a month | MP-FR-TECH | 2026-12-11 |
| dba:fr-g-0 | DBA/DataOps engineer, Paris region, fixed gross, 0--2 years (2026) | 42000--50000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:fr-g-2 | DBA/DataOps engineer, Paris region, fixed gross, 2--5 years (2026) | 50000--60000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:fr-g-5 | DBA/DataOps engineer, Paris region, fixed gross, 5--10 years (2026) | 60000--75000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:fr-g-10 | DBA/DataOps engineer, Paris region, fixed gross, 10--15 and more years (2026): more than 75,000 | 75000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:fr-g-dev | Ingénieur d'études et développement (C\#/.Net, Java, PHP, JS), Paris region, fixed gross, 5--10 years (2026) | 60000--75000 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:fr-est-10 | Estimate (E): dev:fr-est-10 (75600--94500 a year) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures; the guide gives only a floor (dba:fr-g-10) | 75600--94500 | EUR a year | MP-FR-TECH | 2026-12-11 |
| dba:nl-cbs | CBS, employees' hourly pay 2025, 08 ICT beroepen: p25 27, median 34.9, p75 43.6 an hour (excluding special payments); median x 38 hours x 52 weeks / 12 = 5747 a month | 5747 | EUR a month | CBS-86355 | 2026-12-11 |
| dba:id-pns | Civil-service basic pay a month (PP 5/2024): III/a MKG 0 2,785,700; MKG 2 2,873,500; MKG 4 2,964,000; III/b MKG 4 3,089,300; III/b MKG 10 3,390,500; III/c MKG 10 3,533,900; a pay step every 2 years | 2785700; 2873500; 2964000; 3089300; 3390500; 3533900 | IDR a month | ID-PP5-2024 | 2026-12-11 |
| dba:id-tf | Functional allowance of government computer staff (Pranata Komputer) a month: Ahli Pertama 540,000; Ahli Muda 960,000 | 540000; 960000 | IDR a month | ID-PERPRES9-2017 | 2026-12-11 |
| dba:uk-ashe-median | gross annual pay, SOC 3133 database administrators and web content technicians, full-time jobs, median, 2025 | 37481.7 | GBP a year | ONS-ASHE-T14 | 2026-12-11 |
| dba:us-pct | Annual wage May 2025, lowest 10 % below and highest 10 % above: database administrators; database architects | 60230 and 163320; 86240 and 204000 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-ind-pay | Median wage of database administrators by industry, May 2025: computer systems design; finance and insurance; information; state and local government; education | 124130; 123280; 121800; 103760; 86330 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-arch-ind-pay | Median wage of database architects by industry, May 2025: computer systems design; publishing, broadcasting and content; finance and insurance; management of companies; consulting | 148680; 147890; 146470; 139320; 130690 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-arch-ind | Database architects, share of jobs by industry, 2025: computer systems design; finance and insurance; publishing, broadcasting and content; management of companies; consulting | 23; 15; 15; 9; 6 | % of jobs | BLS-OOH-DBA | 2026-12-11 |
| dba:us-cert | Certification is typically offered directly by software vendors or vendor-neutral certification providers | statement | text | BLS-OOH-DBA | 2026-12-11 |
| dba:us-cps | Database administrators and architects, US 2025: employed; women; median age | 148; 36.3; 44.1 | thousand; %; years | BLS-CPS11 | 2026-12-11 |
| dba:us-cps-age | Database administrators and architects by age, US 2025: 25-34; 35-44; 45-54; 55-64; 65 and over | 44; 33; 32; 35; 4 | thousand | BLS-CPS11 | 2026-12-11 |
| dba:us-cps-earn | Median weekly earnings, full-time database administrators and architects, US 2025: all; men | 2405; 2581 | USD a week | BLS-CPS39 | 2026-12-11 |
| dba:us-onet-week | Duration of typical work week, 15-1242 Database Administrators: more than 40 hours; 40 hours; less than 40 hours | 16; 68; 15 | % of respondents | ONET-1242 | 2026-12-11 |
| dba:us-onet-sched | Database administrators: regular schedule; use e-mail every day; indoors, environmentally controlled, every day | 93; 92; 90 | % of respondents | ONET-1242 | 2026-12-11 |
| dba:us-onet-freedom | Database administrators, freedom to make decisions: a lot; some | 56; 38 | % of respondents | ONET-1242 | 2026-12-11 |
| dba:us-onet-contact | Database administrators, contact with others: constant; most of the time | 23; 71 | % of respondents | ONET-1242 | 2026-12-11 |
| dba:us-onet-decide | Database administrators, frequency of decision making: every day; once a week or more | 17; 70 | % of respondents | ONET-1242 | 2026-12-11 |
| dba:us-onet-zone | Database administrators, job zone | Job Zone Four: Considerable Preparation Needed | text | ONET-1242 | 2026-12-11 |
| dba:us-onet-edu | Database administrators, education required of new hires: bachelor's degree; post-baccalaureate certificate; associate's degree | 89; 4; 3 | % of respondents | ONET-1242 | 2026-12-11 |
| dba:us-onet-titles | Sample reported titles of 15-1242: database administration manager, database administrator, database analyst, database coordinator, database engineer, database manager | list | text | ONET-1242 | 2026-12-11 |
| dba:us-mgr | Computer and information systems managers, annual wage May 2025: median; lowest 10 % below; highest 10 % above | 175140; 107550; 297510 | USD a year | BLS-OOH-MGR | 2026-12-11 |
| dba:uk-p-0 | Starting salary of graduate database administrators, UK | 28000 | GBP a year | PROSP-DBA | 2026-12-11 |
| dba:uk-p-jr | Database administrator with some experience, in a junior position, UK | 35000-45000 | GBP a year | PROSP-DBA | 2026-12-11 |
| dba:uk-p-sr | Database administrator with substantial experience, in a senior position, UK: up to | 62000 | GBP a year | PROSP-DBA | 2026-12-11 |
| dba:uk-p-day | Contract database administrator day rate, UK: up to | 550 | GBP a day | PROSP-DBA | 2026-12-11 |
| dba:uk-p-hours | Hours: usually 37 to 40 a week, Monday to Friday, with regular unsocial hours; overnight and weekend work; on call when a critical problem occurs | 37-40 | hours a week | PROSP-DBA | 2026-12-11 |
| dba:uk-p-cert | Certifications named: Microsoft Certified Azure Database Administrator Associate; Oracle Database certification; SAP Certified Associate Database Administrator | list | text | PROSP-DBA | 2026-12-11 |
| dba:uk-p-prog | Larger organisations may offer structured career paths to lead or senior database administrator | statement | text | PROSP-DBA | 2026-12-11 |
| dba:nl-tight | Labour-market tightness for network and database specialists stays high, and has risen since 2022 while it eased for most ICT occupations | statement | text | UWV-ICT25 | 2026-12-11 |
| dba:nl-share | Share of Dutch ICT workers who are administrators or security, database or network specialists, 2023-2024 | nearly 20 | % | UWV-ICT25 | 2026-12-11 |
| dba:nl-ict | People in an ICT occupation, Netherlands (latest); share working full time; share self-employed (2025) | 589000; 77; 15 | people; %; % | UWV-ICT | 2026-12-11 |
| dba:fr-num | Digital occupations in France, 2021-2023: people; women's share; part-time share; open-ended contract or civil servant | 1300000; 24; 6; 79 | people; %; %; % | INSEE-NUM | 2026-12-11 |
| dba:uk-ashe | gross annual pay, SOC 3133 database administrators and web content technicians, full-time jobs, 2025: median; 25th percentile; 75th percentile; jobs | 37481.7; 30336.3; 47842.0; 33000 | GBP a year; jobs | ONS-ASHE-T14 | 2026-12-11 |
| dba:es-ine | Gross annual pay 2022, Spain: CNO-11 subgroup 27 IT professionals, mean and median; subgroup 38 ICT technicians, mean and median | 45093.97 and 41845.95; 33908.59 and 30242.58 | EUR a year | INE-EES-OCC | 2026-12-11 |
| dba:nl-cbs-0812 | Gross hourly pay 2025 (excluding special payments), BRC 0812 system administrators and network specialists: 25th percentile; median; 75th percentile | 29.0; 34.9; 40.8 | EUR an hour | CBS-86355 | 2026-12-11 |
| dba:fr-insee | Median band of gross annual pay of full-time jobs held all year, 2023: PCS 388A IT study and development engineers, ages 23-26; ages 31-34; PCS 478B IT production and operations technicians, ages 23-26; ages 27-30 | 40000-49999; 50000 or more; 30000-34999; 30000-34999 | EUR a year | INSEE-BTS2023 | 2026-12-11 |
| dba:us-ft | Most database administrators and architects work full time; many work in firms that provide computer design services | statement | text | BLS-OOH-DBA | 2026-12-11 |
| dba:us-masters | Employers may prefer applicants with a master's degree focusing on data or database management | statement | text | BLS-OOH-DBA | 2026-12-11 |
| dba:us-hourly | Median hourly wage, database administrators and architects together, May 2025 | 60.94 | USD an hour | BLS-OOH-DBA | 2026-12-11 |
| dba:us-sim-analyst | Similar occupation: computer systems analysts, median annual pay 2025 | 105850 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-sim-netarch | Similar occupation: computer network architects, median annual pay 2025 | 134050 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-sim-sec | Similar occupation: information security analysts, median annual pay 2025 | 129180 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-sim-prog | Similar occupation: computer programmers, median annual pay 2025 | 100390 | USD a year | BLS-OOH-DBA | 2026-12-11 |
| dba:us-cps-mgr | Computer and information systems managers, US 2025: employed; women; median age; median weekly earnings full time | 646; 25.1; 46.4; 2599 | thousand; %; years; USD a week | BLS-CPS39 | 2026-12-11 |
| dba:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of database administrators (uscomp:dba) | 60230 | USD a year | US-ONET-WAGES | 2026-12-27 |
| dba:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of database administrators (uscomp:dba) | 79610 | USD a year | US-ONET-WAGES | 2026-12-27 |
| dba:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of database administrators (uscomp:dba) | 104620 | USD a year | US-ONET-WAGES | 2026-12-27 |
| dba:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of database administrators (uscomp:dba) | 135460 | USD a year | US-ONET-WAGES | 2026-12-27 |
| dba:br-est-0 | Brazil, 0 years: junior level of the occupation administrador de banco de dados on the job board (brpay:administrador-de-banco-de-dados) | 3521--5798 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| dba:br-est-2-3 | Brazil, 2--3 years: pleno level of the occupation administrador de banco de dados on the job board (brpay:administrador-de-banco-de-dados) | 5798--13614 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| dba:br-est-5 | Brazil, 5 years: pleno level of the occupation administrador de banco de dados on the job board (brpay:administrador-de-banco-de-dados) | 5798--13614 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| dba:br-est-10 | Brazil, 10 years: senior level of the occupation administrador de banco de dados on the job board (brpay:administrador-de-banco-de-dados) | 13614--19822 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| dba:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) $\times$ (dba:fr-g-0 mid 46000 / dba:fr-dev-0 mid 46000 = 1.0000), rounded to three significant figures | 392000--862000 | INR a year | MP-FR-TECH | 2026-12-27 |
| dba:sa-est-10 | Estimate (E): dev:sa-est-10 (22800--35400) $\times$ (dba:fr-g-5 mid 67500 / dba:fr-g-dev mid 67500 = 1.0000), rounded to three significant figures | 22800--35400 | SAR a month | MP-FR-TECH | 2026-12-27 |
| dba:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600) $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:sd 135980 = 0.7694), rounded to three significant figures | 2580--3540 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| dba:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000) $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:sd 135980 = 0.7694), rounded to three significant figures | 2810--3850 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| dba:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200) $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:sd 135980 = 0.7694), rounded to three significant figures | 3500--4770 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| dba:es-est-0 | Estimate (E): Spain, 0 years: netadm:es-g-1 (35000--40000), systems administrators, $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:nsa 99130 = 1.0554), rounded to three significant figures | 36900--42200 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| dba:es-est-2-3 | Estimate (E): Spain, 2--3 years: netadm:es-g-1 (35000--40000), systems administrators, $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:nsa 99130 = 1.0554), rounded to three significant figures | 36900--42200 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| dba:es-est-5 | Estimate (E): Spain, 5 years: netadm:es-g-4 (40000--55000), systems administrators, $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:nsa 99130 = 1.0554), rounded to three significant figures | 42200--58000 | EUR a year | US-ONET-WAGES | 2026-12-27 |
| dba:es-est-10 | Estimate (E): Spain, 10 years: netadm:es-g-8 (55000--65000), systems administrators, $\times$ the ratio of the two median wages in the United States (uscomp:dba 104620 / uscomp:nsa 99130 = 1.0554), rounded to three significant figures | 58000--68600 | EUR a year | US-ONET-WAGES | 2026-12-27 |
