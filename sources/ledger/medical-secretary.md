# Ledger: medical secretary (Book 10, half A)

Shared rows: `study-10a-pay.md` (bizapay), `study-10a-routes.md` (bizart), `study-minimum-wage.md`, `study-us-bls-9-14.md`.

## Sources

| key | source | URL |
|---|---|---|
| UK-NCS-MEDSEC | National Careers Service (England), Medical secretary | https://nationalcareers.service.gov.uk/job-profiles/medical-secretary |
| UK-SOC2020 | Office for National Statistics, Standard Occupational Classification 2020, volume 1: descriptions of unit groups (PDF, 27 August 2026) | https://www.ons.gov.uk/file?uri=/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume1structureanddescriptionsofunitgroups/soc2020volume1structureanddescriptionofunitgroups20260827.pdf |
| US-ONET-6013 | O*NET OnLine, 43-6013.00 Medical Secretaries and Administrative Assistants (updated 2026) | https://www.onetonline.org/link/details/43-6013.00 |
| RNCP-40800 | France compétences, RNCP40800, titre professionnel Secrétaire assistant médico-administratif | https://www.francecompetences.fr/recherche/rncp/40800/ |
| TODOFP-DAS | TodoFP (Spain, Ministry of Education), Técnico Superior en Documentación y Administración Sanitarias | https://www.todofp.es/que-estudiar/familias-profesionales/sanidad/documentacion-administracion-sanitarias.html |
| ES-IBSALUT-2026 | Servei de Salut de les Illes Balears (IB-Salut), Tablas retributivas 2026, tables I and II (1 January 2026) | https://ibsalut.es/docs/rrhh/normativa/instrucciones%20y%20circulares/es/Tablas%20retributivas_2026_ESP.pdf |
| BR-PI-SAUDE26 | Collective agreement PI000113/2026, health establishments of the State of Piauí, registered with the Ministry of Labour on 24 June 2026 | https://irp.cdn-website.com/f9ca31d9/files/uploaded/CCT+TRAB+SAUDE+2026+REGISTRADA.pdf |
| SA-KSU-MEDSEC | King Saud University, College of Applied Studies and Community Service, course descriptions of the Medical Secretary Diploma | https://cas.ksu.edu.sa/sites/ascs.ksu.edu.sa/files/attach/wsf_mqrrt_dblwm_lskrtry_ltby.pdf |
| B10-SHARED | Rows of the shared ledgers named in the claim | the URLs are in those ledgers |

## Rows

| id | claim | value | unit | source | accessed |
|---|---|---|---|---|---|
| medisec:fr-job | France, secrétaire assistant médico-administratif: first person the patient deals with; reception in person and by telephone; administrative and financial file of the patient; diaries of the health professionals; medical texts transcribed under a professional's supervision and their terms checked; requests for access to the medical file; contacts with other secretariats and the health insurance | text | text | RNCP-40800 | 2026-12-23 |
| medisec:fr-work | France, the same: professional and medical secrecy, checks of the patient's identity; difficult situations at the desk; long hours seated at a screen, a sustained pace with deadlines; daytime, sometimes shifted hours or a rotation between departments; English for some patients | text | text | RNCP-40800 | 2026-12-23 |
| medisec:fr-exam | France, the same, examination of 4 hours 20 minutes: 3 hours of written case study; 45 minutes with one patient at the desk (10 minutes), one on the telephone (5 minutes) and a diary to update; 20 minutes of technical talk; 15 minutes of final talk | 4; 20; 3; 45; 10; 5; 20; 15 | hours; minutes; hours; minutes; minutes; minutes; minutes; minutes | RNCP-40800 | 2026-12-23 |
| medisec:es-das | Spain, Técnico Superior en Documentación y Administración Sanitarias: 2,000 hours, entered with the Bachillerato, a middle vocational title or an entrance test | 2000 | hours | TODOFP-DAS | 2026-12-23 |
| medisec:es-das-jobs | Spain, the same, ten jobs, among them secretary of health services, coder of health documents, head of the archive of case histories, assistant to biomedical research teams | 10 | jobs | TODOFP-DAS | 2026-12-23 |
| medisec:es-das-plan | Spain, the same: patients admitted and discharged, beds, clinical terms and diseases, extraction of diagnoses, archive, classification and coding, psychosocial care of the patient, administration of health services, English | text | text | TODOFP-DAS | 2026-12-23 |
| medisec:es-ibs | Spain, Balearic health service, 1 January 2026: administrative auxiliaries, subgroup C2, level 15, total a year | 23985.30 | EUR a year | ES-IBSALUT-2026 | 2026-12-23 |
| medisec:es-ibs-admin | Spain, the same: administrative staff, subgroup C1, level 17, total a year | 27983.84 | EUR a year | ES-IBSALUT-2026 | 2026-12-23 |
| medisec:es-ibs-tri | Spain, the same: supplement for three years of service in subgroup C2: 269.28 a year in twelve months and 44.40 in the two extra payments, 313.68 in all | 269.28; 44.40; 313.68 | EUR a year | ES-IBSALUT-2026 | 2026-12-23 |
| medisec:es-est | Spain, medisec:es-ibs with none, one and three supplements of medisec:es-ibs-tri at 0 and 2--3, 5 and 10 years | 23985.30; 24298.98; 24926.34 | EUR a year | ES-IBSALUT-2026 | 2026-12-23 |
| medisec:br-pi | Brazil, Piauí, health establishments, clinics and medical consulting rooms, floors a month in 2026: secretary with secondary school 1,896.54; receptionist 1,896.54; attendant 1,659.47; office auxiliary 2,005.58; administrative auxiliary 2,157.27 | 1896.54; 1896.54; 1659.47; 2005.58; 2157.27 | BRL a month | BR-PI-SAUDE26 | 2026-12-23 |
| medisec:br-week | Brazil, the same: working week | 44 | hours | BR-PI-SAUDE26 | 2026-12-23 |
| medisec:sa-ksu | Saudi Arabia, King Saud University, Medical Secretary Diploma, courses: intensive English in two parts, medical terminology in two parts, medical records, typing and word processing in Arabic and English, computer applications, communication, biostatistics | text | text | SA-KSU-MEDSEC | 2026-12-23 |
| medisec:sa-est | Estimate, Saudi Arabia: grade 5 of the general civil-service scale (scipay:sa-g5), one step of 265 a year, assumed for a holder of the diploma | 5240; 5905; 6565; 7890 | SAR a month | B10-SHARED | 2026-12-23 |
| medisec:uk-tasks | England: questions of patients, staff and consultants; the doctor's diary, consulting rooms, meetings, travel; waiting lists; patient records; samples sent for tests and results recorded; letters, clinical reports, minutes; office budget and invoices | text | text | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-where | England: an office, a doctor's practice, a public or private hospital | text | text | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-routes | England: a college course (medical administration, medical terminology, T Level), an apprenticeship of 1 to 2 years, a move from reception or administration in a health setting with a qualification taken on the side, or direct application with some GCSEs including English; experience in an office expected | 1; 2 | years | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-quals | England: certificates and diplomas in medical administration and medical terminology of two professional bodies (AMSPAR, BSMSA) | text | text | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-next | England: head of a team of secretaries; administration manager, office manager or manager of a doctors' practice; finance or personnel | text | text | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-skills | England: patience and calm in stressful situations, sensitivity and understanding, ability to accept criticism, attention to detail, clear speech | text | text | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-hours | England: 37 to 39 hours a week between 8 am and 6 pm on a rota | 37; 39; 8; 6 | hours; hours; o'clock; o'clock | UK-NCS-MEDSEC | 2026-12-23 |
| medisec:uk-soc | United Kingdom, SOC 4211: letters, appointments, patients' queries, records, transcription of notes and dictation; a diploma in medical secretarial studies takes one year full time or two part time; GCSEs required | 1; 2 | years | UK-SOC2020 | 2026-12-23 |
| medisec:us-tasks | United States: calls; appointments, operations, tests and X-rays booked; insurance and claim forms; case histories taken by interview; laboratory results passed to the staff; dictated diagnoses transcribed; bills; supplies | text | text | US-ONET-6013 | 2026-12-23 |
| medisec:us-titles | United States, titles: clinic office assistant, medical receptionist, unit clerk, ward clerk, physician office specialist | text | text | US-ONET-6013 | 2026-12-23 |
| medisec:us-exact | United States: being exact extremely important 62, very important 30 | 62; 30 | % of workers | US-ONET-6013 | 2026-12-23 |
| medisec:us-angry | United States: unpleasant or angry people every day 43, once a week or more 23; conflicts every day 28 | 43; 23; 28 | % of workers | US-ONET-6013 | 2026-12-23 |
| medisec:us-tel | United States: telephone every day 90; face to face every day 90 | 90; 90 | % of workers | US-ONET-6013 | 2026-12-23 |
| medisec:us-germs | United States: exposed to infection every day 23, once a week or more 29, once a month or more 31 | 23; 29; 31 | % of workers | US-ONET-6013 | 2026-12-23 |
| medisec:us-sit | United States: sitting almost all the time 69, more than half of it 21 | 69; 21 | % of workers | US-ONET-6013 | 2026-12-23 |
| medisec:us-week | United States: 40 hours a week 54, less 39 | 54; 39 | % of workers | US-ONET-6013 | 2026-12-23 |
| medisec:us-edu | United States, asked what the job requires: high school diploma 48; two-year degree 26; certificate after school 20 | 48; 26; 20 | % of answers | US-ONET-6013 | 2026-12-23 |
| medisec:us-n | United States, medical secretaries and administrative assistants, 2025 | 979000 | jobs | US-ONET-6013 | 2026-12-23 |
| medisec:pt-job | Portugal, assistente de consultório: helps the doctor in work that needs no special technical training; receives the patients and gives them instructions; telephone, appointments, files; tidies and sterilises the instruments; takes the payment | text | text | B10-SHARED | 2026-12-23 |
| medisec:pt-est | Portugal, assistente de consultório under bizapay:pt-l9, pt-l8, pt-prom, pt-sen: second class 941; first class after three years 947; at ten years two supplements of 28.80 | 941; 947; 1004.60 | EUR a month | B10-SHARED | 2026-12-23 |
| medisec:fr-est | Estimate, France: secretaries, medical ones included in this group (bizapay:fr-542a), bands at ages 19--22 (lower end raised to the legal minimum, minw:fr-smic), 23--26, 27--30 and 31--34 | 22768.20--23999; 26000--27999; 26000--27999; 28000--29999 | EUR a year | B10-SHARED | 2026-12-23 |
| medisec:id-est | Estimate, Indonesia: the guide of bizapay:id-kk-sec, placed by years or level, nothing below the minimum wage of Jakarta (minw:id-ump, 5,729,876) | 5729876; 5729876--8000000; 5729876--8000000; 8000000--12000000 | IDR a month | B10-SHARED | 2026-12-23 |
| medisec:fr-level | France, title RNCP40800: level of the qualification (baccalauréat) | 4 | level | RNCP-40800 | 2026-12-23 |
| medisec:fr-team | France, the same: works alone, in a team of several professions or between departments, under a health professional or a superior | text | text | RNCP-40800 | 2026-12-23 |
| medisec:es-pct | Spain, medisec:es-est: 24926.34 / 23985.30 = 1.039 | 4 | % | ES-IBSALUT-2026 | 2026-12-23 |
| medisec:fr-tech | France, the same: office software, collaborative tools and the software of the trade every day; follows technical changes; difficult situations at the desk handled within the limits of the secretary's responsibilities | text | text | RNCP-40800 | 2026-12-23 |
