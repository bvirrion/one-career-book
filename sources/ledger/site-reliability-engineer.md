# Ledger --- site reliability engineer (prefix `sre`), Book 7, written 2026-12-12

Ids of other ledgers (devops:, dev:, netadm:, stitdip:, fx:, ppp:) are cited directly in the profile.

## Sources

| key | source | URL |
|---|---|---|
| SRE-ONCALL | Site Reliability Engineering (O'Reilly, 2016; free online edition by Google), chapter 11, Being On-Call | https://sre.google/sre-book/being-on-call/ |
| SRE-INTRO | Site Reliability Engineering (O'Reilly, 2016; free online edition by Google), Introduction | https://sre.google/sre-book/introduction/ |
| SA-NEXTWO | Nextwo (tech staffing firm), Tech Talent Salary Benchmarks: Saudi Arabia vs. Jordan vs. Egypt in 2025, 1 July 2025 (monthly compensation, SAR) | https://nextwo.com/blog/tech-talent-salary-benchmarks-saudi-arabia-mena-2025 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| sre:def | ``SRE is what happens when you ask a software engineer to design an operations team'' | statement | text | SRE-INTRO | 2026-12-12 |
| sre:team | In the first SRE teams, 50--60 % were software engineers hired as such; the other 40--50 % were close to that standard and had skills most software engineers lack | 50-60; 40-50 | % | SRE-INTRO | 2026-12-12 |
| sre:resp | SRE teams are responsible for the availability, latency, performance, efficiency, change management, monitoring, emergency response and capacity planning of their services | list | text | SRE-INTRO | 2026-12-12 |
| sre:budget | Error budget = one minus the availability target: a service 99.99 % available is 0.01 % unavailable | 99.99; 0.01 | % | SRE-INTRO | 2026-12-12 |
| sre:changes | Roughly 70 % of outages are due to changes in a live system | 70 | % | SRE-INTRO | 2026-12-12 |
| sre:origin | The first production team that became SRE was started in 2003, with seven engineers | 2003; 7 | year; engineers | SRE-INTRO | 2026-12-12 |
| sre:skills | The most common extra skills of the non-software-engineer hires: UNIX system internals and networking (layers 1 to 3) | list | text | SRE-INTRO | 2026-12-12 |
| sre:postmortem | A blame-free postmortem culture: faults are exposed and fixed, not hidden | statement | text | SRE-INTRO | 2026-12-12 |
| sre:cap | Time on purely operational work capped at 50 %; at least 50 % on engineering projects; no more than 25 % on call | 50; 50; 25 | % of time | SRE-ONCALL | 2026-12-12 |
| sre:rota | Minimum on-call team: eight engineers at a single site; six at each site of a dual-site team | 8; 6 | engineers | SRE-ONCALL | 2026-12-12 |
| sre:incidents | At most 2 incidents per 12-hour on-call shift; an incident with its root-cause analysis, fix and follow-up takes about 6 hours | 2; 12; 6 | incidents; hours; hours | SRE-ONCALL | 2026-12-12 |
| sre:response | Typical response time when paged: 5 minutes for user-facing or highly time-critical services, 30 minutes for less time-sensitive systems | 5; 30 | minutes | SRE-ONCALL | 2026-12-12 |
| sre:comp | On-call work is paid as time off in lieu or as cash, capped at a proportion of salary | statement | text | SRE-ONCALL | 2026-12-12 |
| sre:sa-g-10 | Senior site reliability engineer, monthly compensation, Saudi Arabia, 2025 (mid-level DevOps engineer 20,000--32,000) | 35000--50000 | SAR a month | SA-NEXTWO | 2026-12-12 |
