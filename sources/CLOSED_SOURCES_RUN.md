# Closed sources replaced in Books 1 to 8 (27 December 2026)

User (27 December 2026): "for the closed sources, this is indeed an issue, please solve it. For the British starting pay, solve it."
Done in the main session, without subagents.

## What was wrong
Books 1 to 8 (and a few careers of Books 9 to 14 that reuse their ledgers) rested on sites whose robots.txt or terms bar
automated or AI reading: wageindicator, Salary.com, salario.com.br, healthcareers.nhs.uk, hee.nhs.uk, onisep.fr, letudiant.fr,
sepg.pap.hacienda.gob.es, governmentjobs.com, comvest.unicamp.br, levels.fyi, irata.org, khronos.org and about a hundred smaller ones.
About 370 careers were touched (the first estimate given to the user, "about 200", was too low).

## Rules used
- A figure stays only when an open source confirms it; otherwise it is replaced by an open one or the sentence is deleted.
- Order for pay: national statistics, collective agreement or public scale, open job board; a national percentile put on an
  experience point is an estimate (E) with its method in the ledger.
- United States without a public scale: O*NET national wages (10th, 25th, 50th and 75th percentile at 0, 2--3, 5 and 10 years).
- No British cell under 24,780 pounds for a full-time year; nine British starting salaries were raised or re-sourced.
- Kept by the user's earlier decision: the Michael Page and LHH figures (one British row still points to michaelpage.co.uk).

## Shared ledgers made for it
`study-engineer-pay.md` (`engpay`), `study-brazil-pay.md` (`brpay`), `study-building-pay.md` (`buildpay`), `study-us-computing.md` (`uscomp`).

## Facts corrected on the way
Chimney sweeps do have a British level 2 NVQ; Spanish statisticians' supplement of 2026; Unesp figures; Indonesian course lengths;
women in French game studios (7.7 % of technical jobs, not 10.4); IRATA levels need 12 months and 1,000 hours each; dental-therapist
and school-nurse passages; MIT and Unicamp numbers of 2025 and 2027. Book 1's pay boxes of tunnel worker and solar installer.

## Hosts that must not be used (learned here)
venvn.nl, knmg.nl, internisten.nl, wetten.overheid.nl, hu.nl, youngcapital.nl, ggdghorkennisnet.nl, rug.nl, alodokter.com,
enseignementsup-recherche.gouv.fr, comvest.unicamp.br, querobolsa.com.br, irata.org, healthcareers.nhs.uk, hee.nhs.uk,
england.nhs.uk, rcoa, ficm, ahcs, bad.org.uk, thefederation.uk, jrcptb, gmc-uk.org, scts.org, vascularsociety, baoms, recruitment.eil.co.in,
careeronestop.org, nbccindia.in, ordemengenheiros.pt, cbo.mte.gov.br, normas.leg.br, lexml.gov.br, pharmacyregulation.org, beta.nfsu.ac.in,
careerpower.in, theprint.in, psa.gov.in, redopositor.com, brad.ac.uk, beckershospitalreview.com, nurse.org, khronos.org,
community.sap.com, support.sap.com, svyasa.edu.in, mclheightsafety.com, sultanrecruitment.com, freejobalert.com, governmentjobs.com, builtin.com
(terms), hays.es (its PDF guides; the copy at a university counted as closed too).

## Good open sources
onetonline.org, numerando.com.br, empregos.com.br, ocupacoes.com.br, concla.ibge.gov.br, bte.dgcp.mtsss.gov.pt, peraturan.bpk.go.id, kki.go.id,
service-public.gouv.fr, code.travail.gouv.fr, syntec.fr, senat.fr, cre.fr, nationalcareers.service.gov.uk, nhsemployers.org, nhsbsa.nhs.uk,
prospects.ac.uk, careers.nhs.scot, citb.co.uk, uu.nl, ru.nl, lumc.nl, nivel.nl, capaciteitsorgaan.nl, fnv.nl, cnv.nl, boe.es, www.ufmg.br, cdph.ca.gov.

## Checks
`check_ledger`, `check_prose`, `glance_check`, `pay_check` on every book; and a comparison of `number_check` before and after, which
lists the numbers that lost their source: it found eleven sentences that had survived their deleted row. Run that comparison after
any deletion of ledger rows.

## Still open
- robots.txt unreadable, so status unknown: nii.res.in (179 ledgers), bls.gov, ucm.es, cdn.sourceflow.co.uk (company secretary) and a few others.
- Leftover ledger `suspended-ceiling-and-partition-installer.md` belongs to a merged career and prints nothing.

## Closing (27 December 2026)

- **Never start a second build of a book that is still building**: two builds in one folder destroyed the helper files of Books 6 and 12, and
  latexmk then refuses to retry (exit 12 after 0 s). Cure: move `.aux`, `.fdb_latexmk`, `.toc`, `.out`, `.id*` and `.log` out of `build/book<N>/`, build again.
- `check_ledger.py` does not look at `data/pay/`: only `gates.sh all` (through `pay_table.py`) finds a pay row whose ledger entry is gone
  (found one: sterile services technician, UK entry).
- All fourteen books rebuilt 0/0/0, gates exit 0, PDFs copied to `draft/` on 27 December 2026.

## Falling pay and "At a glance" lines (27 December 2026, evening, user's yes)
- **Book 6:** all 75 falls came from naukrigulf.com (self-reported averages, robots.txt unreadable). Its figures are gone. The 72 engineers now
  have the Saudi state scale of engineering jobs (`engpay:sa-eng`), the 4 technicians the general scale, grade 5, the 2 managers an estimate.
  The 78 pay lines name the lowest and highest country, as in Book 7.
- **Book 7:** eleven falls corrected (IT business analyst, IT manager, CTO, three machine-learning careers, mathematician, AI research scientist).
  Three stay, because the source itself reports them and the page says so: scrum master (Portugal), cybersecurity analyst (Portugal), medical
  physicist (Brazil). Also corrected: Brazilian quant pay, monthly figures printed as yearly ones since the afternoon of 27 December.
- **Book 5:** the Indonesian row falls in 54 careers because an internship allowance (3.2 to 6.5 million rupiah a month) is followed by basic pay
  without allowances. Both figures are real; each page now says so, and 53 pay lines print the whole range. The French clinician-scientist's
  research year pays less than the clinical year before it, and the page says so.
- **Book 4:** nothing to correct: `pay_check.py` lists 66 lines there because the writers chose the countries, not because a figure is wrong.
