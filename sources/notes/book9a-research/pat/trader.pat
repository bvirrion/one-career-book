=slug
trader
=csv
nl,0,3292.21,5437.98,month,12,2024,G,base,trader:nl-jun,"Advertisement of a large bank for a junior dealer, 36 hours; then the agreement of the banks for 40 hours: scale 11, then scale 12, which a bank printed for a trader with ten years.",
nl,2-3,56919.69,58703.49,year,,2026,E,base,finapay:nl-cao trader:nl-est,,scale 11 assumed for the middle years
nl,5,71396.22,71396.22,year,,2026,E,base,finapay:nl-cao trader:nl-est,,scale 11 assumed for the middle years
br,0,2800,2800,month,13,2026,R,base,trader:br-vag,"Career map of a job portal: traders who begin or work in small firms, the median, then experienced ones in large firms.",
br,2-3,3950,3950,month,13,2026,E,base,trader:br-vag trader:br-est,,midway between the value for beginners and the median
br,5,5100,5100,month,13,2026,E,base,trader:br-vag trader:br-est,,the national median stands for this number of years
br,10,8400,8400,month,13,2026,R,base,trader:br-vag,,
in,5,58480,58480,month,12,2026,S,base,finapay:in-po finaprg:in-pogrow,,
in,10,69840,69840,month,12,2026,S,base,finapay:in-po finaprg:in-pogrow,,
us,0,80000,100000,year,,2026,G,base,trader:us-dva,"Advertisements of trading firms and investment managers in 2026: graduates and juniors of one trading firm, then two traders with four to seven years; then the highest quarter of all sales agents for securities.",
us,2-3,80000,120000,year,,2026,G,base,trader:us-dvb,,
us,5,76500,160000,year,,2026,G,base,trader:us-mer trader:us-mio,,
us,10,129950,129950,year,,2025,E,base,finamkt:us-sec trader:us-est,,the highest quarter of the distribution stands for ten years
=drop
trader:br-est, trader:br-med
=src
| TR-NL-RABJ | Banken.nl, vacancy 39157, Rabobank, Junior Dealer Treasury Liquidity Management (July 2024) | https://www.banken.nl/vacatures/39157/rabobank/junior-dealer-treasury-liquidity-management |
| TR-BR-VAG | VAGAS.com.br, Mapa VAGAS de Carreiras, Trader | https://www.vagas.com.br/mapa-de-carreiras/cargos/trader |
| TR-US-DVA | DV Trading, vacancy 2027 Quantitative Trader Graduate, New York | https://job-boards.greenhouse.io/dvtrading/jobs/4719106005 |
| TR-US-DVB | DV Trading, vacancy Junior Trader, Fixed Income, Chicago | https://job-boards.greenhouse.io/dvtrading/jobs/4708586005 |
| TR-US-MIO | MIO Partners, vacancy Execution Trader | https://job-boards.greenhouse.io/miopartners/jobs/5019655008 |
| TR-US-MER | Mercer Advisors, vacancy Senior Trader | https://job-boards.greenhouse.io/merceradvisors/jobs/5501649008 |
=rows
| trader:nl-jun | Netherlands, Rabobank, junior dealer for the bank's own cash, 2024: up to 3,292.21 to 5,437.98 a month, scale 8 or 9 by relevant experience | 3292.21--5437.98 | EUR a month | TR-NL-RABJ |
| trader:br-vag | Brazil, career map of a job portal, trader: 2,800 for those who begin, in small towns or firms; median 5,100; 8,400 for experienced people in large cities or firms | 2800; 5100; 8400 | BRL a month | TR-BR-VAG |
| trader:br-est | Estimate, Brazil: midway between 2,800 and 5,100 after two to three years; the median at five | 3950; 5100 | BRL a month | TR-BR-VAG |
| trader:us-dva | United States, one trading firm, New York, graduate quantitative trader for 2027, degree in a quantitative field: 80,000 to 100,000 a year of base pay | 80000--100000 | USD a year | TR-US-DVA |
| trader:us-dvb | United States, the same firm, near Chicago, junior trader for fixed income: 80,000 to 120,000 a year of base pay; at least six months on a relative-value trading desk | 80000--120000; 6 | USD a year; months | TR-US-DVB |
| trader:us-mio | United States, investment firm for the staff of a consultancy, execution trader: 160,000 a year of base pay; four to six years of experience | 160000; 4--6 | USD a year; years | TR-US-MIO |
| trader:us-mer | United States, adviser for families, senior trader on the trading desk: 76,500 to 90,000 a year; five to seven years of experience | 76500--90000; 5--7 | USD a year; years | TR-US-MER |
=text
The US figures cover all agents for securities. >>> The US rows are single advertisements. The first two come from one trading firm in New York and Chicago, for graduates and for juniors, and do not stand for the whole trade; the third joins an investment manager and an adviser for families, whose offers lie far apart. The last US value covers all agents for securities.
Brazil 33 new contracts of bank technicians, India the officers of a public bank, >>> Brazil the career map of a job portal, India the officers of a public bank who stay in the first grade,
trader:br-est, trader:in-est, >>> trader:br-vag, finaprg:in-pogrow, trader:us-dva, trader:us-dvb, trader:us-mio, trader:us-mer, trader:nl-jun,
