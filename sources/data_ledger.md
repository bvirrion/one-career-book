# Data ledger --- shared rows

Rows every career cites: purchasing-power conversion and market exchange rates; source keys of the approved pay datasets (2026-12-11). Each career's own rows are in `sources/ledger/<slug>.md`.
Rules: an id is `<prefix>:<what>`; every row names a source key of its own file or of this one, and an access date.

## Sources

| key | source | URL |
|---|---|---|
| WDI-PPP-PRVT | World Bank, World Development Indicators, PA.NUS.PRVT.PP (PPP conversion factor, private consumption, LCU per international \$), WDI CSV of 2026-11-11, downloaded with the user's approval on 2026-11-20 for the economics series and copied, not downloaded again | https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095335/WDI_CSV_2026_11_11.zip |
| WDI-FX | World Bank, World Development Indicators, PA.NUS.FCRF (official exchange rate, LCU per US\$, period average), WDI CSV of 2026-11-11, same approved download, copied | https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095335/WDI_CSV_2026_11_11.zip |
| WDI-HEALTH-EDU | World Bank, World Development Indicators, SH.MED.NUMW.P3 (nurses and midwives per 1,000 people; WHO Global Health Workforce Statistics via the World Bank) and SE.SEC.ENRL.LO.TC.ZS (pupil-teacher ratio, lower secondary; UNESCO Institute for Statistics via the World Bank), WDI CSV of 2026-11-11, same approved download as WDI-PPP-PRVT, copied: latest year per country | https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095335/WDI_CSV_2026_11_11.zip |
| ONS-ASHE-T14 | ONS, Annual Survey of Hours and Earnings 2025 revised, Table 14.7a (gross annual pay by SOC 2020 4-digit occupation: jobs, median, mean, percentiles; all and full-time employee jobs); downloaded with the user's approval on 2026-12-11, derived to `data/derived/uk_ashe2025r_t14.csv`; Open Government Licence v3.0 | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14 |
| ONS-ASHE-T20 | ONS, ASHE 2025 revised, Table 20.7a (gross annual pay of full-time employee jobs by age group and SOC 2020 2-digit); same approval, `data/derived/uk_ashe2025r_t20.csv`; OGL v3.0 | https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/agegroupbyoccupation2digitsocashetable20 |
| INE-EES-OCC | INE, Encuesta Cuatrienal de Estructura Salarial 2022, table 36830 (gross annual pay, mean and percentiles, by CNO-11 group and subgroup); same approval, `data/derived/es_ine_ees2022_occ.csv`; CC BY 4.0, source INE | https://www.ine.es/jaxiT3/Tabla.htm?t=36830 |
| INE-EES-AGE | INE, Encuesta Cuatrienal de Estructura Salarial 2022, table 36865 (mean gross annual pay by CNO-11 major group and age); same approval, `data/derived/es_ine_ees2022_age.csv`; CC BY 4.0 | https://www.ine.es/jaxiT3/Tabla.htm?t=36865 |
| CBS-86355 | CBS StatLine 86355NED, Werknemers; uurloon en beroep (gross hourly pay P25, median, P75 by BRC 2014 occupation, 2013-2025); same approval, `data/derived/nl_cbs_86355.csv`; CC BY 4.0, source CBS | https://www.cbs.nl/nl-nl/cijfers/detail/86355NED |
| INSEE-BTS2023 | INSEE, Base Tous salariés 2023, fichier détail postes (1/12 sample): weighted median band of gross annual pay of full-time jobs held all year, by PCS-ESE 4-position profession and 4-year age band, computed by `tools/derive_pay_data.py`; same approval, `data/derived/fr_insee_bts2023.csv`; Etalab Open Licence 2.0, source INSEE | https://www.insee.fr/fr/statistiques/8730395 |

## Rows

| id | quantity | value | unit | source | accessed |
|---|---|---|---|---|---|
| ppp:br-2019 | PPP conversion factor, private consumption, Brazil, 2019 | 2.33949 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:br-2020 | PPP conversion factor, private consumption, Brazil, 2020 | 2.34392 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:br-2021 | PPP conversion factor, private consumption, Brazil, 2021 | 2.44986 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:br-2022 | PPP conversion factor, private consumption, Brazil, 2022 | 2.47884 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:br-2023 | PPP conversion factor, private consumption, Brazil, 2023 | 2.4902 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:br-2024 | PPP conversion factor, private consumption, Brazil, 2024 | 2.5245 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:br-2025 | PPP conversion factor, private consumption, Brazil, 2025 | 2.58149 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2019 | PPP conversion factor, private consumption, France, 2019 | 0.807398 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2020 | PPP conversion factor, private consumption, France, 2020 | 0.792683 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2021 | PPP conversion factor, private consumption, France, 2021 | 0.792193 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2022 | PPP conversion factor, private consumption, France, 2022 | 0.744307 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2023 | PPP conversion factor, private consumption, France, 2023 | 0.719442 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2024 | PPP conversion factor, private consumption, France, 2024 | 0.716934 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:fr-2025 | PPP conversion factor, private consumption, France, 2025 | 0.732501 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2019 | PPP conversion factor, private consumption, India, 2019 | 19.5281 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2019 | PPP conversion factor, private consumption, Indonesia, 2019 | 5391.8 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2020 | PPP conversion factor, private consumption, India, 2020 | 19.7747 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2020 | PPP conversion factor, private consumption, Indonesia, 2020 | 5386.43 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2021 | PPP conversion factor, private consumption, India, 2021 | 19.4689 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2021 | PPP conversion factor, private consumption, Indonesia, 2021 | 5353.56 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2022 | PPP conversion factor, private consumption, India, 2022 | 19.2339 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2022 | PPP conversion factor, private consumption, Indonesia, 2022 | 5165.53 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2023 | PPP conversion factor, private consumption, India, 2023 | 19.5171 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2023 | PPP conversion factor, private consumption, Indonesia, 2023 | 5143.35 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2024 | PPP conversion factor, private consumption, India, 2024 | 19.8969 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2024 | PPP conversion factor, private consumption, Indonesia, 2024 | 5104.98 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:in-2025 | PPP conversion factor, private consumption, India, 2025 | 19.8389 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:id-2025 | PPP conversion factor, private consumption, Indonesia, 2025 | 5065.97 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2019 | PPP conversion factor, private consumption, Netherlands, 2019 | 0.833348 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2020 | PPP conversion factor, private consumption, Netherlands, 2020 | 0.815172 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2021 | PPP conversion factor, private consumption, Netherlands, 2021 | 0.800102 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2022 | PPP conversion factor, private consumption, Netherlands, 2022 | 0.757656 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2023 | PPP conversion factor, private consumption, Netherlands, 2023 | 0.744821 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2024 | PPP conversion factor, private consumption, Netherlands, 2024 | 0.74195 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:nl-2025 | PPP conversion factor, private consumption, Netherlands, 2025 | 0.767344 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2019 | PPP conversion factor, private consumption, Portugal, 2019 | 0.625394 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2020 | PPP conversion factor, private consumption, Portugal, 2020 | 0.633488 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2021 | PPP conversion factor, private consumption, Portugal, 2021 | 0.61248 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2022 | PPP conversion factor, private consumption, Portugal, 2022 | 0.578821 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2023 | PPP conversion factor, private consumption, Portugal, 2023 | 0.555035 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2024 | PPP conversion factor, private consumption, Portugal, 2024 | 0.558749 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:pt-2025 | PPP conversion factor, private consumption, Portugal, 2025 | 0.574713 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2019 | PPP conversion factor, private consumption, Saudi Arabia, 2019 | 1.88282 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2020 | PPP conversion factor, private consumption, Saudi Arabia, 2020 | 2.09173 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2021 | PPP conversion factor, private consumption, Saudi Arabia, 2021 | 2.04365 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2022 | PPP conversion factor, private consumption, Saudi Arabia, 2022 | 1.94036 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2023 | PPP conversion factor, private consumption, Saudi Arabia, 2023 | 1.90975 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2024 | PPP conversion factor, private consumption, Saudi Arabia, 2024 | 1.88288 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:sa-2025 | PPP conversion factor, private consumption, Saudi Arabia, 2025 | 1.87073 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2019 | PPP conversion factor, private consumption, Spain, 2019 | 0.682967 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2020 | PPP conversion factor, private consumption, Spain, 2020 | 0.686508 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2021 | PPP conversion factor, private consumption, Spain, 2021 | 0.654523 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2022 | PPP conversion factor, private consumption, Spain, 2022 | 0.622535 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2023 | PPP conversion factor, private consumption, Spain, 2023 | 0.581533 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2024 | PPP conversion factor, private consumption, Spain, 2024 | 0.588481 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:es-2025 | PPP conversion factor, private consumption, Spain, 2025 | 0.607856 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2019 | PPP conversion factor, private consumption, United Kingdom, 2019 | 0.755514 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2019 | PPP conversion factor, private consumption, United States, 2019 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2020 | PPP conversion factor, private consumption, United Kingdom, 2020 | 0.751277 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2020 | PPP conversion factor, private consumption, United States, 2020 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2021 | PPP conversion factor, private consumption, United Kingdom, 2021 | 0.735537 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2021 | PPP conversion factor, private consumption, United States, 2021 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2022 | PPP conversion factor, private consumption, United Kingdom, 2022 | 0.695483 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2022 | PPP conversion factor, private consumption, United States, 2022 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2023 | PPP conversion factor, private consumption, United Kingdom, 2023 | 0.673649 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2023 | PPP conversion factor, private consumption, United States, 2023 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2024 | PPP conversion factor, private consumption, United Kingdom, 2024 | 0.682739 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2024 | PPP conversion factor, private consumption, United States, 2024 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:uk-2025 | PPP conversion factor, private consumption, United Kingdom, 2025 | 0.701529 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| ppp:us-2025 | PPP conversion factor, private consumption, United States, 2025 | 1 | local currency per international $ | WDI-PPP-PRVT | 2026-11-20 |
| fx:br-2019 | official exchange rate, period average, Brazil, 2019 | 3.94447 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:br-2020 | official exchange rate, period average, Brazil, 2020 | 5.15518 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:br-2021 | official exchange rate, period average, Brazil, 2021 | 5.3944 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:br-2022 | official exchange rate, period average, Brazil, 2022 | 5.16397 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:br-2023 | official exchange rate, period average, Brazil, 2023 | 4.99438 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:br-2024 | official exchange rate, period average, Brazil, 2024 | 5.38893 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:br-2025 | official exchange rate, period average, Brazil, 2025 | 5.58729 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2019 | official exchange rate, period average, France, 2019 | 0.893276 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2020 | official exchange rate, period average, France, 2020 | 0.875506 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2021 | official exchange rate, period average, France, 2021 | 0.845494 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2022 | official exchange rate, period average, France, 2022 | 0.949624 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2023 | official exchange rate, period average, France, 2023 | 0.92484 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2024 | official exchange rate, period average, France, 2024 | 0.92389 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:fr-2025 | official exchange rate, period average, France, 2025 | 0.884969 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2019 | official exchange rate, period average, India, 2019 | 70.4203 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2019 | official exchange rate, period average, Indonesia, 2019 | 14147.7 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2020 | official exchange rate, period average, India, 2020 | 74.0996 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2020 | official exchange rate, period average, Indonesia, 2020 | 14582.2 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2021 | official exchange rate, period average, India, 2021 | 73.918 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2021 | official exchange rate, period average, Indonesia, 2021 | 14308.1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2022 | official exchange rate, period average, India, 2022 | 78.6045 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2022 | official exchange rate, period average, Indonesia, 2022 | 14849.9 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2023 | official exchange rate, period average, India, 2023 | 82.5993 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2023 | official exchange rate, period average, Indonesia, 2023 | 15236.9 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2024 | official exchange rate, period average, India, 2024 | 83.6693 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2024 | official exchange rate, period average, Indonesia, 2024 | 15855.4 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:in-2025 | official exchange rate, period average, India, 2025 | 87.1584 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:id-2025 | official exchange rate, period average, Indonesia, 2025 | 16477.9 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2019 | official exchange rate, period average, Netherlands, 2019 | 0.893276 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2020 | official exchange rate, period average, Netherlands, 2020 | 0.875506 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2021 | official exchange rate, period average, Netherlands, 2021 | 0.845494 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2022 | official exchange rate, period average, Netherlands, 2022 | 0.949624 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2023 | official exchange rate, period average, Netherlands, 2023 | 0.92484 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2024 | official exchange rate, period average, Netherlands, 2024 | 0.92389 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:nl-2025 | official exchange rate, period average, Netherlands, 2025 | 0.884969 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2019 | official exchange rate, period average, Portugal, 2019 | 0.893276 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2020 | official exchange rate, period average, Portugal, 2020 | 0.875506 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2021 | official exchange rate, period average, Portugal, 2021 | 0.845494 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2022 | official exchange rate, period average, Portugal, 2022 | 0.949624 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2023 | official exchange rate, period average, Portugal, 2023 | 0.92484 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2024 | official exchange rate, period average, Portugal, 2024 | 0.92389 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:pt-2025 | official exchange rate, period average, Portugal, 2025 | 0.884969 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2019 | official exchange rate, period average, Saudi Arabia, 2019 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2020 | official exchange rate, period average, Saudi Arabia, 2020 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2021 | official exchange rate, period average, Saudi Arabia, 2021 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2022 | official exchange rate, period average, Saudi Arabia, 2022 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2023 | official exchange rate, period average, Saudi Arabia, 2023 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2024 | official exchange rate, period average, Saudi Arabia, 2024 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:sa-2025 | official exchange rate, period average, Saudi Arabia, 2025 | 3.75 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2019 | official exchange rate, period average, Spain, 2019 | 0.893276 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2020 | official exchange rate, period average, Spain, 2020 | 0.875506 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2021 | official exchange rate, period average, Spain, 2021 | 0.845494 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2022 | official exchange rate, period average, Spain, 2022 | 0.949624 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2023 | official exchange rate, period average, Spain, 2023 | 0.92484 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2024 | official exchange rate, period average, Spain, 2024 | 0.92389 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:es-2025 | official exchange rate, period average, Spain, 2025 | 0.884969 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2019 | official exchange rate, period average, United Kingdom, 2019 | 0.783445 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2019 | official exchange rate, period average, United States, 2019 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2020 | official exchange rate, period average, United Kingdom, 2020 | 0.78 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2020 | official exchange rate, period average, United States, 2020 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2021 | official exchange rate, period average, United Kingdom, 2021 | 0.727065 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2021 | official exchange rate, period average, United States, 2021 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2022 | official exchange rate, period average, United Kingdom, 2022 | 0.811302 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2022 | official exchange rate, period average, United States, 2022 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2023 | official exchange rate, period average, United Kingdom, 2023 | 0.804539 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2023 | official exchange rate, period average, United States, 2023 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2024 | official exchange rate, period average, United Kingdom, 2024 | 0.782415 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2024 | official exchange rate, period average, United States, 2024 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:uk-2025 | official exchange rate, period average, United Kingdom, 2025 | 0.759474 | local currency per US $ | WDI-FX | 2026-11-20 |
| fx:us-2025 | official exchange rate, period average, United States, 2025 | 1 | local currency per US $ | WDI-FX | 2026-11-20 |
| wdi:nurse-density:world | nurses and midwives per 1,000 people, World, 2022 (latest in the WDI file) | 3.929 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:world | pupil-teacher ratio, lower secondary, World, 2018 (latest in the WDI file) | 16.87 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:br | nurses and midwives per 1,000 people, Brazil, 2023 (latest in the WDI file) | 5.502 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:br | pupil-teacher ratio, lower secondary, Brazil, 2017 (latest in the WDI file) | 17.56 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:fr | nurses and midwives per 1,000 people, France, 2021 (latest in the WDI file) | 9.422 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:fr | pupil-teacher ratio, lower secondary, France, 2013 (latest in the WDI file) | 14.68 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:in | nurses and midwives per 1,000 people, India, 2020 (latest in the WDI file) | 1.72 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:in | pupil-teacher ratio, lower secondary, India, 2018 (latest in the WDI file) | 24.93 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:id | nurses and midwives per 1,000 people, Indonesia, 2023 (latest in the WDI file) | 3.24 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:id | pupil-teacher ratio, lower secondary, Indonesia, 2018 (latest in the WDI file) | 15.42 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:nl | nurses and midwives per 1,000 people, Netherlands, 2022 (latest in the WDI file) | 11.67 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:nl | pupil-teacher ratio, lower secondary, Netherlands, 2017 (latest in the WDI file) | 13.82 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:pt | nurses and midwives per 1,000 people, Portugal, 2023 (latest in the WDI file) | 8.009 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:pt | pupil-teacher ratio, lower secondary, Portugal, 2017 (latest in the WDI file) | 9.543 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:sa | nurses and midwives per 1,000 people, Saudi Arabia, 2023 (latest in the WDI file) | 6.557 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:sa | pupil-teacher ratio, lower secondary, Saudi Arabia, 2018 (latest in the WDI file) | 11.7 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:es | nurses and midwives per 1,000 people, Spain, 2022 (latest in the WDI file) | 6.406 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:es | pupil-teacher ratio, lower secondary, Spain, 2017 (latest in the WDI file) | 11.88 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:uk | nurses and midwives per 1,000 people, United Kingdom, 2023 (latest in the WDI file) | 9.549 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:uk | pupil-teacher ratio, lower secondary, United Kingdom, 2017 (latest in the WDI file) | 17.35 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:nurse-density:us | nurses and midwives per 1,000 people, United States, 2022 (latest in the WDI file) | 13.38 | per 1,000 people | WDI-HEALTH-EDU | 2026-11-20 |
| wdi:ptr-lsec:us | pupil-teacher ratio, lower secondary, United States, 2017 (latest in the WDI file) | 14.55 | pupils per teacher | WDI-HEALTH-EDU | 2026-11-20 |
