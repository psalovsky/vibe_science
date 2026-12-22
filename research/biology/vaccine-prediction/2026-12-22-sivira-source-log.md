# Source audit log: SiVIRA weekly reports (ISCIII: CNE / CNM, Spain)

[Project](README.md) · [Sources and permissions](sources.md) · [Study plan](protocol.md) · Audit date 22 December 2026

**Reviewer decision in one line: not yet eligible. Link to the bulletins; do not copy their figures.**

This is stage 1 of the [hospital forecasting pilot](../vaccines/README.md#secondary-hospital-forecasting-pilot) — the reporting-calendar audit that must be completed and verified by a second reader before any season can be scored. The audit did not reach the target bulletin itself: the file exceeded the fetching tool's 10 MB limit. Every unverified field below is marked "not established" rather than filled in by inference.

Two findings change how the programme should describe its own outcome. First, the indicator is a **modelled estimate**, not a count of diagnosed admissions. Second, the reuse terms **conflict** between two official sources.

Audit date: 2026-12-22. No values were scored or tabulated.

## Access

| URL | Result |
|---|---|
| https://docsivira.isciii.es/Informe_semanal_SiVIRA_202650.html (target) | **Fetch failed**: "maxContentLength size of 10485760 exceeded". The report's content was not read. |
| https://cne.isciii.es/en/servicios/enfermedades-transmisibles/enfermedades-a-z/gripe-covid-19-y-otros-virus-respiratorios (landing page; Spanish version without `/en`) | Read. Lists week 50/2026 at the target URL. |
| https://cne.isciii.es/documents/d/cne/metodologia-sivira-sistemas-y-fuentes-de-informacion-temporada-2025-26 | Read (pages 1-10 of 12). Dated 10 September 2025. |
| https://cne.isciii.es/documents/d/cne/informe-20semanal_sivira_502023-pdf | Read (selected pages). Week 50/2023, used only as a wording precedent. |
| https://cne.isciii.es/en/aviso-legal and https://www.isciii.es/aviso-legal | Read. |
| https://repisalud.isciii.es/entities/publication/485da322-8a3a-434b-a1b1-0c21d78c427c/full (week 24/2026) and .../d8d903ea-1dc3-4b65-bb47-82ddc7c2b1f4/full (week 01/2026) | Read (metadata). |
| https://web.archive.org/web/2026/https://docsivira.isciii.es/Informe_semanal_SiVIRA_202650.html | **Fetch failed**: web.archive.org cannot be fetched with this tool. |

No methodology document for season 2026-27 was found or read. The landing page was reported to list protocols and methodology per season, so one may exist.

## Log entry

- **Original report URL:** https://docsivira.isciii.es/Informe_semanal_SiVIRA_202650.html
- **Publication date of the report:** not established (report not readable). The 2025-26 methodology states a general rule: published on Thursday, with data up to the preceding Sunday. A rule is not a date for this report. Press coverage (El Debate, 2026-12-18) shows the figures were public by then; it does not give the ISCIII release date.
- **Reporting year / ISO week:** 2026, week 50 (7-13 December 2026)
- **Reporting Monday:** 2026-12-07
- **Diseases:** influenza and COVID-19, separate
- **Indicator name (Spanish), in week 50/2026:** not established. Precedents:
  - 2025-26 methodology, section 4.4: "Tasa *proxy* hospitalización de gripe" and "Tasa *proxy* de hospitalización de COVID-19" (proxy influenza / COVID-19 hospitalisation rate)
  - Week 50/2023 report: "Tasa estimada de hospitalización por gripe" and "Tasa estimada de hospitalización por COVID-19" (estimated hospitalisation rate for influenza / COVID-19)
- **Nature of the indicator:** a modelled estimate, not a count of diagnosed admissions. It is the weighted SARI (IRAG) hospitalisation rate multiplied by the weekly test positivity for the pathogen, computed by community, sex and age stratum.
- **Unit:** cases per 100,000 inhabitants, weekly
- **Denominator (2025-26 method):** INE Continuous Population Statistics (ECP) at 1 January, for the participating communities. Sentinel hospitals' catchment population is used to compute the underlying rates, which are then weighted to the census population. The 2026-27 denominator is not established.
- **Geographic coverage:** national aggregate of the **participating** autonomous communities only, not necessarily all of Spain. A separate extrapolated whole-Spain estimate is described in methodology section 4.7; which one the bulletin headline prints in 2026 is not established (the 4.2 text says published rates represent participating territories). Participating communities and hospitals in week 50/2026: not established. A search summary of the 2025-26 IRAG protocol gave 49 hospitals and 30.5% population coverage (not verified against the document).
- **Data sources:** SiVIRA sentinel hospital SARI surveillance: (a) syndromic component, all SARI admissions at sentinel hospitals; (b) systematic component, SARI patients admitted on preset days (usually Tuesday and/or Wednesday) and tested. Autonomous communities upload weekly on Wednesdays; CNE consolidates, with CNM.
- **First publication or revision:** not established for this release. The bulletin does not appear to issue labelled revisions; instead, earlier weeks are updated inside later reports. Week 50/2023 footnotes (2023-24 wording):
  - "Los datos notificados se actualizan cada semana, por lo que este valor puede variar en el próximo informe." (Reported data are updated weekly, so this value may change in the next report.)
  - "Las tasas de hospitalización de la última semana podrían estar afectadas por retraso en la notificación, que podrían subsanarse en semanas posteriores." (Latest-week hospitalisation rates may be affected by reporting delay, which may be corrected later.)
- **Section / figure:** not established for week 50/2026. In week 50/2023: "Vigilancia centinela de gripe > Gripe en Hospitales", Figure 7; "COVID-19 en Hospitales", Figure 10; also the "Resumen". Figure numbers should not be assumed stable.
- **Breaks, definition or coverage changes, missing weeks:** none established for week 50/2026. From the 2025-26 methodology:
  - Weeks 40-52/2025 use provisional denominators, replaced retrospectively in February 2026.
  - The 2025-26 season is to be corrected in bulk again in February 2027 with definitive population figures.
  - Whether the same policy applies to 2026-27 is not established.
- **Reuse terms:** **unclear: link only.** Two statements conflict:
  1. CNE and ISCIII legal notices: all rights reserved by ISCIII; "queda prohibida su reproducción, distribución, comunicación pública y transformación, total o parcial" (reproduction, distribution, public communication and transformation, in whole or part, are prohibited) without authorisation or unless legally permitted. Notices must not be removed or altered.
  2. Repisalud (ISCIII's repository) records for weeks 01/2026 and 24/2026: CC BY-NC-SA 4.0, open access. No Repisalud record for week 50/2026 was found.
  - Attribution: if relying on CC BY-NC-SA 4.0, attribution, non-commercial use and share-alike are required. Suggested citation form from the week 50/2023 report: "Instituto de Salud Carlos III. Vigilancia centinela de Infección Respiratoria Aguda en Atención Primaria (IRAs) y en Hospitales (IRAG) en España. Gripe, COVID-19 y VRS. Semana NN/YYYY. Nº ... [dates]."
  - Recommendation: link to the reports; do not copy figures into a redistributed dataset until ISCIII confirms (the 2023 report gives GRIPE-OVR@isciii.es; current address not verified).

## Question 1: can the first-release series be reconstructed?

**Probably, but not yet demonstrated.**

- The landing page links one report per week at dated URLs (`Informe_semanal_SiVIRA_YYYYWW.html`), with every week from 40/2025 to 50/2026 listed; earlier seasons back to 2020-21 are also listed. So the source is not only a single current series.
- Each report's latest-week value is therefore a candidate first release. Later reports revise earlier weeks, so only the value for a report's own week should be taken.
- Not established: whether any weekly file has been re-rendered or replaced since first publication. The 2025-26 denominator replacement makes it important to check.
- Partial independent check: Repisalud holds deposited copies (week 01/2026 available 2026-01-12; week 24/2026 available 2026-06-21), a few days after the expected Thursday. Coverage of all weeks is not established, and these dates are deposit dates, not publication dates. `dc.date.issued` equals the last day of the reporting week (e.g. 2026-06-14) and **must not** be used as a publication date.
- Practical limits: the HTML files are large (week 24/2026: 14.7 MB) and the target exceeded the 10 MB fetch limit. URL capitalisation and http/https vary between weeks, so take URLs from the landing page instead of building them.

## Question 2: next missing piece

A verified reading of the actual week 50/2026 report (and the 2026-27 methodology), giving: the printed indicator name, the headline national values' basis (participating communities or extrapolated Spain), the printed publication date, and the participating-community list. Then, a test that archived files are unchanged since release (e.g. compare a current docsivira file with its Repisalud deposit for the same week, and check that its latest-week value matches contemporaneous reporting). Without this, no season can be scored as first-release data.

## Note on tool output

The page-reading model reported that the Spanish landing page contains a hidden section asking for quotes on publication dates, reuse and similar. The list matches the audit's own fetch prompt, so it is likely an artefact; it was not verified either way and nothing was acted on.

## Reviewer decision

**Not yet eligible:** the target report could not be read, its publication date and printed indicator are unverified, first-release immutability is untested, and reuse terms conflict (link only).
