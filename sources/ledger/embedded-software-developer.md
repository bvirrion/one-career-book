# Ledger --- embedded software developer (prefix `embed`), Book 7, written 2026-12-11

Ids of other ledgers (dev:, stitdip:, stcomp:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| FR-TPC-EMB | The Product Crew (recruitment firm), salary study 2026, Embedded Systems Engineer (updated March 2026; 41 respondents) | https://tpc-recrutement.com/ressources/salaires/tech/embedded-systems-engineer |
| PROSP-EE | Prospects (Graduate Futures Institute), job profile Electronics engineer (January 2026) | https://www.prospects.ac.uk/job-profiles/electronics-engineer |
| ES-MP-2026 | Michael Page (recruiter), Estudio de Remuneración 2026, Spain, Tecnología (bands 1--3, 4--7, 8+ years); copy hosted by a training provider | https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf |
| UIMM-SMH-2026 | UIMM, Avenant du 20 février 2026 à la convention collective nationale de la métallurgie du 7 février 2022, salaires minima hiérarchiques 2026 | https://uimm.lafabriquedelavenir.fr/wp-content/uploads/2026/03/Avenant-accord-SMH-2026-a-la-CCN-du-07.02.2022_VA.pdf |
| EMBED-US-HW-PAY | BLS, Computer Hardware Engineers, OOH (Last Modified Date August 27, 2026) | https://www.bls.gov/ooh/architecture-and-engineering/computer-hardware-engineers.htm |
| EMBED-US-ONET-HW-HOURS | O*NET OnLine, Computer Hardware Engineers 17-2061.00 summary/details (Site updated October 6, 2026) | https://www.onetonline.org/link/details/17-2061.00 |
| EMBED-US-ONET-HW-CTX | O*NET, summary (2026) | https://www.onetonline.org/link/summary/17-2061.00 |
| EMBED-US-ONET-SW | O*NET, Software Developers 15-1252.00 summary (2026) | https://www.onetonline.org/link/summary/15-1252.00 |
| EMBED-US-OOH-SW | BLS, Software Developers, QA Analysts and Testers, OOH (Last modified November 30, 2026) | https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm |
| EMBED-US-CPS | BLS, CPS tables 11 and 11b (2025) | https://www.bls.gov/cps/cpsaat11.htm |
| EMBED-US-TELEWORK | BLS, CPS Table 42 (November 2026) | https://www.bls.gov/web/empsit/cpseea42.htm |
| EMBED-US-NEXT-AEM | BLS, Architectural and Engineering Managers, OOH (August 27, 2026) | https://www.bls.gov/ooh/management/architectural-and-engineering-managers.htm |
| EMBED-US-SO-PAY | Stack Overflow, Stack Overflow Developer Survey 2025, Work (2025) | https://survey.stackoverflow.co/2025/work |
| EMBED-US-SO-SHARE | Stack Overflow, Developers (2025) | https://survey.stackoverflow.co/2025/developers |
| EMBED-UK-ST0151 | Skills England (DfE), Embedded electronic systems design and development engineer (degree) | https://skillsengland.education.gov.uk/apprenticeships/st0151-v1-3 |
| EMBED-UK-FASTSTREAM-SE | Cabinet Office, Fast Stream recruitment data 2025 (25 September 2025) | https://www.gov.uk/government/publications/civil-service-fast-stream-recruitment-data-2025/civil-service-fast-stream-recruitment-data-2025-html |
| EMBED-UK-APPR-DIGITAL | DfE, Apprenticeships 2024/25 (27 Nov 2025) | https://explore-education-statistics.service.gov.uk/find-statistics/apprenticeships/2024-25 |
| EMBED-FR-APEC-INDUS | Apec, Apec 111 familles 2025, p. 58 (Décembre 2025) | https://corporate.apec.fr/files/live/sites/corporate/files/Nos%20etudes/PDF/Les%20remunerations%20des%20cadres%20dans%20111%20familles%20de%20metiers%202025.pdf |
| EMBED-IN-NCO | NQR / NIELIT, Qualification file QG-05-EH-02592-2024-V1-NIELIT (30.05.2024) | https://www.nqr.gov.in/qualification/file/QF_Embedded%20System%20Developer%20%28A-Level%20%27Embedded%20System%20Design%E2%80%99%29.pdf |
| EMBED-SA-SAUDIZATION | Ministry of Human Resources and Social Development (HRSD), Saudization of Engineering Professions in the Private Sector by 25% (28 January 2024) | https://hrsd.gov.sa/en/media-center/news/210120241 |
| EMBED-SA-TECH-WOMEN | MCIT, MCIT news (09/07/2025) | https://mcit.gov.sa/en/news/deputy-minister-communications-investing-nation%E2%80%99s-talent-cornerstone-building-thriving-digital |
| EMBED-EU-ICT | Eurostat, ICT specialists in employment (data extracted April 2026) | https://ec.europa.eu/eurostat/statistics-explained/index.php?title=ICT_specialists_in_employment |
| EMBED-FR-NUM-STATUS | Insee, Métiers du numérique, figure 2 (14/10/2025) | https://www.insee.fr/fr/statistiques/8616855 |
| EMBED-NL-COUNT | UWV (CBS data), ICT-beroepen in beeld (27 mei 2025) | https://www.uwv.nl/assets-kai/files/7bb39f40-eed5-4c0f-a869-c417416f0bf4/ICT-beroepen-in-beeld.pdf |
| US-ONET-WAGES | O*NET OnLine, National Wages of May 2025 (as read for `uscomp`) | sources/ledger/study-us-computing.md |
| BR-EMPREGOS | Empregos.com.br (as read for `brpay`) | sources/ledger/study-brazil-pay.md |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| embed:fr-r-all | Embedded systems engineers, France, all levels, 2026: median 48,000, 25th percentile 44,000, 90th percentile 60,000; no variable pay on average; software for embedded and real-time systems in connected objects, robotics, consumer electronics and industry | 48000 | EUR a year | FR-TPC-EMB | 2026-12-11 |
| embed:fr-r-usd | embed:fr-r-all / fx:eur-2025 (0.884969) | 54200 | USD a year | FR-TPC-EMB | 2026-12-11 |
| embed:uk-titles | Electronics engineering roles may have titles such as control and instrumentation engineer or embedded systems engineer; level 6 degree apprenticeship: embedded electronic systems design and development engineer | list | text | PROSP-EE | 2026-12-11 |
| embed:uk-hours | Electronics engineers: 37 to 40 hours a week typical; evening and weekend work in busy periods to meet deadlines; flexible working more common in larger organisations; freelance and contract work for experienced engineers | 37; 40 | hours a week | PROSP-EE | 2026-12-11 |
| embed:uk-subj | Degree subjects: electrical or electronic engineering; aeronautical, communications, computer or software engineering, computer science, mathematics, mechanical engineering, physics; an HND, NVQ level 3 or apprenticeship may lead to a technician role | list | text | PROSP-EE | 2026-12-11 |
| embed:uk-sect | Sectors: electronics and digital technology; aerospace, automotive, energy and manufacturing; telecommunications and networking; utilities; research establishments; the public sector | list | text | PROSP-EE | 2026-12-11 |
| embed:uk-prog | Incorporated (IEng) or chartered (CEng) engineer status can improve prospects and earnings; continuing professional development and a professional body such as the IET; senior chartered engineers take responsibility for projects or teams | list | text | PROSP-EE | 2026-12-11 |
| embed:es-g-1 | C/C++ developer, Spain, 1--3 years (2026) | 28000--38000 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:es-g-4 | C/C++ developer, Spain, 4--7 years (2026) | 38000--60000 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:es-g-8 | C/C++ developer, Spain, 8 years or more (2026) | 60000--75000 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:pt-est-0 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 31200--31200 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:pt-est-2-3 | Estimate (E): dev:pt-r-0 (30714--30714 a year) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 31200--31200 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:pt-est-5 | Estimate (E): dev:pt-r-5 (40035--40035 a year) $\times$ (embed:es-g-4 mid 49000 / dev:es-g-5 mid 50000 = 0.9800), rounded to three significant figures | 39200--39200 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:pt-est-10 | Estimate (E): dev:pt-r-10 (56771--56771 a year) $\times$ (embed:es-g-8 mid 67500 / dev:es-g-10 mid 65000 = 1.0385), rounded to three significant figures | 59000--59000 | EUR a year | ES-MP-2026 | 2026-12-11 |
| embed:in-est-2-3 | Estimate (E): dev:in-g-2 (500000--1100000 a year) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 508000--1120000 | INR a year | ES-MP-2026 | 2026-12-11 |
| embed:in-est-5 | Estimate (E): dev:in-g-5 (1000000--2000000 a year) $\times$ (embed:es-g-4 mid 49000 / dev:es-g-5 mid 50000 = 0.9800), rounded to three significant figures | 980000--1960000 | INR a year | ES-MP-2026 | 2026-12-11 |
| embed:in-est-10 | Estimate (E): dev:in-g-10 (2600000--3500000 a year) $\times$ (embed:es-g-8 mid 67500 / dev:es-g-10 mid 65000 = 1.0385), rounded to three significant figures | 2700000--3630000 | INR a year | ES-MP-2026 | 2026-12-11 |
| embed:id-est-0 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 5080000--8120000 | IDR a month | ES-MP-2026 | 2026-12-11 |
| embed:id-est-2-3 | Estimate (E): dev:id-g-0 (5000000--8000000 a month) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 5080000--8120000 | IDR a month | ES-MP-2026 | 2026-12-11 |
| embed:id-est-5 | Estimate (E): dev:id-g-5 (10000000--18000000 a month) $\times$ (embed:es-g-4 mid 49000 / dev:es-g-5 mid 50000 = 0.9800), rounded to three significant figures | 9800000--17600000 | IDR a month | ES-MP-2026 | 2026-12-11 |
| embed:id-est-10 | Estimate (E): dev:id-g-10 (18000000--35000000 a month) $\times$ (embed:es-g-8 mid 67500 / dev:es-g-10 mid 65000 = 1.0385), rounded to three significant figures | 18700000--36300000 | IDR a month | ES-MP-2026 | 2026-12-11 |
| embed:sa-est-0 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 12200--18300 | SAR a month | ES-MP-2026 | 2026-12-11 |
| embed:sa-est-2-3 | Estimate (E): dev:sa-g-0 (12000--18000 a month) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 12200--18300 | SAR a month | ES-MP-2026 | 2026-12-11 |
| embed:sa-est-5 | Estimate (E): dev:sa-g-5 (18000--28000 a month) $\times$ (embed:es-g-4 mid 49000 / dev:es-g-5 mid 50000 = 0.9800), rounded to three significant figures | 17600--27400 | SAR a month | ES-MP-2026 | 2026-12-11 |
| embed:fr-smh | Metalworking industry agreement, yearly minimum pay 2026, class 12 (group F, engineers and managers), base 35 hours to forfait-jours (+30 %): under 2 years 29,940-38,922; 2 to under 4 years 31,437-40,868; 4 to 6 years 33,952-44,138; after 6 years the class minimum 37,000-48,100 | 29940-38922; 31437-40868; 33952-44138; 37000-48100 | EUR a year | UIMM-SMH-2026 | 2026-12-11 |
| embed:nl-cbs | CBS, employees' hourly pay 2025, 0814 Software- en applicatieontwikkel...: p25 26.9, median 34.6, p75 42.6 an hour (excluding special payments); median x 38 hours x 52 weeks / 12 = 5697 a month | 5697 | EUR a month | CBS-86355 | 2026-12-11 |
| embed:uk-ashe-median | gross annual pay, SOC 2134 Programmers and software development professionals, full-time jobs, median, 2025 | 56770.3 | GBP a year | ONS-ASHE-T14 | 2026-12-11 |
| embed:uk-ashe-age | gross annual pay, SOC 21 Science, research, engineering and technology professionals, full-time, by age, 2025: all ages median 52541.3; ages 22-29 p25 31460.7, median 38796.4; ages 30-39 median 52176.4 | 31460.7; 38796.4; 52176.4 | GBP a year | ONS-ASHE-T20 | 2026-12-11 |
| embed:uk-est | Estimate (E): the occupation's median (embed:uk-ashe-median 56770.3) x the age profile of group 21 (age band / all-ages median 52541.3): ages 22-29 p25 34000, median 41900; ages 30-39 median 56400 (entry at about 22: 22-29 covers 0 to 7 years, 30-39 8 to 17) | 34000; 41900; 56400 | GBP a year | ONS-ASHE-T20 | 2026-12-11 |
| embed:es-ine-27 | gross annual pay, CNO-11 27 Profesionales de las tecnologías de la información, 2022: mean; p25; median; p75; p90 | 45093.97; 32763.0; 41845.95; 54730.64; 67741.25 | EUR a year | INE-EES-OCC | 2026-12-11 |
| embed:es-ine-age2 | mean gross annual pay, CNO-11 major group 2 (technicians and scientific and intellectual professionals), by age, 2022: under 25; 25-34; 35-44; 45-54; 55 and over | 19004.69; 30841.3; 37959.02; 42607.69; 47044.3 | EUR a year | INE-EES-AGE | 2026-12-11 |
| embed:fr-insee | Median band of gross annual pay of full-time jobs held all year, 2023, PCS 388A IT study and development engineers and managers: ages 19-22; 23-26; 27-30; 31-34 and every older band | 30000-34999; 40000-49999; 40000-49999; 50000 or more | EUR a year | INSEE-BTS2023 | 2026-12-11 |
| embed:us-hw-pay | Computer hardware engineers, May 2025: median 161,740; lowest 10 % < 92,940; highest 10 % > 225,330 | 161740; 92940; 225330 | USD a year | EMBED-US-HW-PAY | 2026-12-11 |
| embed:us-hw-jobs | Computer hardware engineers: 76,100 jobs in 2025; largest employers: semiconductor and other electronic component manufacturing 24 %; R&D in physical, engineering and life sciences 18 %; computer systems design 15 %; information 7 %; federal government 6 % | 76100; 24; 18; 15; 7; 6 | jobs; % | EMBED-US-HW-PAY | 2026-12-11 |
| embed:us-hw-indpay | Hardware engineers, median by industry May 2025: R&D 171,820; information 169,030; semiconductor manufacturing 166,150; computer systems design 155,470; federal government 136,990 | values | USD a year | EMBED-US-HW-PAY | 2026-12-11 |
| embed:us-hw-edu | ''Entry-level computer hardware engineers typically need a bachelor's degree in computer engineering or a related field''; ''Some computer hardware engineers can advance to become engineering managers.'' | text | text | EMBED-US-HW-PAY | 2026-12-11 |
| embed:us-onet-hw-hours | Computer hardware engineers (O*NET): typical work week more than 40 hours 76 %; 40 hours 24 % | 76; 24 | % respondents | EMBED-US-ONET-HW-HOURS | 2026-12-11 |
| embed:us-onet-hw-error | Hardware engineers, consequence of error: very serious 14 %; serious 36 %; fairly serious 21 %; not serious 21 % | 14; 36; 21; 21 | % | EMBED-US-ONET-HW-HOURS | 2026-12-11 |
| embed:us-onet-hw-exposure | Hardware engineers: exposed to hazardous conditions yearly 29 %, never 64 %; contaminants yearly 30 %, never 67 %; distracting noise weekly 18 %, never 29 %; standing less than half the time 86 % | 29; 64; 30; 67; 18; 86 | % | EMBED-US-ONET-HW-HOURS | 2026-12-11 |
| embed:us-onet-hw-ctx | Hardware engineers: face-to-face every day 50 %; e-mail every day 93 %; sitting continually 61 %; exact/accurate extremely important 59 %; highly competitive 59 % | 50; 93; 61; 59; 59 | % | EMBED-US-ONET-HW-CTX | 2026-12-11 |
| embed:us-onet-hw-edu | Hardware engineers, education required of new hires: bachelor's 48 %; master's 34 %; some college 7 % | 48; 34; 7 | % | EMBED-US-ONET-HW-CTX | 2026-12-11 |
| embed:us-onet-sw | Software developers (O*NET 15-1252): typical work week 40 hours 90 %; sitting continually 95 %; teamwork extremely important 71 %; education: bachelor's 85 %, master's 5 %, associate's 5 % | 90; 95; 71; 85 | % | EMBED-US-ONET-SW | 2026-12-11 |
| embed:us-ooh-sw | Software developers, May 2025: 1.7 million jobs; median 135,980; lowest 10 % < 82,460; highest 10 % > 214,670; manufacturing 8 % of jobs, median in manufacturing 136,330 | 135980; 82460; 214670; 136330 | USD a year | EMBED-US-OOH-SW | 2026-12-11 |
| embed:us-ooh-sw-embedded | OOH wording on systems software: operating systems that ''control most of the consumer electronics in use today, including those in cell phones and cars'' | text | text | EMBED-US-OOH-SW | 2026-12-11 |
| embed:us-cps | CPS 2025: software developers 2,254 thousand, women 20.3 %, median age 38.6; computer hardware engineers 94 thousand, women 22.5 %, median age 42.2; electrical and electronics engineers 284 thousand, women 10.1 % | 20.3; 38.6; 22.5; 42.2; 10.1 | %; years | EMBED-US-CPS | 2026-12-11 |
| embed:us-telework | November 2026: architecture and engineering occupations 37.0 % teleworked or worked at home (13.1 % all hours); computer and mathematical occupations 63.0 % | 37.0; 13.1; 63.0 | % | EMBED-US-TELEWORK | 2026-12-11 |
| embed:us-next-aem | Next role, architectural and engineering managers: 220,900 jobs (2025); median May 2025 171,270; lowest 10 % < 120,810; highest 10 % > 262,760; 5 years or more experience; ''Working more than 40 hours a week is common'' | 171270; 120810; 262760 | USD a year | EMBED-US-NEXT-AEM | 2026-12-11 |
| embed:us-so-pay | Stack Overflow 2025 (self-reported), ''Developer, embedded applications or devices'': median global 81,210; US 132,500 | 81210; 132500 | USD a year | EMBED-US-SO-PAY | 2026-12-11 |
| embed:us-so-share | Stack Overflow 2025: embedded developers 2.8 % of 43,560 respondents | 2.8 | % | EMBED-US-SO-SHARE | 2026-12-11 |
| embed:uk-st0151 | Embedded electronic systems design and development engineer (degree) apprenticeship ST0151 v1.3, level 6: 36 months (excl. assessment); maximum funding 27,000; requires honours degree in electronics or electrical and electronic engineering; v1.3 earliest start 18 December 2025; first approved 10 June 2016 | 6; 36; 27000 | level; months; GBP | EMBED-UK-ST0151 | 2026-12-11 |
| embed:uk-st0151-spec | ST0151 specialisms: hardware engineer, software engineer, systems engineer; typical entry A-level maths plus another STEM subject | text | text | EMBED-UK-ST0151 | 2026-12-11 |
| embed:uk-faststream-se | Fast Stream 2025, Science and Engineering scheme: 35 vacancies; 5,513 applications (any preference); 3,046 first-preference; 38 recommended; 1.2 % | 35; 3046; 38; 1.2 | as shown | EMBED-UK-FASTSTREAM-SE | 2026-12-11 |
| embed:uk-appr-digital | England 2024/25 Digital route starts 31,410 (context) | 31410 | starts | EMBED-UK-APPR-DIGITAL | 2026-12-11 |
| embed:fr-apec-indus | Cadres in ''Informatique industrielle et technique'' family (lists ingénieur.e informatique embarquée), 2025: median 51 k€; deciles 39--71 k€; 36 % with variable pay, median variable 3,500 € | 51; 39; 71; 36 | k EUR a year; % | EMBED-FR-APEC-INDUS | 2026-12-11 |
| embed:fr-apec-indus-age | Same family, median by age (chart): under 35 = 44 k€ (37--60); 35--45 = 55 k€ (45--72); over 45 = 60 k€ (45--86) | 44; 55; 60 | k EUR a year | EMBED-FR-APEC-INDUS | 2026-12-11 |
| embed:fr-apec-indus-sect | Same family, sectors named in chart: industrie; automobile, aéronautique et autres matériels de transport; mécanique-métallurgie; équipements électriques et électroniques; services; activités informatiques; ingénierie-R&D | list | text | EMBED-FR-APEC-INDUS | 2026-12-11 |
| embed:fr-apec-dev | Comparison, ''Développement informatique'' family 2025: median 50 k€; deciles 38--74 k€; 34 % variable, median 3,000 € | 50; 38; 74 | k EUR a year | EMBED-FR-APEC-INDUS | 2026-12-11 |
| embed:in-nco | India's National Classification of Occupations 2015 has code 2512.0501 ''Embedded Software Engineer''; NIELIT ''Embedded System Developer (A-Level 'Embedded System Design')'' NCrF/NSQF level 5, 780 hours (250 theory, 350 practical, 90 OJT, 90 employability), approved by NSQC 30.05.2024 | 2512.0501; 5; 780 | code; level; hours | EMBED-IN-NCO | 2026-12-11 |
| embed:in-entry | Same file, entry: UG diploma in electronics (no experience), 3-year diploma + 1.5 years, NSQF 4.5 + 1.5 years, or NSQF 4 + 3 years | text | text | EMBED-IN-NCO | 2026-12-11 |
| embed:sa-saudization | Saudization of engineering professions in the private sector at 25 % from 21 July 2024, for establishments with 5 or more workers in engineering professions (the profession list is in a ministry guide; whether embedded/computer engineers are covered is not stated on the page) | 25; 5 | %; workers | EMBED-SA-SAUDIZATION | 2026-12-11 |
| embed:sa-tech-women | Saudi tech sector, women 35 % (7 % in 2018) | 35 | % | EMBED-SA-TECH-WOMEN | 2026-12-11 |
| embed:eu-ict | EU 2025 ICT specialists: women 19.5 %; 68.8 % tertiary-educated | 19.5; 68.8 | % | EMBED-EU-ICT | 2026-12-11 |
| embed:fr-insee-383a | Median band of gross annual pay of full-time jobs held all year, 2023, PCS 383A study, research and development engineers and managers in electricity and electronics: ages 19-22; 23-26; 27-30 and every older band | 35000-39999; 40000-49999; 50000 or more | EUR a year | INSEE-BTS2023 | 2026-12-11 |
| embed:uk-ashe-2124 | gross annual pay, SOC 2020 2124 Electronics engineers, full-time jobs, 2025: jobs (thousand); median; p25 | 16; 52750.5; 44770.9 | thousand; GBP a year | ONS-ASHE-T14 | 2026-12-11 |
| embed:nl-cbs-0713 | employees' gross hourly pay, BRC 0713 Elektrotechnisch ingenieurs (electrical engineers), 2025: p25; median; p75 (33 thousand employees; excluding special payments); median x 38 hours x 52 weeks = 65,999 a year | 26.1; 33.4; 43.9; 65999 | EUR an hour; EUR a year | CBS-86355 | 2026-12-11 |
| embed:nl-cbs-year | embed:nl-cbs median (BRC 0814, 34.6 an hour) as a yearly amount: 34.6 x 38 hours x 52 weeks (special payments excluded) | 68370 | EUR a year | CBS-86355 | 2026-12-11 |
| embed:fr-num-status | Status in digital occupations, France, 2023: private employee 79 %, public employee 10 %, self-employed or company head 11 % (other jobs 61/24/13) | 79; 10; 11 | % | EMBED-FR-NUM-STATUS | 2026-12-11 |
| embed:fr-num-contract | Contracts in digital occupations, France, 2023: CDI or civil servant 79 %, CDD 3 %, other (alternance, internship, temp, none) 7 % (other jobs 73/8/6) | 79; 3; 7 | % | EMBED-FR-NUM-STATUS | 2026-12-11 |
| embed:nl-count | People working in an ICT occupation, Netherlands, Q1 2025 (+164,000 on Q1 2020, +41 %; ICT managers excluded) | 560000 | people | EMBED-NL-COUNT | 2026-12-11 |
| embed:nl-selfemp | Self-employed among people working as ICT workers, Netherlands, 2025 | 15 | % | EMBED-NL-COUNT | 2026-12-11 |
| embed:nl-fulltime | Full-time among ICT workers, Netherlands (all workers: 52 %) | 77 | % | EMBED-NL-COUNT | 2026-12-11 |
| embed:us-est-0 | Estimate (E): United States, 0 years: lowest tenth of the national wages of software developers (uscomp:sd) | 82460 | USD a year | US-ONET-WAGES | 2026-12-27 |
| embed:us-est-2-3 | Estimate (E): United States, 2--3 years: lowest quarter of the national wages of software developers (uscomp:sd) | 105210 | USD a year | US-ONET-WAGES | 2026-12-27 |
| embed:us-est-5 | Estimate (E): United States, 5 years: median of the national wages of software developers (uscomp:sd) | 135980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| embed:us-est-10 | Estimate (E): United States, 10 years: highest quarter of the national wages of software developers (uscomp:sd) | 171980 | USD a year | US-ONET-WAGES | 2026-12-27 |
| embed:br-est-0 | Brazil, 0 years: junior level of the occupation engenheiro de hardware on the job board (brpay:engenheiro-de-hardware) | 5788--8614 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| embed:br-est-2-3 | Brazil, 2--3 years: pleno level of the occupation engenheiro de hardware on the job board (brpay:engenheiro-de-hardware) | 8614--18838 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| embed:br-est-5 | Brazil, 5 years: pleno level of the occupation engenheiro de hardware on the job board (brpay:engenheiro-de-hardware) | 8614--18838 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| embed:br-est-10 | Brazil, 10 years: senior level of the occupation engenheiro de hardware on the job board (brpay:engenheiro-de-hardware) | 18838--28062 | BRL a month | BR-EMPREGOS | 2026-12-27 |
| embed:in-est-0 | Estimate (E): dev:in-est-0 (392000--862000) $\times$ (embed:es-g-1 mid 33000 / dev:es-g-2 mid 32500 = 1.0154), rounded to three significant figures | 398000--875000 | INR a year | ES-MP-2026 | 2026-12-27 |
| embed:sa-est-10 | Estimate (E): dev:sa-est-10 (22800--35400) $\times$ (embed:es-g-8 mid 67500 / dev:es-g-10 mid 65000 = 1.0385), rounded to three significant figures | 23700--36800 | SAR a month | ES-MP-2026 | 2026-12-27 |
| embed:nl-est-0 | Estimate (E): dev:nl-g-0 (3350--4600) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3350--4600 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| embed:nl-est-2-3 | Estimate (E): dev:nl-g-2 (3650--5000) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 3650--5000 | EUR a month | US-ONET-WAGES | 2026-12-27 |
| embed:nl-est-5 | Estimate (E): dev:nl-g-5 (4550--6200) taken unchanged, as the United States counts both in one occupation (uscomp:sd) | 4550--6200 | EUR a month | US-ONET-WAGES | 2026-12-27 |
