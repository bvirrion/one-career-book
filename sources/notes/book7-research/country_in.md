# INDIA: pay-source research (Book 7, Maths and Computing), 2026-12-11

Currency INR. Public scales (S) are **basic pay per month** (cells of the 7th CPC pay matrix or the RBI/SEBI scales); Dearness
Allowance (63 % of basic from 1 July 2026), HRA and other allowances come on top (see Section 2). Recruiter guides and
self-reported sites are mostly **lakh per annum (LPA, CTC)**: 1 lakh = 100,000 INR. WageIndicator figures are **monthly and
stated as net**.

Access notes that matter for the writer:
- AmbitionBox refuses automated reading (HTTP 403 to both WebFetch and curl, "Access Denied", Akamai). Every AmbitionBox
  figure below was read from **search-engine result summaries of the AmbitionBox page**, not from the page itself; the
  page date is the one shown in the snippet when there was one. They are marked "R (snippet)". Treat as low confidence;
  several pages have tiny samples or numbers flagged "AmbitionBox estimate".
- PayScale India research pages now return HTTP 410 "Page retired | Payscale" (checked 2026-12-11), so no PayScale figure
  is usable. Glassdoor (403), Naukri blog (403), Business Standard (403), YourStory (403) also refused.
- Pay-scale trajectories (0 / 2-3 / 5 / 10 years) are **computed by me** from the quoted cells and quoted progression
  rules, assuming one increment per completed year and promotion on the first date of eligibility (the fastest normal
  path). Real promotions can be later (DPC/assessment delays); this is said on each line.

## Section 1: Findings

career | point | low | high | currency | period | kind | base or total | year of data | source title | publisher | date shown on page | URL | exact quoted words or table row

### Public scales: the 7th CPC matrix cells used below (quoted in Section 2)
L10: 56100, 57800, 59500, 61300, 63100, 65000, 67000, 69000, 71100, 73200, 75400, 77700 (cells 1-12)
L11: 67700, 69700, 71800, 74000, 76200, 78500, 80900, 83300, 85800, 88400, 91100, 93800
L12: 78800, 81200, 83600, 86100, 88700, 91400, 94100*, 96900, 99800, 102800, 105900, 109100 (*gconnect prints 84100 for
cell 7, an evident typo: 91400 x 1.03 = 94142)
Fixation on promotion (CCS (RP) Rules 2016, rule 13): one increment in the old level, then the equal or next higher cell
in the new level. Increments: 3 % a year, on 1 January or 1 July (rule 10).

### Statistician
statistician | 0 | 56100 | 56100 | INR | month | S | base (basic pay) | 2016 rules / 2026 | Indian Statistical Service Rules, 2016 (as amended 2017), Rule 4 and Schedule II | Ministry of Statistics and Programme Implementation (text via LegitQuest) | not shown | https://www.legitquest.com/act/indian-statistical-service-rules-2016/9694 | Junior Time Scale (JTS) = "Level-10"; 50 % of JTS posts by "an open competitive examination to be held by the Commission" (UPSC). Entry at L10 cell 1 = 56100.
statistician | 2-3 | 59500 | 61300 | INR | month | S | base | 2016 rules | same | same | same | same | Still JTS (promotion needs 4 years): L10 cell 3 (after 2 increments) = 59500, cell 4 (after 3) = 61300. Computed.
statistician | 5 | 69700 | 69700 | INR | month | S | base | 2016 rules | same | same | same | same | Schedule II: JTS to STS (Level-11) for "officers in the Junior Time Scale with four years regular service in the grade", by selection. At year 4: L10 cell 5 63100 +1 increment = 65000 -> L11 next higher cell 67700; year 5: L11 cell 2 = 69700. Computed, assumes promotion on time.
statistician | 10 | 83600 | 83600 | INR | month | S | base | 2016 rules | same | same | same | same | STS to JAG (Level-12): "Officers in the Senior Time Scale with five years regular service in the grade." Year 9: L11 cell 6 78500 +1 = 80900 -> L12 81200; year 10: L12 cell 3 = 83600. (NFSG Level-13 only "on entering the fourteenth year of overall regular service".) Computed; assumes promotions on first eligibility.
statistician | 0 | 78450 | 78450 | INR | month | S | base | 2025 | Direct Recruitment for the Posts of Officers in Grade 'B' (DR) (General/DEPR/DSIM) Cadres - Panel Year 2025 | Reserve Bank of India | application window 10-30 Sep 2025 | https://www.rbi.org.in/Scripts/bs_viewcontent.aspx?Id=4713 | DSIM (Department of Statistics and Information Management) cadre. Scale "₹78450-4050(9)-114900-EB-4050(2)-123000-4650(4)-141600 (16years)"; "initial monthly gross emoluments (without HRA) are ₹1,50,374/- (approximately)".
statistician | 0 | 150374 | 150374 | INR | month | S | total (gross without HRA) | 2025 | same | RBI | same | same | "initial monthly gross emoluments (without HRA) are ₹1,50,374/- (approximately)"
statistician | 2-3 | 86550 | 90600 | INR | month | S | base | 2025 | same | RBI | same | same | Same scale, without promotion: after 2 increments 86550, after 3 = 90600. Computed.
statistician | 5 | 98700 | 98700 | INR | month | S | base | 2025 | same | RBI | same | same | After 5 increments of 4050: 98700. Computed; ignores promotion to Grade C (rules not read).
statistician | 10 | 118950 | 118950 | INR | month | S | base | 2025 | same | RBI | same | same | 9 increments to 114900, then EB, then 4050: 118950 at year 10 if still Grade B. Computed.
statistician | 0 | 29167 | 64362 | INR | month | R | net (stated) | 2026 | Job and Pay - Mathematicians, actuaries and statisticians | WageIndicator (Paycheck India) | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-mathematicians-actuaries-and-statisticians/ | "typically earns between ₹29,167 and ₹64,362 net per month at the start of the job" (ISCO 2120; salary checker lists Mathematician, Statistician, Demographer, Operations research analyst)
statistician | 5 | 54254 | 108693 | INR | month | R | net (as stated for start; not restated) | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹54,254 and ₹1,08,693 per month for a working week of 48 hours."
statistician | 2-3 | 2 | 18 | INR lakh | year | R (snippet) | total (CTC) | ~2025 | Statistician salary | AmbitionBox | not seen | https://ambitionbox.com/profile/statistician-salary | Snippet: "2 years" ₹2 L - ₹14 L; "3 years" ₹2.4 L - ₹18 L (page total 576 salaries; 3-year top exceeds the page's own ₹17.5 L max: unreliable)
statistician | 0 | 1 | 15 | INR lakh | year | R (snippet) | total | ~2025 | same | AmbitionBox | not seen | same | Snippet: fresher ₹1 L - ₹15 L; "Average starting Salary for Statistician in India is around ₹2.0 Lakhs per year"

### Mathematician
mathematician | 0 | 57700 | 57700 | INR | month | S | base | 2018 regs / 2017 matrix | UGC Regulations 2018 (Gazette of India, Part III Sec. 4, 18 July 2018) + 7th CPC pay matrix for teachers | University Grants Commission / Ministry of Education (matrix reproduced) | 18 July 2018 | https://thc.nic.in/Central%20Governmental%20Regulations/UGC%20(Minimum%20Qualifications%20for%20Appointment%20of%20Teachers%20and%20other%20Academic%20Staff%20in%20Universities%20and%20Colleges%20and%20other%20measures%20for%20the%20Maintenacne%20of%20Standards%20in%20Higher%20Education)%20Regulations,%202018.pdf (pp. 80-83, 99-100); matrix: https://indiangovernmentnews.blogspot.com/2017/11/7th-cpc-pay-matrix-for-teachers-and.html | Assistant Professor = Academic Level 10, "Rationalised Entry Pay 57700". Clause 19.1(i): "Five non-compounded advance increments shall be admissible at the entry level of recruitment as Assistant Professor to persons possessing the degrees of Ph.D." (amount not computed).
mathematician | 2-3 | 61200 | 63000 | INR | month | S | base | same | same | same | same | same | Academic L10 cells 3 and 4 = 61,200 and 63,000 (row "3 61,200 ...", "4 63,000 ..."). Computed position.
mathematician | 5 | 71000 | 71000 | INR | month | S | base | same | same | same | same | same | CAS: "Assistant Professors who have completed four years of service and having a Ph.D. degree or five years of service and having a M.Phil. / PG Degree ... or six years of service for those without" move to Level 11. Year 4: L10 cell 5 64,900 +1 = 66,800 -> L11 68,900; year 5: L11 cell 2 = 71,000. Computed (PhD holder; fixation by the rule-13 method is my assumption).
mathematician | 10 | 84100 | 87200 | INR | month | S | base | same | same | same | same | same | "Assistant Professors who has completed five years of service in Academic Level 11/Senior Scale" move to Level 12. Year 9: L11 cell 6 79,900 +1 = 82,300 -> L12 cell 3 (printed 84,100 in the reproduction; 3 % arithmetic gives 84,700); year 10: L12 cell 4 = 87,200. Computed.
mathematician | 0 | 29167 | 64362 | INR | month | R | net | 2026 | Job and Pay - Mathematicians, actuaries and statisticians | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-mathematicians-actuaries-and-statisticians/ | (as for statistician) "between ₹29,167 and ₹64,362 net per month at the start of the job"
mathematician | 5 | 54254 | 108693 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹54,254 and ₹1,08,693 per month"
mathematician | 0-10 | see DRDO | | | | S | | | DRDO Scientist 'B' path (physicist block) also applies to mathematics graduates (DRDO recruits Scientist 'B' in Mathematics). | | | |

### Physicist
physicist | 0 | 56100 | 56100 | INR | month | S | base | 2025 | Defence Research and Development Service (Amendment) Rules, 2025, S.R.O. 34 | Ministry of Defence (Gazette; text reproduced by StaffNews; gazette PDF https://www.staffnews.in/wp-content/uploads/2025/10/Notification-SRO-34-16-09-2025.pdf) | 16 September 2025 | https://www.staffnews.in/?p=163395 | Schedule VII: "Scientist 'B' Level-10 in the pay matrix (Rs. 56100 – 177500)"; "All the posts from Scientist 'B' to Scientist 'H' (Outstanding Scientist) are covered under Merit based Flexible Complementing Scheme."
physicist | 2-3 | 59500 | 67700 | INR | month | S | base | 2025 | same | same | same | same | Schedule VI: residency 3 years with minimum average APAR "85" % for Scientist 'B'. Year 2: L10 cell 3 59,500; year 3, if promoted to Scientist 'C' (Level-11): L10 cell 4 61,300 +1 = 63,100 -> L11 67,700. Computed.
physicist | 5 | 69700 | 71800 | INR | month | S | base | 2025 | same | same | same | same | Fast track (B->C at 3 yrs): L11 cell 3 = 71,800. Slower track (4 yrs as B, "80" % avg): promoted year 4 to 67,700, year 5 69,700. Computed.
physicist | 10 | 83600 | 86100 | INR | month | S | base | 2025 | same | same | same | same | Scientist 'C' to 'D' (Level-12): residency 4 years at "85" % avg (5 years at "80"). Fast track: D at year 7 (L11 cell 5 76,200 +1 = 78,500 -> L12 78,800), year 10 L12 cell 4 = 86,100. Slower (C at 4, D at 9): L12 81,200 at 9, 83,600 at 10. Scientist 'E' (Level-13, from 123,100) not reachable before ~year 11. Computed.
physicist | 0 | 59500 | 61300 | INR | month | S | base | not dated | Careers: Officers (OCES/DGFS) | Bhabha Atomic Research Centre (DAE) | none shown | https://www.barc.gov.in/careers/officers.html | "Appointment in all the units shall be as a Scientific Officer 'C' (SO/C) in the Level 10 - ₹ 56,100 of the 7th Central Pay Commission Pay Matrix ... with OCES TSOs getting two or three increments depending on their performance" (2-3 increments = L10 cell 3-4 = 59,500-61,300, computed).
physicist | 0 | 135000 | 135000 | INR | month | S | total (DA+HRA+TA, Mumbai) | not dated | same | BARC | none shown | same | "Monthly emoluments (with three increments) ... at the time of joining including Dearness Allowance, House Rent Allowance and Transport Allowance at the present Mumbai rate, will be approximately ₹1,35,000."
physicist | 0 | 56100 | 56100 | INR | month | S | base | 2026 | Norms for Recruitment and Career Prospects (RTI suo motu disclosure) | ISRO | none | https://www.isro.gov.in/Norms_recruit_career_prospects.html | Scientist/Engineer-SC: Level 10 (56100-177500); "Can progress up to Distinguished Scientist in Level 16 (205400-224400) through Merit Promotion Scheme, subject to satisfactory performance." (no residency years stated)
physicist | 0 | 20884 | 72517 | INR | month | R | net | 2026 | Job and Pay - Physicists and astronomers | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-physicists-and-astronomers/ | "typically earns between ₹20,884 and ₹72,517 net per month at the start of the job"
physicist | 5 | 40774 | 127625 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹40,774 and ₹1,27,625 per month for a working week of 48 hours."
physicist | 0-10 | see mathematician | | | | S | | | UGC Assistant Professor path (Academic L10 -> L11 at 4 yrs with PhD -> L12 after 5 more) applies to physics lecturers too. | | | |

### Medical physicist
medical physicist | 0 | 56100 | 56100 | INR | month | S | base | 2025 | Recruitment of Medical Physicist posts at AIIMS Bathinda on direct recruitment basis | AIIMS Bathinda | opening date 07 June 2025 | https://aiimsbathinda.edu.in/images/Reqruitment/20250606111628.pdf (p. 1-2) | Table: "Medical Physicist (Radio Therapy) 1 10 UR"; "Medical Physicist (Nuclear Medicine) 2 10" (Pay Level 10 as per 7th CPC). Entry L10 cell 1 = 56,100.
medical physicist | 0 | 56100 | 56100 | INR | month | S | base | 2026 | Pay Level of Various posts | AIIMS Gorakhpur | uploaded April 2026 (URL path) | https://aiimsgorakhpur.edu.in/wp-content/uploads/2026/04/Pay-Level-of-Various-posts.pdf | Row "10 Medical Physicist 10" (Level as per the 7th CPC)
medical physicist | 2-3 | 59500 | 61300 | INR | month | S | base | 2025 | same AIIMS Bathinda + matrix | AIIMS | same | same | No promotion post above Medical Physicist found; L10 cells 3-4. Computed.
medical physicist | 5 | 65000 | 65000 | INR | month | S | base | 2025 | same | AIIMS | same | same | L10 cell 6 = 65,000. Computed.
medical physicist | 10 | 75400 | 78500 | INR | month | S | base | 2016 OM | MACPS under 7th CPC: DoPT OM No. 35034/3/2015-Estt.(D) dated 27 Sep 2016 (Puducherry DPAR copy, OCR) | DoPT | 21.11.2016 (copy) | https://dpar.py.gov.in/CCD/Circulars/MACP_VII_CPC.pdf | "three financial upgradations under the MACPS ... counted from the direct entry grade on completion of 10, 20 and 30 years services respectively or 10 years of continuous service in the same level in Pay Matrix"; "merely placement in the immediate next higher level in the Pay Matrix". Year 10 in L10 cell 11 = 75,400; with MACP: +1 = 77,700 -> L11 78,500. Computed.
medical physicist | 2-3 | 1.8 | 3 | INR lakh | year | R (snippet) | total | ~2025 | Resident Medical Physicist salary | AmbitionBox | not seen | https://www.ambitionbox.com/profile/resident-medical-physicist-salary | Snippet: 1 year ₹1.8 L/yr - ₹3 L/yr, 4 salaries. (1 year: does not map strictly to 2-3; recorded for context.)
medical physicist | 10 | 15.3 | 19.5 | INR lakh | year | R (snippet) | total | ~2025 | Senior Medical Physicist salary | AmbitionBox | not seen | https://ambitionbox.com/profile/senior-medical-physicist-salary | Snippet: estimate at "12 years" ₹15.3 L/yr - ₹19.5 L/yr (12 yrs; AmbitionBox estimate; nearest to 10)
medical physicist | 0 | 20884 | 72517 | INR | month | R | net | 2026 | Physicists and astronomers (ISCO 2111, includes medical physicists) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-physicists-and-astronomers/ | as physicist above
medical physicist | 5 | 40774 | 127625 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | as physicist above

### Quant (no clean India-wide experience data; public proxies labelled)
quant | 0 | 62500 | 62500 | INR | month | S (proxy) | base | 2026 | Pay Scales in SEBI | Securities and Exchange Board of India | "Pay and Allowances for the month September, 2026" | https://www.sebi.gov.in/pay-scales.html | Officer Grade A (Assistant Manager; streams include Research and IT): "62500 - 3600 (4) - 76900 - 4050 (7) - 105250 - EB - 4050 (4) - 121450 - 4650 (1) - 126100 (17 years)". Proxy: SEBI research officer, not a trading quant.
quant | 2-3 | 69700 | 73300 | INR | month | S (proxy) | base | 2026 | same | SEBI | same | same | After 2 / 3 increments of 3600. Computed, no promotion.
quant | 5 | 80950 | 80950 | INR | month | S (proxy) | base | 2026 | same | SEBI | same | same | 4 x 3600 to 76900, then +4050. Computed.
quant | 10 | 101200 | 101200 | INR | month | S (proxy) | base | 2026 | same | SEBI | same | same | 76900 + 6 x 4050. Computed, no promotion to Grade B.
quant | 0 | 5 | 5 | INR lakh | year | R (snippet) | total | ~2025 | Quantitative Researcher salary | AmbitionBox | not seen | https://ambitionbox.com/profile/quantitative-researcher-salary | Snippet: "Average starting Salary for Quantitative Researcher in India is around ₹5.0 Lakhs per year"; page range ₹5.0 L - ₹134.0 L, 282 salaries
quant | 2-3 | 53 | 180 | INR lakh | year | R (snippet) | total | ~2025 | Graviton Research Capital - Quantitative Researcher | AmbitionBox | not seen | https://www.ambitionbox.com/salaries/graviton-research-capital-llp-salaries/quantitative-researcher | Snippet: "1 - 4 years exp." ₹53 Lakhs - ₹1.8 Crore (single HFT firm; band 1-4 contains 2-3)
quant | 2-3 | 16.2 | 30.4 | INR lakh | year | R (snippet) | total | ~2025 | Quantitative Research Associate salary | AmbitionBox | not seen | https://ambitionbox.com/profile/quantitative-research-associate-salary | Snippet: AmbitionBox estimate for "1 - 6 years exp." in BFSI, investments and trading ₹16.2 L/yr - ₹30.4 L/yr (band 1-6 contains 2-3 and 5)
quant | none | 1557325 | 7181056 | INR | year | R | total comp, 25th-75th pct | 2026 | Quantitative Developer Salary (India) | Levels.fyi | "Last Updated: December 11, 2026" | https://www.levels.fyi/t/software-engineer/title/quantitative-developer/locations/india | median ₹31,25,001; 25th ₹15,57,325; 75th ₹71,81,056; "14 salaries" - no years stated

### AI research scientist
AI research scientist | 0 | 8.2 | 8.2 | INR lakh | year | G | total (approx. starting) | FY2025 | Digital Skills & Salary Primer for FY 2025 (as reported) | TeamLease Digital, reported by CXOtoday | 27 Aug 2024 | https://cxotoday.com/media-coverage/gccs-offering-upto-20-higher-salaries-than-it-services-significant-investments-in-ai-ml-cybersecurity-and-data-management-in-fy2025-reveals-teamlease-digitals-latest-report/ | "AI/ML Engineer job functions have an approx. starting salary of INR 8.2 LPA" (in GCCs). Proxy title: AI/ML engineer.
AI research scientist | 10 | 43 | 43 | INR lakh | year | G | total (upper) | FY2025 | same | same | same | same | "can go up to INR 43 LPA at senior levels with 8+ years of experience" (8+ contains 10; it is an upper figure)
AI research scientist | 0 | 3 | 3 | INR lakh | year | R (snippet) | total | ~2025 | Research Scientist salary | AmbitionBox | not seen | https://ambitionbox.com/profile/research-scientist-salary | Snippet: average starting salary "around ₹3.0 Lakhs per year"; page ₹3 L - ₹18 L for ~1-13 years, 8.1k salaries (generic research scientist, mostly pharma/chemistry)
AI research scientist | 0-10 | see physicist | | | | S (proxy) | | | DRDO Scientist 'B' path (CAIR is DRDO's AI lab): 56,100 / 59,500-67,700 / 69,700-71,800 / 83,600-86,100 basic per month. | | | |
AI research scientist | none | 2136172 | 5747603 | INR | year | R | total comp 25th-75th | 2026 | Machine Learning Engineer Salary (India) | Levels.fyi | Dec 11, 2026 | https://www.levels.fyi/t/software-engineer/title/machine-learning-engineer/locations/india | median ₹34,79,502; 162 salaries; no years stated

### Operations research analyst
operations research analyst | 0 | 29167 | 64362 | INR | month | R | net | 2026 | Mathematicians, actuaries and statisticians (salary checker lists "Operations research analyst") | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-mathematicians-actuaries-and-statisticians/ | "between ₹29,167 and ₹64,362 net per month at the start of the job"
operations research analyst | 5 | 54254 | 108693 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹54,254 and ₹1,08,693 per month"
operations research analyst | 0 | 10 | 10 | INR lakh | year | R (snippet) | total | Feb 2025 | Operations Research Scientist salary | AmbitionBox | updated Feb 2025 (snippet) | https://ambitionbox.com/profile/operations-research-scientist-salary | Snippet: range ₹10 L - ₹34.5 L "for less than 1 year of experience to 6 years of experience", 19 salaries; average starting salary "around ₹10.0 Lakhs per year"

### Actuary
actuary | 0 | 4 | 5 | INR lakh | year | G (professional body) | total (annual package) | undated (page © 2022) | Careers FAQs, Q5 "What is the average pay scale for Actuaries in India?" | Institute of Actuaries of India | members list "As on 1st April 2026"; © 2022 | https://actuariesindia.org/careers-faqs | "Actuarial students can expect to start their career with an annual package of anywhere between Rs.4 to 5 lakh."
actuary | none (qualified) | 15 | 20 | INR lakh | year | G | total | undated | same | IAI | same | same | "A newly qualified actuary today does not earn less than Rs. 15 to 20 lakhs." (no years; same FAQ says qualification needs "a minimum work experience requirement of three years in an Actuarial field"); also "salary packets ranging from 8 lacs per annum for beginners to around 40 lacs per annum for those in senior positions"
actuary | 0 | 3 | 14 | INR lakh | year | R (snippet) | total | ~2025 | Actuarial Analyst salary | AmbitionBox | not seen | https://ambitionbox.com/profile/actuarial-analyst-salary | Snippet: fresher ₹3 L/yr - ₹14 L/yr (825 salaries; page range ₹3.3 L - ₹13.3 L)
actuary | 2-3 | 4 | 30.8 | INR lakh | year | R (snippet) | total | ~2025 | Actuarial Consultant salary | AmbitionBox | not seen | https://ambitionbox.com/profile/actuarial-consultant-salary | Snippet: "2 years ₹4.0 Lakhs to ₹16.0 Lakhs per year, 3 years ₹8.0 Lakhs to ₹30.8 Lakhs per year" (related title)
actuary | 0 | 29167 | 64362 | INR | month | R | net | 2026 | Mathematicians, actuaries and statisticians | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-mathematicians-actuaries-and-statisticians/ | as above

### Data analyst
data analyst | 2-3 | 4.2 | 15 | INR lakh | year | R (snippet) | total | Mar 2025 | Data Scientist Analyst salary | AmbitionBox | Mar 2025 (snippet) | https://ambitionbox.com/profile/data-scientist-analyst-salary | Snippet: "2 years" ₹4.2-13.0 L; "3 years" ₹5.4-15.0 L (related title)
data analyst | 0 | 38898 | 131425 | INR | month | R (proxy) | net | 2026 | Statistical, mathematical and related associate professionals (ISCO 3314) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-statistical-mathematical-and-related/ | "between ₹38,898 and ₹1,31,425 net per month at the start of the job" (checker lists "Statistical specialist", "Statistical data manager")
data analyst | 5 | 58320 | 216382 | INR | month | R (proxy) | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹58,320 and ₹2,16,382 per month"
data analyst | 0 | 9.7 | 9.7 | INR lakh | year | G (proxy) | total | FY2025 | Digital Skills & Salary Primer FY2025 (reported) | TeamLease Digital via CXOtoday | 27 Aug 2024 | (CXOtoday URL above) | "a Big Data Developer can command a salary of approx. INR 9.7 LPA at starting levels" (IT products & services; related title)

### Embedded software developer
embedded software developer | 0 | 2.2 | 5.5 | INR lakh | year | R (snippet) | total | ~2025 | Embedded System Software Engineer salary | AmbitionBox | not seen | https://ambitionbox.com/profile/embedded-system-software-engineer-salary | Snippet: fresher ₹2.2 L - ₹5.5 L per year
embedded software developer | 2-3 | 2.1 | 10 | INR lakh | year | R (snippet) | total | ~2025 | Embedded Software Engineer / Embedded System Software Engineer salary | AmbitionBox | not seen | https://ambitionbox.com/profile/embedded-software-engineer-salary | Snippet: "2 years" ₹2.1 L/yr - ₹9.5 L/yr (Embedded Software Engineer); "2 years" ₹3.0 - ₹10.0 L (Embedded System Software Engineer)
embedded software developer | 5 | 4.8 | 22 | INR lakh | year | R (snippet) | total | ~2025 | Senior Embedded Software Engineer salary | AmbitionBox | not seen | https://ambitionbox.com/profile/senior-embedded-software-engineer-salary | Snippet: "₹4.8 Lakhs to ₹22 Lakhs for 3 years of experience to 9 years of experience" (pooled 3-9 band contains 5)
embedded software developer | 0 | 28322 | 91050 | INR | month | R (proxy) | net | 2026 | Electronics engineers (ISCO 2152) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-electronics-engineers/ | "between ₹28,322 and ₹91,050 net per month at the start of the job" (proxy)
embedded software developer | 5 | 51821 | 150470 | INR | month | R (proxy) | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹51,821 and ₹1,50,470 per month"

### Game programmer
game programmer | 0 | 3 | 6 | INR lakh | year | R (press) | total | 2026 | Entry-Level Salaries for Game Developers in India: 2026 Data | Outlook Respawn (Outlook India) | 03 Jun 2026 | https://respawn.outlookindia.com/gaming/gaming-guides/entry-level-salaries-for-game-developers-in-india-2026-data | "Naukri and AmbitionBox corroborate this floor, both placing fresher starting salaries in the INR 3 to INR 6 LPA range"; Glassdoor junior game developer "INR 3.96 LPA" to "INR 6.03 LPA"
game programmer | 2-3 | 8 | 14 | INR lakh | year | R (press, article's own projection) | total | 2026 | same | same | same | same | domestic mid-level at 2-3 years "INR 8 to INR 14 LPA" (unattributed projection: weak)
game programmer | 0 | 1.2 | 1.2 | INR lakh | year | R (snippet) | total | Jul 2025 | Game Programmer salary | AmbitionBox | "Updated: 19 Jul 2025" (snippet) | https://ambitionbox.com/profile/game-programmer-salary | "Average starting Salary for Game Programmer in India is around ₹1.2 Lakhs per year" (232 salaries; conflicts with the 3-6 LPA above)
game programmer | 0 | 36032 | 91051 | INR | month | R (proxy) | net | 2026 | Applications programmers (ISCO 2514) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-applications-programmers/ | "between ₹36,032 and ₹91,051 net per month at the start of the job"
game programmer | 5 | 65277 | 149202 | INR | month | R (proxy) | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹65,277 and ₹1,49,202 per month"

### Database administrator
database administrator | 0 | 37354 | 82188 | INR | month | R | net | 2026 | Database designers and administrators (ISCO 2521) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-database-designers-and-administrators/ | "typically earns between ₹37,354 and ₹82,188 net per month at the start of the job"
database administrator | 5 | 67696 | 137382 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹67,696 and ₹1,37,382 per month for a working week of 48 hours."
database administrator | 2-3 | 2.3 | 10 | INR lakh | year | R (snippet) | total | ~2025 | Database Administrator DBA salary | AmbitionBox | not seen | https://ambitionbox.com/profile/database-administrator-dba-salary | Snippet: "2 years" ~₹2.9-7 L; "3 years" ~₹2.3-10 L (28 salaries)
database administrator | 5 | 3.5 | 15 | INR lakh | year | R (snippet) | total | ~2025 | Database Admin salary | AmbitionBox | not seen | https://ambitionbox.com/profile/database-admin-salary | Snippet: "5 years" ~₹3.5-15 L (1.7k salaries)

### Software tester
software tester | 0 | 37257 | 79676 | INR | month | R | net | 2026 | Software and applications developers and analysts n.e.c. (ISCO 2519; checker lists "IT software tester") | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-software-and-applications-developers-and/ | "between ₹37,257 and ₹79,676 net per month at the start of the job"
software tester | 5 | 65791 | 127766 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹65,791 and ₹1,27,766 per month"
software tester | 2-3 | 1.8 | 8 | INR lakh | year | R (snippet) | total | Aug 2025 | Software Tester Salary in India | AmbitionBox | "Updated 2025", 27.2k salaries (snippet) | https://ambitionbox.com/profile/software-tester-salary | "2 years ₹1.8 Lakhs to ₹6.0 Lakhs per year 3 years ₹2.2 Lakhs to ₹8.0 Lakhs per year"
software tester | 0 | 1 | 5 | INR lakh | year | R (snippet) | total | Aug 2025 | same | AmbitionBox | same | same | "1 year ₹1.0 Lakhs to ₹5.0 Lakhs per year" (1 year; nearest to 0)

### Network and systems administrator
network and systems administrator | 0 | 28107 | 65042 | INR | month | R | net | 2026 | Systems administrators (ISCO 2522) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-systems-administrators/ | "typically earns between ₹28,107 and ₹65,042 net per month at the start of the job"
network and systems administrator | 5 | 50124 | 104964 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹50,124 and ₹1,04,964 per month for a working week of 48 hours."
network and systems administrator | 0 | 33959 | 83328 | INR | month | R | net | 2026 | Computer network professionals (ISCO 2523) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-computer-network-professionals/ | "between ₹33,959 and ₹83,328 net per month at the start of the job"
network and systems administrator | 5 | 61461 | 136790 | INR | month | R | net | 2026 | same | WageIndicator | 2026 | same | "After 5 years of service, this is between ₹61,461 and ₹1,36,790 per month"
network and systems administrator | 2-3 | 1.5 | 6 | INR lakh | year | R (snippet) | total | ~2025 | System Administrator salary | AmbitionBox | not seen | https://ambitionbox.com/profile/system-administrator-salary | Snippet: "2 years" about ₹1.5-6 L (65.6k salaries; "₹1.8 Lakh to ₹9 Lakhs for 1 year of experience to 10 years of experience")
network and systems administrator | 5 | 2.2 | 10 | INR lakh | year | R (snippet) | total | ~2025 | Network Administrator salary | AmbitionBox | not seen | https://ambitionbox.com/profile/network-administrator-salary | Snippet: "₹2.2 L/yr to ₹10 L/yr at 5 years" (₹2.1-9 L at 4 years; 11.7k salaries)
network and systems administrator | 10 | 18.35 | 18.35 | INR lakh | year | G (function level) | total (avg CTC) | 2024-25 | Annual salary trends report 2024-25, "salary trends across functions" | Randstad India | 2024-25 edition | https://info.randstad.in/hubfs/Thought%20leadership%20reports/Annual%20salary%20trends%20report%202024-%2025.pdf (pp. 25-26) | "IT-tech ... a close third in the middle level (average CTC, INR 18.35 lakhs)"; middle level = "Experience of 6-14 years". Whole IT-tech function, not this career.

### IT support technician
IT support technician | 0 | 15707 | 39517 | INR | month | R (proxy) | net | 2026 | Computer network and systems technicians (ISCO 3513; checker lists "IT hardware" technician) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-computer-network-and-systems-technicians/ | "between ₹15,707 and ₹39,517 net per month at the start of the job" (no ISCO 3512 "ICT user support technicians" page found for India)
IT support technician | 0 | 1 | 4 | INR lakh | year | R (snippet) | total | ~2025 | IT Desktop Support Engineer salary | AmbitionBox | not seen | https://ambitionbox.com/profile/it-desktop-support-engineer-salary | Snippet: fresher ~₹1-4 L; "1 year" ~₹1-4.1 L
IT support technician | 2-3 | 1.4 | 4.6 | INR lakh | year | R (snippet) | total | ~2025 | same | AmbitionBox | not seen | same | Snippet: "2 years" ~₹1.4-4.6 L (3-year band not visible)

### Web developer
web developer | 0 | 28570 | 64519 | INR | month | R | net | 2026 | Web and multimedia developers (ISCO 2513) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-web-and-multimedia-developers/ | "between ₹28,570 and ₹64,519 net per month at the start of the job"
web developer | 0 | 0.3 | 6 | INR lakh | year | R (snippet) | total | ~2025 | Junior Web Developer salary | AmbitionBox | not seen | https://ambitionbox.com/profile/junior-web-developer-salary | Snippet: fresher "₹0.3 L/yr - ₹6 L/yr", 833 salaries

### Software developer
software developer | 0 | 44792 | 108235 | INR | month | R | net | 2026 | Software developers (ISCO 2512) | WageIndicator | 2026 | https://wageindicator.org/en-in/work-in-india/role-and-pay/india-software-developers/ | "typically earns between ₹44,792 and ₹1,08,235 net per month at the start of the job"
software developer | 0 (no years stated) | 747667 | 2395192 | INR | year | R | total comp 25th-75th | 2026 | Entry Level Software Engineer Salary in India | Levels.fyi | "Last Updated: December 11, 2026" | https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/india | "The median Entry Level Software Engineer salary in India is ₹14,46,707 (₹14.5 LPA) in total compensation"; "25th / 75th Percentile: ₹7,47,667 / ₹23,95,192"; 2,049 salaries; entry level not defined in years; skewed to large tech firms
software developer | 0 | 2 | 2 | INR lakh | year | R (snippet) | total | ~2025 | Software Developer salary | AmbitionBox | not seen | https://ambitionbox.com/profile/software-developer-salary | Snippet: average starting salary "around ₹2.0 Lakhs per year (₹16.7k per month)"; range ₹2 L - ₹15 L "for less than 1 year of experience to 5 years of experience"

### Function-level reference (all IT careers): Randstad India 2024-25
all IT careers | 0 to 5 (junior 0-5) | 7.85 | 7.85 | INR lakh | year | G (function level) | total (avg CTC) | 2024-25 | Annual salary trends report 2024-25 | Randstad India | 2024-25 | https://info.randstad.in/hubfs/Thought%20leadership%20reports/Annual%20salary%20trends%20report%202024-%2025.pdf (p. 26) | "IT-tech ... comes a close second in the junior level (average CTC, INR 7.85 lakhs)"; junior = "Experience of 0-5 years" (band spans 0, 2-3 and 5: not a strict single-point mapping)
all IT careers | 10 (middle 6-14) | 18.35 | 18.35 | INR lakh | year | G | total | 2024-25 | same | Randstad India | same | same (p. 26) | "a close third in the middle level (average CTC, INR 18.35 lakhs)"; middle = "Experience of 6-14 years"

## Section 2: General scales

### 7th CPC civilian pay matrix (Levels 10-14), cells 1-12
Source: gconnect.in, "Pay Matrix Table - Civilian", https://www.gconnect.in/pay-matrix-table-civilian (reproduction of the CCS
(Revised Pay) Rules 2016 schedule). Range ends from DRDS Schedule VII (SRO 34, 2025).
| Cell | L10 (GP 5400) | L11 (GP 6600) | L12 (GP 7600) | L13 (GP 8700) | L13A (GP 8900) | L14 (GP 10000) |
| 1 | 56100 | 67700 | 78800 | 123100 | 131100 | 144200 |
| 2 | 57800 | 69700 | 81200 | 126800 | 135000* | 148500 |
| 3 | 59500 | 71800 | 83600 | 130600 | 139100 | 153000 |
| 4 | 61300 | 74000 | 86100 | 134500 | 143300 | 157600 |
| 5 | 63100 | 76200 | 88700 | 138500 | 147600 | 162300 |
| 6 | 65000 | 78500 | 91400 | 142700 | 152000 | 167200 |
| 7 | 67000 | 80900 | 94100* | 147000 | 156600 | 172200 |
| 8 | 69000 | 83300 | 96900 | 151400 | 161300 | 177400 |
| 9 | 71100 | 85800 | 99800 | 155900 | 166100 | 182700 |
| 10 | 73200 | 88400 | 102800 | 160600 | 171100 | 188200 |
| 11 | 75400 | 91100 | 105900 | 165400 | 176200 | 193800 |
| 12 | 77700 | 93800 | 109100 | 170400 | 181500 | 199600 |
(*page prints "13500" and "84100": typos, corrected by the 3 % rule.) Ranges: L10 56100-177500; L11 67700-208700; L12
78800-209200; L13 123100-215900; L13A 131100-216600; L14 144200-218200; L15 182200-224100; L16 205400-224400.
gconnect: "The various stages within a level moves upwards at the rate of 3 percent per annum."

### CCS (Revised Pay) Rules, 2016 (MoF notification 25 July 2016), text via TaxGuru
https://taxguru.in/corporate-law/central-civil-services-revised-pay-rules-2016.html
- Rule 10: "There shall be two dates for grant of increment namely, 1st January and 1st July of every year ... Provided that
  an employee shall be entitled to only one annual increment either on 1st January or 1st July depending on the date of his
  appointment, promotion or grant of financial upgradation."
- Rule 13: "(i) One increment shall be given in the Level from which the employee is promoted and he shall be placed at a
  Cell equal to the figure so arrived at in the Level of the post to which promoted and if no such Cell is available in the
  Level to which promoted, he shall be placed at the next higher Cell in that Level."

### MACPS under the 7th CPC (DoPT OM No. 35034/3/2015-Estt.(D), 27 Sep 2016; Puducherry DPAR copy dated 21.11.2016, OCR)
https://dpar.py.gov.in/CCD/Circulars/MACP_VII_CPC.pdf
"There shall be three financial upgradations under the MACPS as per 7th CPC recommendations, counted from the direct entry
grade on completion of 10, 20 and 30 years services respectively or 10 years of continuous service in the same level in Pay
Matrix, whichever is earlier." "The MACPS envisages merely placement in the immediate next higher level in the Pay Matrix".

### Dearness Allowance
DoE OM No. 1/2(i)/2026-E.II(B), 29 October 2026 (text via StaffNews,
https://www.staffnews.in/2026/10/revision-of-rates-of-dearness-allowance-from-01-07-2026.html): "the rates of Dearness
Allowance payable to Central Government employees, shall be enhanced from 60% to 63% of the Basic Pay with effect from 1st
July, 2026". So L10 cell 1 56,100 basic + 63 % DA = 91,443 per month before HRA/TA (my arithmetic).

### Indian Statistical Service Rules, 2016 (as amended 2017)
https://www.legitquest.com/act/indian-statistical-service-rules-2016/9694 (also MoSPI civil lists:
https://mospi.gov.in/sites/default/files/main_menu/iss/ISS_FinalCivilList2025.pdf, not read)
Grades: HAG+ L16 (5 posts); HAG L15 (18); SAG L14 (136); NFSG L13 (30 % of senior duty posts); JAG L12 (176); STS L11 (179);
JTS L10 (250); total 814 incl. reserve. Promotion (Schedule II): JTS->STS four years regular service in JTS (selection);
STS->JAG "Officers in the Senior Time Scale with five years regular service in the grade" (selection); NFSG "on entering the
fourteenth year of overall regular service" (non-selection); JAG->SAG eight years in JAG incl. NFSG, or seventeen years with
four in JAG. JTS recruitment 50 % UPSC exam, 50 % promotion from Subordinate Statistical Service.

### DRDS (DRDO) - SRO 34, 16 Sep 2025, Schedules VI and VII
https://www.staffnews.in/?p=163395 ; gazette PDF https://www.staffnews.in/wp-content/uploads/2025/10/Notification-SRO-34-16-09-2025.pdf
Schedule VI, "Residency in years / Minimum Average Marks (%) in APAR required for Assessment for Promotion", columns
Scientist B, C, D, E, F, G: "3 85 # # # – –"; "4 80 85 85 85 # 90&"; "5 75 80 80 80 85@ 85@"; "6 70 75 75 75 85* 85*";
"7 70 70 70 75 80 80"; "8 or more 70 70 70 75 75 75". "#": Scientist C to F with 90 %+ every year get one year's
relaxation, at most twice in a career.
Schedule VII: B L10; C L11; D L12; E L13; F L13A; G L14; H L15; Distinguished Scientist L16; 7772 posts B-H. Scientist 'B'
age limit cut to "Not exceeding twenty-eight years of age".

### BARC / DAE (OCES, DGFS)
https://www.barc.gov.in/careers/officers.html: SO/C at L10 (56,100) + 2-3 increments (OCES) or 3-4 (DGFS); ~₹1,35,000 per
month at joining with DA, HRA and TA (Mumbai). KSKRA associates absorbed "as Scientific Officer/ Engineer-D with entry level
11", exceptionally "Scientific Officer/ Engineer-E with entry level 12". No residency rule for SO/C -> SO/D found.

### ISRO
https://www.isro.gov.in/Norms_recruit_career_prospects.html: Scientist/Engineer-SC Level 10 (56100-177500); PhD holders "are
considered for the post of Scientist/Engineer-SD in Level 11 on requirement"; progression "through Merit Promotion Scheme"
with no years stated.

### UGC academic pay matrix (teachers, 7th CPC, MHRD order Nov 2017), reproduction
https://indiangovernmentnews.blogspot.com/2017/11/7th-cpc-pay-matrix-for-teachers-and.html
Academic Level 10 / 11 / 12 / 13A / 14 / 15, cells 1-12:
1: 57700 / 68900 / 79800 / 131400 / 144200 / 182200
2: 59,400 / 71,000 / 82,200 / 1,35,300 / 1,48,500 / 1,87,700
3: 61,200 / 73,100 / 84,100 (sic) / 1,39,400 / 1,53,000 / 1,93,300
4: 63,000 / 75,300 / 87,200 / 1,43,600 / 1,57,600 / 1,99,100
5: 64,900 / 77,600 / 89,800 / 1,47,900 / 1,62,300 / 2,05,100
6: 66,800 / 79,900 / 92,500 / 1,52,300 / 1,67,200 / 2,11,300
7: 68,800 / 82,300 / 95,300 / 1,56,900 / 1,72,200 / 2,17,600
8: 70,900 / 84,800 / 98,200 / 1,61,600 / 1,77,400 / 2,24,100
9: 73,000 / 87,300 / 1,01,100 / 1,66,400 / 1,82,100
10: 75,200 / 89,900 / 1,04,100 / 1,71,400 / 1,88,200
11: 77,500 / 92,600 / 1,07,200 / 1,76,500 / 1,93,800
12: 79,800 / 95,400 / 1,10,400 / 1,81,800 / 1,99,600
gconnect (https://www.gconnect.in/7th-pay-commission/7th-pay-commission-pay-university-college-teachers.html): each cell 3 %
above the previous, rounded to the nearest 100; increments on 1 January or 1 July. Assistant Professor L10 (AGP 6000), Senior
Scale L11 (AGP 7000), Selection Grade L12 (AGP 8000); Associate Professor L13A; Professor L14.
UGC Regulations 2018 (Gazette 18 July 2018), CAS: L10->L11 after 4 years (PhD) / 5 (M.Phil or professional PG) / 6 (others);
L11->L12 after "five years of service in Academic Level 11/Senior Scale" with a PhD. Clause 19.1: five non-compounded
advance increments at entry for PhD holders; two for M.Phil or professional PG.
University CAS assessment sheet (Uttarakhand Open University) quoting the same rule:
https://www.uou.ac.in/downloads/ciqa/CAS-Level-10-11.pdf

### AIIMS
AIIMS Bathinda advertisement (opening 07 June 2025), Medical Physicist (Radio Therapy / Nuclear Medicine) Pay Level 10;
AIIMS Gorakhpur "Pay Level of Various posts" (2026): Medical Physicist 10, Administrative Officer 10, Executive Engineer 11.

### RBI Grade B (DR) 2025 (General / DEPR / DSIM)
https://www.rbi.org.in/Scripts/bs_viewcontent.aspx?Id=4713: "₹78450-4050(9)-114900-EB-4050(2)-123000-4650(4)-141600
(16years)"; "initial monthly gross emoluments (without HRA) are ₹1,50,374/- (approximately)"; up to four advance increments
at the Bank's discretion.

### SEBI pay scales (page "Pay and Allowances for the month September, 2026")
https://www.sebi.gov.in/pay-scales.html
Grade A: 62500 - 3600 (4) - 76900 - 4050 (7) - 105250 - EB - 4050 (4) - 121450 - 4650 (1) - 126100 (17 years)
Grade B: 78450 - 4050 (9) - 114900 - EB - 4050 (2) - 123000 - 4650 (4) - 141600 (16 years)
Grade C: 110850 - 4050 (3) - 123000 - 4400 (2) - 131800 - 4650 (4) - 150400 - EB - 4650 (2) - 159700 - 5100 (1) - 164800 (13 years)
Grade D: 153200 - 5100 (2) - 163400 - 5300 (5) - 189900 - 5500 (1) - 195400 (9 years)
Officer Grade A (Assistant Manager) 2025 streams: General, Legal, Information Technology, Research, Official Language,
Engineering (Electrical), Engineering (Civil) (https://www.sebi.gov.in/sebiweb/other/careerdetail.jsp?careerId=391).
Gross emoluments for Grade A are given only by coaching sites (₹1,43,000 to ₹1,84,000 a month, conflicting): not used.

### Randstad India, Annual salary trends report 2024-25 (PDF, read without registration)
Levels: junior "Experience of 0-5 years", middle "6-14 years", senior "15 years and above". By function: IT-tech junior avg
CTC INR 7.85 lakh, middle 18.35 lakh; IT-functional junior 5.85, middle 17.89. By industry: IT junior 5.51, middle 16.49,
senior 32.54.

## Section 3: Searched, nothing usable

- AmbitionBox (all careers): https://www.ambitionbox.com/profile/software-tester-salary and https://ambitionbox.com/... return
  HTTP 403 ("Access Denied", Akamai) to WebFetch and to curl. Figures only through search-engine summaries (marked).
- PayScale India: https://www.payscale.com/research/IN/Job=Software_Tester/Salary and .../Early-Career -> HTTP 410 "Page
  retired | Payscale". All PayScale India pages assumed retired.
- Glassdoor India https://www.glassdoor.co.in/Salaries/software-tester-salary-SRCH_KO0,15.htm -> 403.
- Indeed India https://in.indeed.com/career/software-tester/salaries: fetched (₹10,15,069 per year, 249 salaries, updated
  5 Dec 2026) but no experience breakdown; not used.
- Levels.fyi: no years of experience on any India page; research-scientist India page does not exist.
- TeamLease Digital primer FY2025-26 / FY2026-27 (e.g. "GenAI Developer ₹11.2 LPA at 0-2 years, ₹34.5 LPA at 6-8 years"):
  press pages refused (YourStory 403, Business Standard 403); the report PDF not found ungated. Not used.
- Quess Corp AI talent report (AI/data science engineer "with just eight years of experience ... up to Rs 50 lakh" in
  Bengaluru): Business Standard 403; 8 years does not map to 10 strictly. Not used.
- Naukri blog (data analyst salary): 403. WageIndicator salarycheck / paycheck.in salary checker: 503.
- Randstad 2025-26 report: download page needs a form; not used.
- ICMR OM on Revised FCS (residency B->C 3, C->D 4, D->E 4): image-only PDF, not OCR'd; DRDO's own rules used instead.

Per career x point still empty (no source with stated years found):
- IT support technician | 2-3: only the AmbitionBox snippet (2 years); no guide.
- network and systems administrator | 10: only Randstad function-level (6-14) figure; no career-specific source. AmbitionBox
  shows only a pooled "1 year to 10 years" band (₹1.8-9 L).
- software tester | 10: nothing (AmbitionBox snippets stop at 5 years; WageIndicator has only start and 5 years).
- database administrator | 10: nothing career-specific (SQL DBA Administrator snippet "2 to 8 years" pooled ₹3-10.3 L).
- game programmer | 5: only WageIndicator proxy (applications programmers); | 10: nothing (AmbitionBox Game Programmer page
  pooled "less than 1 year to 6 years"; Senior Game Developer pooled 3-9 years, average start ₹3.6 L).
- data analyst | 0: no clean source (Careers360 quoting AmbitionBox "0 to 6 years Rs. 2 Lakhs - 14.4 Lakhs", pooled; Masai
  quoting AmbitionBox "Associate Data Analysts with 0 to 1 year ₹4.7 to 5.2 lakh" - secondary blogs, not used);
  | 10: nothing. Michael Page India (already known) is the better source for this career.
- embedded software developer | 10: nothing.
- operations research analyst | 2-3 and 10: nothing (CorpReady bands 0-2 / 3-7 / 8+ not a listed publisher, no method).
- actuary: both requested points filled (IAI + snippets); no recruiter guide found with years.
- quant | 2-3, 5, 10 (private sector): only AmbitionBox snippets with pooled bands and single firms; SEBI proxy for public.
- AI research scientist | 2-3, 5 (private): nothing with stated years; public proxy (DRDO) only.
- medical physicist | 2-3 and 5 (private hospitals): only AmbitionBox snippets (Resident 1 year; JIPMER "2 to 5 years"
  ₹3.2-4 L estimate, not recorded as a finding because it is one institution and an estimate). AERB recruitment rules
  for medical physicist / RSO posts not found. AIIMS contractual Medical Physicist "₹75,000 per month" consolidated seen
  only in a search snippet (AIIMS Bhubaneswar notice), not read.
- physicist and mathematician (private sector): no source; India's physicist/mathematician posts are almost all public
  (DRDO, BARC, ISRO, UGC scales above).

## Section 4: Pages with instructions
- https://www.levels.fyi/t/software-engineer/title/quantitative-developer/locations/india (and other Levels.fyi pages:
  text inviting the reader to install a Levels.fyi MCP server with a command; ignored)
- https://www.levels.fyi/t/research-scientist/locations/india (same, suggests a "claude mcp add" command; ignored)
