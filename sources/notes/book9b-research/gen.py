"""Writes sources/ledger/<slug>.md and data/pay/<slug>.csv of a career of half 9B from specs/<slug>.py.
Run from the repo root: python3 -I sources/notes/book9b-research/gen.py <slug>
A spec defines HEAD (title line), CODES, NOTUSED, SOURCES {key: (text, url)}, ROWS [(id, quantity, value, unit, key)], PAY {cc: helper(...)}."""
import csv, sys, os, re
D = '2026-12-23'
ROOT = '/home/bvirrion/repositories/one-course/one-career-book/'
PTS = ['0', '2-3', '5', '10']
SRC = {
'INSEE-BTS2023': ('INSEE, Base Tous salariés 2023, gross annual pay by PCS-ESE and age, via data/derived/fr_insee_bts2023.csv', 'data/derived/PAY_DATA.md'),
'MP-FR': ('Michael Page (PageGroup France), Étude de rémunérations 2026 (PDF copy hosted on a business school\'s alumni site)', 'https://alumni.monaco.edu/medias/editor/oneshot-images/808599300696f4a8cbfe67.pdf'),
'CBS-86355': ('CBS StatLine 86355, employees\' hourly pay by occupation (BRC 2014), 2025, via data/derived/nl_cbs_86355.csv', 'data/derived/PAY_DATA.md'),
'INE-EES-OCC': ('INE, Encuesta de Estructura Salarial 2022, pay by occupation (CNO-11), via data/derived/es_ine_ees2022_occ.csv', 'data/derived/PAY_DATA.md'),
'ES-MP-2026': ('Michael Page Spain, Estudio de Remuneración 2026 (PDF copy hosted by a graduate school)', 'https://eiposgrados.com/wp-content/uploads/2026/06/Estudio-de-Remuneracion-2026-Michael-Page-Spain.pdf'),
'PT-ADECCO': ('Adecco Portugal, Guia Salarial 2026 (PDF)', 'https://www.adecco.com/pt-pt/-/media/project/adecco/adeccopt/pdfs/guia-salarial-2026-pt.pdf'),
'BR-CATHO': ('Catho, Guia de Profissões, average pay by job title (one page per title)', 'https://www.catho.com.br/profissoes/'),
'BR-SESCON': ('EAA and SESCON-SP, collective agreement of accounting and advisory firms, São Paulo, August 2025 to August 2026 (PDF)', 'https://sescon.org.br/wp-content/uploads/2025/09/CCT-EAA-X-SESCON-VIGENCIA-08.2025-a-08.2026-Assinada-29.09.25.pdf'),
'IN-MP-2025': ('Michael Page India, Salary Guide 2025 (PDF copy hosted by a university\'s careers service)', 'https://static.ie.edu/CMC/Career%20Education/Career%20Website/MARKET%20OVERVIEW/India%20Salary%20guide%202025%20(Michael%20Page).pdf'),
'ID-ANIDAY': ('Aniday, Indonesia salary benchmarks 2026', 'https://aniday.com/en/blog/indonesia-salary-benchmarks-3366'),
'SA-ZENHR': ('ZenHR, Salary Guide KSA 2024--2025', 'https://www.zenhr.com/en/salary-guide-ksa'),
'ONS-ASHE-T14': ('Office for National Statistics, Annual Survey of Hours and Earnings 2025, Table 14, via data/derived/uk_ashe2025r_t14.csv', 'data/derived/PAY_DATA.md'),
}
used, own, cells = [], [], []
def src(k):
    if k not in used: used.append(k)
def row(i, q, v, u, k):
    src(k); own.append((P + ':' + i, q, v, u, k))
def n(x):
    return str(int(x)) if abs(x - round(x)) < 1e-9 else ('%.2f' % x)
def rng(a, b): return n(a) if a == b else n(a) + '--' + n(b)
def cell(cc, i, lo, hi, period, per, year, kind, ids, note, method='', basis='base'):
    cells.append((cc, PTS[i], n(lo), n(hi), period, per, year, kind, basis, ids, note if i == 0 else '', method))
def est(cc, i, lo, hi, period, per, year, base, note, method, formula, unit, key):
    e = f'{cc}-est-{PTS[i]}'
    row(e, f'Estimate, {NAMES[cc]}, {PTS[i].replace("-", " to ")} years: {formula} ({base})', rng(lo, hi), unit, key)
    cell(cc, i, lo, hi, period, per, year, 'E', f'{P}:{e} {base}', note, method)
NAMES = dict(fr='France', nl='Netherlands', es='Spain', pt='Portugal', br='Brazil', id='Indonesia', sa='Saudi Arabia', us='United States', uk='United Kingdom')
NAMES['in'] = 'India'
def rows(f): return list(csv.DictReader(open(ROOT + 'data/derived/' + f)))
def fr_insee(pcs, entry, note, upper='', extra=''):
    t = {int(r['age_band_upper']): r['median_band_label'] for r in rows('fr_insee_bts2023.csv') if r['pcs_ese'] == pcs and r['age_band_upper'].isdigit()}
    title = [r['title'] for r in rows('fr_insee_bts2023.csv') if r['pcs_ese'] == pcs][0]
    def band(l):
        d = [int(x) for x in l.replace('à', '-').replace('euros', '').replace('et plus', '').replace(' ', '').replace('\u202f', '').replace('\xa0', '').split('-')]
        return (d[0], d[-1])
    row('fr-insee', f'France, {title} (PCS {pcs}), full-time jobs held all year, 2023, band of the median gross pay a year: ' + '; '.join(f'ages {k-4}--{k-1} {"--".join(map(str, dict.fromkeys(band(v))))}{" or more" if "plus" in v else ""}' for k, v in sorted(t.items()) if k <= 51), 'see quantity', 'EUR a year', 'INSEE-BTS2023')
    for i, a in enumerate([entry, entry + 2, entry + 5, entry + 10]):
        k = min(x for x in t if x > a); lo, hi = band(t[k])
        est('fr', i, lo, hi, 'year', '', 2023, f'{P}:fr-insee', note, f'PCS {pcs}, ages {k-4}--{k-1}, route entry at {entry}', f'median band of PCS {pcs} at ages {k-4}--{k-1}, work starting at about {entry}{extra}', 'EUR a year', 'INSEE-BTS2023')
def fr_mp(job, b, note):
    row('fr-guide', f'France, Paris region, recruiter\'s guide 2026, {job}, fixed gross pay a year after 0--2 / 2--5 / 5--10 / 10--15 years: ' + ' / '.join(rng(x*1000, y*1000) for x, y in b) + '; other regions up to 20 % less', rng(b[0][0]*1000, b[3][1]*1000), 'EUR a year', 'MP-FR')
    for i, (x, y) in enumerate(b): cell('fr', i, x*1000, y*1000, 'year', '', 2026, 'G', f'{P}:fr-guide', note)
def cbs(code):
    r = [r for r in rows('nl_cbs_86355.csv') if r['title'].startswith(code + ' ') and r['year'] == '2025'][0]
    return r['title'], float(r['hourly_p25']), float(r['hourly_median']), float(r['hourly_p75'])
def nl_cbs(code, note, entry=None):
    """entry: a lower BRC group whose lower quartile and median stand for the first years."""
    t, a, m, b = cbs(code)
    row('nl-cbs', f'Netherlands, {t}, employees, 2025, gross hourly pay: lower quartile / median / upper quartile', f'{a}; {m}; {b}', 'EUR an hour', 'CBS-86355')
    base = f'{P}:nl-cbs'
    if entry:
        t2, a2, m2, b2 = cbs(entry)
        row('nl-cbs2', f'Netherlands, {t2}, employees, 2025, gross hourly pay: lower quartile / median / upper quartile', f'{a2}; {m2}; {b2}', 'EUR an hour', 'CBS-86355')
        v = [(a2, f'lower quartile of group {entry}'), (m2, f'median of group {entry}'), (a, f'lower quartile of group {code}'), (m, f'median of group {code}')]
        base += f' {P}:nl-cbs2'
    else:
        v = [(a, 'lower quartile'), ((a+m)/2, 'half way from the lower quartile to the median'), (m, 'median'), ((m+b)/2, 'half way from the median to the upper quartile')]
    for i, (h, f) in enumerate(v):
        x = round(h * 2080)
        est('nl', i, x, x, 'year', '', 2025, base, note, f, f'{f}, times 2,080 hours', 'EUR a year', 'CBS-86355')
def es_ine(code, note):
    R = {r['statistic']: float(r['eur_gross_annual']) for r in rows('es_ine_ees2022_occ.csv') if r['cno11'] == code}
    q = lambda w: [v for k, v in R.items() if w in k][0]
    p10, p25, med, p75 = q('Percentil 10'), q('Percentil 25'), q('Percentil 50'), q('Percentil 75')
    row('es-ine', f'Spain, INE earnings survey 2022, occupation group {code}, gross pay a year: 10th percentile / lower quartile / median / upper quartile', f'{p10}; {p25}; {med}; {p75}', 'EUR a year', 'INE-EES-OCC')
    v = [(p25, 'lower quartile'), ((p25+med)/2, 'half way from the lower quartile to the median'), (med, 'median'), ((med+p75)/2, 'half way from the median to the upper quartile')]
    for i, (x, f) in enumerate(v): est('es', i, round(x), round(x), 'year', '', 2022, f'{P}:es-ine', note, f, f, 'EUR a year', 'INE-EES-OCC')
def es_mp3(job, sme, big, note, pick='both'):
    """bands 0-5, 6-10, 11+ years, SME and large firm (thousand)."""
    f = lambda b: ' / '.join(rng(x*1000, y*1000) for x, y in b)
    row('es-guide', f'Spain, recruiter\'s guide 2026, {job}, gross pay a year with up to 5 / 6--10 / 11 and more years in the post: small and medium firms {f(sme)}; large firms {f(big)}', rng(sme[0][0]*1000, big[2][1]*1000), 'EUR a year', 'ES-MP-2026')
    b = {'sme': sme, 'big': big, 'both': [(x[0], y[1]) for x, y in zip(sme, big)]}[pick]
    for i, k in enumerate([0, 0, 1, 2]): cell('es', i, b[k][0]*1000, b[k][1]*1000, 'year', '', 2026, 'G', f'{P}:es-guide', note)
def span(cc, job, lo, hi, key, unit, note, qty, per='year', py='', year=2026, m=1):
    """lo, hi: (min, max) pairs or numbers; 0 = min, 2-3 = a quarter up, 5 = half, 10 = max."""
    lo = lo if isinstance(lo, tuple) else (lo, lo); hi = hi if isinstance(hi, tuple) else (hi, hi)
    row(f'{cc}-guide', qty, rng(lo[0]*m, hi[1]*m), unit, key)
    for i, w in enumerate([0, .25, .5, 1]):
        a = (lo[0] + w*(hi[0]-lo[0]))*m; b = (lo[1] + w*(hi[1]-lo[1]))*m
        meth = ['lower end of the band', 'a quarter of the way up the band', 'middle of the band', 'upper end of the band'][i]
        est(cc, i, round(a), round(b), per, py, year, f'{P}:{cc}-guide', note, meth, meth, unit, key)
def pt_adecco(job, lis, por, note):
    q = f'Portugal, recruiter\'s guide 2026, {job}, base pay a year, lowest to highest: Lisbon {rng(lis[0]*1000, lis[1]*1000)}, Porto {rng(por[0]*1000, por[1]*1000)}'
    span('pt', job, (por[0], lis[0]), (por[1], lis[1]), 'PT-ADECCO', 'EUR a year', note, q, m=1000)
def br_catho(items, note, floor=None):
    """items: four (title, average) for the points."""
    seen = dict(items)
    row('br-catho', 'Brazil, job board, average pay a month by job title: ' + '; '.join(f'{t} {v:.2f}' for t, v in seen.items()), '; '.join(f'{v:.2f}' for v in seen.values()), 'BRL a month', 'BR-CATHO')
    for i, (t, v) in enumerate(items): est('br', i, v, v, 'month', 13, 2026, f'{P}:br-catho', note, f'average of the title {t}', f'average of the job title {t}', 'BRL a month', 'BR-CATHO')
def manual(cc, vals, period, per, year, key, unit, base, note):
    """vals: four (low, high, kind, method)."""
    for i, (lo, hi, k, m) in enumerate(vals):
        if k == 'E': est(cc, i, lo, hi, period, per, year, base, note, m, m, unit, key)
        else: cell(cc, i, lo, hi, period, per, year, k, base, note)
def sa_ctrl(note='Average pay of the control staff of one bank, spread over the years with the steps of the civil service.'):
    SOURCES['FP-SA-RAJ'] = ("Al Rajhi Bank, Annual Report 2025, notes to the consolidated financial statements, salaries and employees' related benefits", 'https://www.alrajhibank.com.sa/ir25/financial_statements/notes_to_the_consolidated_financial_statements.html')
    manual('sa', [(14100,14100,'E','civil-service steps applied to the average of control staff: start'),(15560,16290,'E','the same, two to three years'),(17740,17740,'E','the same, five years'),(21400,21400,'E','average pay of staff in control functions of one bank')], 'month', 12, 2025, 'FP-SA-RAJ', 'SAR a month', 'finapay:sa-ctrl', note)
def uk_mm(job, b, note, page="banking-financial-services"):
    """b: three (lo,hi) in thousands: 0-3, 3-5, 5+ years. Kind G, point 0 and 2-3 share the first band."""
    SOURCES.setdefault("MM-UK-"+page[:3].upper(), ("Morgan McKinley (recruiter), 2026 UK permanent salaries, "+page.replace("-"," ")+", London", "https://www.morganmckinley.com/uk/salary-guide/"+page+"/permanent-salaries"))
    MMK="MM-UK-"+page[:3].upper()
    row("uk-mm", f"United Kingdom, London, recruiter guide 2026, {job}: 0--3, 3--5 and 5+ years", "; ".join(f"{int(lo*1000)}--{int(hi*1000)}" for lo,hi in b), "GBP a year", MMK)
    for i,(lo,hi) in enumerate([b[0]]+list(b)):
        cell("uk", i, int(lo*1000), int(hi*1000), "year", "", 2026, "G", f"{P}:uk-mm", note)
def id_aniday(sector, e, md, s, note):
    row('id-guide', f'Indonesia, salary guide 2026, {sector}, pay a month: entry level {e[0]}--{e[1]} million, middle level {md[0]}--{md[1]} million, senior level {s[0]}--{s[1]} million', rng(e[0]*1e6, s[1]*1e6), 'IDR a month', 'ID-ANIDAY')
    mn = 5729876
    v = [(max(e[0]*1e6, mn), max(e[0]*1e6, mn), 'lower end of the entry band, raised to the legal minimum of Jakarta where below it'), (max(e[0]*1e6, mn), e[1]*1e6, 'entry band above the legal minimum of Jakarta'), (md[0]*1e6, (md[0]+md[1])/2*1e6, 'lower half of the middle band'), ((md[0]+md[1])/2*1e6, md[1]*1e6, 'upper half of the middle band')]
    for i, (a, b, f) in enumerate(v): est('id', i, a, b, 'month', 13, 2026, f'{P}:id-guide minw:id-ump', note, f, f, 'IDR a month', 'ID-ANIDAY')
def sa_zen(job, lo, med, hi, note):
    row('sa-guide', f'Saudi Arabia, salary guide 2024--2025, {job}, middle level (3 to 7 years), gross pay a month: lowest / median / highest', f'{lo}; {med}; {hi}', 'SAR a month', 'SA-ZENHR')
    v = [(lo, 'lowest pay of the middle level'), ((lo+med)/2, 'half way from the lowest to the median'), None, (hi, 'highest pay of the middle level')]
    for i, x in enumerate(v):
        if x: est('sa', i, x[0], x[0], 'month', 12, 2025, f'{P}:sa-guide', note, x[1], x[1], 'SAR a month', 'SA-ZENHR')
        else: cell('sa', i, med, med, 'month', 12, 2025, 'G', f'{P}:sa-guide', note)
def fbp(i):
    """values of a row of study-9b-pay.md."""
    for l in open(ROOT + 'sources/ledger/study-9b-pay.md'):
        if l.startswith(f'| finbpay:{i} |'): return [x.strip() for x in l.split('|')[3].split(';')]
    sys.exit('no pay row ' + i)
def id_kk(k, note, five=1):
    """KantorKu by years: 0--2, 3--5 (or 2--5), over 5; five = band used at five years. G; raised to the legal minimum = E."""
    b = [tuple(float(x)*1e6 for x in v.split('-')) for v in fbp('id-kk-'+k)]; mn = 5729876; per = 12
    for i, j in enumerate([0, 1, five, 2]):
        lo, hi = b[j]
        if lo < mn: est('id', i, mn, max(hi, mn), 'month', per, 2026, f'finbpay:id-kk-{k} minw:id-ump', note, 'band of the guide raised to the legal minimum of Jakarta', 'band of the guide raised to the legal minimum of Jakarta', 'IDR a month', 'ID-KK')
        else: cell('id', i, lo, hi, 'month', per, 2026, 'G', f'finbpay:id-kk-{k}', note)
ZEN = {'accountant': (7000, 10000, 16000), 'internal auditor': (9000, 14000, 20000), 'financial analyst': (10000, 15000, 22000), 'finance manager': (18000, 25000, 40000), 'chief financial officer': (35000, 55000, 85000), 'cybersecurity analyst': (12000, 18000, 28000)}
def sa_ref(jobs, pts, note):
    """Titles of the ZenHR guide (middle level, 3 to 7 years) as a base; pts: four (amount, method), or (amount, None) for the guide's own median at five years (G)."""
    q = '; '.join(f'{j}: ' + ' / '.join(f'{x:,}' for x in ZEN[j]) for j in jobs)
    row('sa-guide', f'Saudi Arabia, salary guide 2024--2025, middle level (3 to 7 years), gross pay a month, lowest / median / highest: {q}', '; '.join(str(x) for j in jobs for x in ZEN[j]), 'SAR a month', 'SA-ZENHR')
    for i, (x, m) in enumerate(pts):
        if m: est('sa', i, x, x, 'month', 12, 2025, f'{P}:sa-guide' + (' finacc:sa-hrsd' if 'legal minimum' in m else ''), note, m, m, 'SAR a month', 'SA-ZENHR')
        else: cell('sa', i, x, x, 'month', 12, 2025, 'G', f'{P}:sa-guide', note)
def br_cg(s, note, senior=None):
    """New contracts of October 2026 by occupation, rule bizapay:num-place; senior: occupation whose median stands at ten years."""
    v = [float(x) for x in fbp('br-cg-'+s)][:4]; f = ['lowest tenth of the new contracts', 'lowest quarter', 'median', 'highest quarter']; base = f'finbpay:br-cg-{s} bizapay:num-place'
    if senior: v[3] = float(fbp('br-cg-'+senior)[2]); f[3] = 'median of the senior occupation'; base += f' finbpay:br-cg-{senior}'
    for i, (x, g) in enumerate(zip(v, f)): est('br', i, max(x, 1621), max(x, 1621), 'month', 13, 2026, base, note, g, g, 'BRL a month', 'BR-CAGED')
WAPAY = {}
def wa(c):
    if not WAPAY:
        import re
        for l in open(ROOT + 'sources/ledger/study-9b-wa.md'):
            m = re.match(r'\| finwa:(\S+) \|.*\| (\d+); (\d+) \| USD', l)
            if m: WAPAY[m[1]] = (int(m[2]), int(m[3]))
    return WAPAY[c]
def us_wa(pts, note):
    """four (class, 'A' | 'L' | 'AL'): lowest step, highest step or the whole range of the state class."""
    for i, (c, s) in enumerate(pts):
        a, l = wa(c); lo, hi = dict(A=(a, a), L=(l, l), AL=(a, l))[s]
        cell('us', i, lo, hi, 'year', '', 2025, 'S', f'finwa:{c}', note)
GEM = {'7': '2875 3091 3199 3416 3957', '8': '3246 3484 3603 3841 4437', '9': '3568 3846 3985 4262 4957', '10': '3824 4151 4315 4643 5460', '11': '4520 4869 5043 5391 6251', '12': '5369 5715 5886 6228 7082', '13': '5958 6300 6470 6812 7666'}
RIJK = {'7': '3097.95 3251.84 3333.81 3496.31 3984.50', '8': '3333.81 3496.31 3579.02 3741.48 4457.77', '9': '3579.02 3741.48 3854.80 4132.76 4999.46', '10': '3496.31 3854.80 4132.76 4636.63 5535.40', '11': '4132.76 4636.63 4818.39 5171.91 6275.94', '12': '4818.39 5171.91 5353.68 5769.16 7094.18'}
def nl_scale(tab, scales, ids, note):
    """tab GEM or RIJK; scales: one number or four; ids: rows that place the post in the scale."""
    if isinstance(scales, str): scales = [scales]*4
    for i, s in enumerate(scales):
        v = [float(x) for x in tab[s].split()]; lo, hi = [(v[0], v[0]), (v[1], v[2]), (v[3], v[3]), (v[4], v[4])][i]
        cell('nl', i, lo, hi, 'month', 12, 2026, 'S', ('lawbpay:nl-gem ' if tab is GEM else 'scipay:nl-rijk ') + ids, note)
UNIV = {7: [3202, 3369, 3537, 3706, 4159], 8: [3537, 3873, 4051, 4251, 4673], 9: [3873, 4251, 4422, 4763, 5264]}
def nl_univ(s, ids, note):
    v = UNIV[s]
    for i, (lo, hi) in enumerate([(v[0], v[0]), (v[1], v[2]), (v[3], v[3]), (v[4], v[4])]): cell('nl', i, lo, hi, 'month', 12, 2026, 'S', 'scipay:nl-univ ' + ids, note)
def in_mp(entry, b, qty, note, key='IN-MP-2025', base='', clerk=False):
    """entry: (lo, hi, method) in INR a year, estimate; b: bands 3-5, 5-10, 10-15 years in lakh, kind G. The band for 5-10 years stands at five and at ten years; the 10-15 band is that of heads:
    in the row, not in the table. clerk: 3-5 band at 2-3 and 5 years, lowest amount of the 5-10 band at ten (E)."""
    row('in-guide', 'India, recruiter\'s guide 2025, ' + qty + ', a year after 3--5 / 5--10 / 10--15 years: ' + ' / '.join(rng(x*1e5, y*1e5) for x, y in b), rng(b[0][0]*1e5, b[2][1]*1e5), 'INR a year', 'IN-MP-2025')
    est('in', 0, entry[0], entry[1], 'year', '', 2025, base, note, entry[2], entry[2], 'INR a year', key)
    for i, (x, y) in enumerate([b[0], b[0] if clerk else b[1], b[1]]):
        if clerk and i == 2: est('in', 3, x*1e5, x*1e5, 'year', '', 2025, f'{P}:in-guide', '', 'lowest pay of the band for 5 to 10 years, since its upper part is that of team leaders', 'lowest pay of the band for 5 to 10 years', 'INR a year', 'IN-MP-2025')
        else: cell('in', i+1, x*1e5, y*1e5, 'year', '', 2025, 'G', f'{P}:in-guide', '')
def us(rid, p10, med, note, key='O-NET', p25=None):
    v = [(p10, '10th percentile'), (p10+(med-p10)/4, 'a quarter of the way from the 10th percentile to the median'), ((p10+med)/2, 'half way from the 10th percentile to the median'), (med, 'median')]
    for i, (a, f) in enumerate(v): est('us', i, round(a), round(a), 'year', '', 2025, rid, note, f, f, 'USD a year', key)
def uk_ashe(soc, cols, note):
    r = [r for r in rows('uk_ashe2025r_t14.csv') if r['soc2020'] == soc and r['basis'] == 'full-time'] or [r for r in rows('uk_ashe2025r_t14.csv') if r['soc2020'] == soc and 'full' in r['basis']]
    r = r[0]; L = dict(p10='10th percentile', p20='20th percentile', p25='lower quartile', p30='30th percentile', p40='40th percentile', median='median', p60='60th percentile', p70='70th percentile', p75='upper quartile', p80='80th percentile')
    row('uk-ashe', f'United Kingdom, ASHE 2025, {r["title"]} (SOC {soc}), full-time employees, gross pay a year: ' + '; '.join(f'{L[c]} {float(r[c]):.0f}' for c in ['p10', 'p20', 'p25', 'p30', 'p40', 'median', 'p60', 'p70', 'p75', 'p80'] if r[c].replace('.', '').isdigit()), r['median'], 'GBP a year', 'ONS-ASHE-T14')
    for i, c in enumerate(cols):
        x = round(float(r[c])); f = L[c]
        assert x >= 24780, (c, x)
        est('uk', i, x, x, 'year', '', 2025, f'{P}:uk-ashe', note, f, f, 'GBP a year', 'ONS-ASHE-T14')
def us_bls(rid, note):
    import re
    t = open(ROOT + 'sources/ledger/study-us-bls-9-14.md').read()
    l = [x for x in t.splitlines() if x.startswith(f'| bls:{rid} |')][0]
    med = int(re.search(r'median ([0-9,]+)', l).group(1).replace(',', '')); p10 = int(re.search(r'lowest tenth below ([0-9,]+)', l).group(1).replace(',', ''))
    key = l.split('|')[5].strip()
    s = [x.split('|') for x in t.splitlines() if x.startswith(f'| {key} |')][0]
    SRC[key] = (s[2].strip(), s[3].strip())
    us(f'bls:{rid}', p10, med, note, key)
def fr_age(pcs, entry, note, over=None):
    """INSEE band of the median pay at the age reached (kind O, brief of 2026-12-23); over: {point index: (lo, hi, kind, method, ids)} for points where the band is the open one."""
    R = [r for r in rows('fr_insee_bts2023.csv') if r['pcs_ese'] == pcs and r['age_band_upper'].isdigit()]
    t = {int(r['age_band_upper']): r['median_band_label'] for r in R}
    def band(l):
        d = [int(x) for x in re.sub(r'euros|et plus|[\s\u202f\xa0]', '', l.replace('à', '-')).split('-')]
        return d[0], d[-1]
    row('fr-insee', f'France, {R[0]["title"]} (PCS {pcs}), full-time jobs held all year, 2023, band of the median gross pay a year: ' + '; '.join(f'ages {k-4}--{k-1} {"--".join(map(str, dict.fromkeys(band(v))))}{" or more" if "plus" in v else ""}' for k, v in sorted(t.items()) if k <= 51), 'see quantity', 'EUR a year', 'INSEE-BTS2023')
    for i, a in enumerate([entry, entry + 2, entry + 5, entry + 10]):
        if over and i in over:
            lo, hi, kd, m, ids = over[i]
            if kd == 'E': est('fr', i, lo, hi, 'year', '', 2026, ids, note if i == 0 else '', m, m, 'EUR a year', 'INSEE-BTS2023')
            else: cell('fr', i, lo, hi, 'year', '', 2026, kd, ids, note)
            continue
        k = min(x for x in t if x > a); lo, hi = band(t[k])
        assert 'plus' not in t[k], ('open band', k)
        cell('fr', i, lo, hi, 'year', '', 2023, 'O', f'{P}:fr-insee', note + f' INSEE band at the age reached, first post at about {entry}.' if i == 0 else '')
def vac(cc, note, items):
    """four points from vacancies with stated pay: items = [(key, title/url, id, quantity, lo, hi, 'G' or ('E', method)) ...] (year pay)."""
    vals = []; ids = []
    cur = {'es': 'EUR', 'fr': 'EUR', 'nl': 'EUR', 'pt': 'EUR', 'in': 'INR', 'us': 'USD', 'uk': 'GBP'}[cc]
    for k, src, i, q, lo, hi, kd in items:
        SRC[k] = src
        if i not in ids:
            if q: row(i, q, rng(lo, hi), f'{cur} a year', k)
            ids.append(i)
        vals.append((lo, hi, 'G', '') if kd == 'G' else (lo, hi, 'E', kd[1]))
    manual(cc, vals, 'year', '', 2026, items[-1][0], f'{cur} a year', ' '.join(f'{P}:{i}' for i in ids), note)
def jd(cc, jn):
    """URL of a Michael Page vacancy from fetch/<cc>-list.txt."""
    u = [l.strip() for l in open(ROOT + f'sources/notes/book9b-research/fetch/{cc}-list.txt') if l.strip().endswith(jn)]
    assert u, jn
    return f'https://www.michaelpage.{cc}' + u[0]
def lic(q, cc, jn, title):
    """source of a vacancy: key q."""
    SRC[q] = ('Michael Page (recruiter), vacancy, ' + title, jd(cc, jn))
EXT = {}
SOURCES = {}
slug = sys.argv[1]
ns = dict(globals()); code = open(ROOT + f'sources/notes/book9b-research/specs/{slug}.py').read()
P = [l for l in open(ROOT + 'sources/BOOK9B_PROGRESS.md') if f'| {slug} |' in l][0].split('|')[4].strip(); globals()['P'] = P
exec(compile(code, slug, 'exec'), globals())
SRC.update(SOURCES)
hand = [(P + ':' + r[0], *r[1:]) for r in ROWS]
for r in hand: src(r[4])
allrows = hand + own
import glob as _g
for r in allrows:
    if r[4] not in SRC and not r[4] in EXT:
        for f in sorted(_g.glob(ROOT + 'sources/ledger/study-*.md')):
            for l in open(f):
                if l.startswith(f'| {r[4]} |'):
                    s = l.split('|'); SRC.setdefault(r[4], (s[2].strip(), s[3].strip()))
    if r[4] not in SRC and not r[4] in EXT: sys.exit('no source ' + r[4])
with open(ROOT + f'sources/ledger/{slug}.md', 'w') as f:
    f.write(HEAD.strip() + '\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n')
    for k in used:
        if k in SRC: f.write(f'| {k} | {SRC[k][0]} | {SRC[k][1]} |\n')
        else: f.write(f'| {k} | {EXT[k][0]} | {EXT[k][1]} |\n')
    f.write('\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n')
    for r in allrows: f.write('| ' + ' | '.join(str(x) for x in r) + f' | {D} |\n')
order = ['fr', 'nl', 'es', 'pt', 'br', 'in', 'id', 'sa', 'us', 'uk']
with open(ROOT + f'data/pay/{slug}.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow('cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method'.split(','))
    for c in sorted(cells, key=lambda c: (order.index(c[0]), PTS.index(c[1]))): w.writerow(c)
kinds = {}
for c in cells: kinds[c[7]] = kinds.get(c[7], 0) + 1
print(slug, P, 'own rows', len(allrows), 'cells', len(cells), kinds)
M = (', '.join(dict.fromkeys(i for c in sorted(cells, key=lambda c: (order.index(c[0]), PTS.index(c[1]))) for i in c[9].split())))
open(ROOT + f'sources/notes/book9b-research/specs/{slug}.measure', 'w').write(M)
t = ROOT + f'parts/book9/careers/{slug}.tex'
if os.path.exists(t):
    import re
    s = open(t).read(); s2 = re.sub(r'% MEASURE( ledger:.*)?$|% ledger: @M@.*$', lambda m: '% ledger: ' + M, s, flags=re.M)
    open(t, 'w').write(s2)
