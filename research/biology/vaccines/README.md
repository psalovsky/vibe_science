# Vaccines

[Biology](../) · [Public overview](https://psalovsky.github.io/vibe_science/research/vaccine-prediction.html) · [Discussion #11](https://github.com/psalovsky/vibe_science/issues/11)

**Preparing for future waves of influenza and COVID-19**

Open community proposal by Pavel Salovskii · 22 December 2026 · No validated forecast or grant award

## Does wider spread always mean milder disease?

**Research programme 0.2 · 22 December 2026 · Open evidence review.** Our primary question is whether the risk of death per infection consistently falls as infections become more widespread. The original conjecture attributes such a decline to viral evolution. Changes in population immunity, detection, care and age distribution could produce similar observations. A trend in a population cannot by itself identify a biological mechanism.

[Start a review](START.md) · [Review round of 22 December 2026](reviews/) · [Secondary hospital forecasting pilot](#secondary-hospital-forecasting-pilot) · [Background and permissions](../vaccine-prediction/sources.md)

> **First round reviewed, 22 December 2026.** Neither starting point named below can test H1 through H3. The COVID-19 reference reports a *cumulative* IFR whose four time points are nested accumulations of one growing cohort, and its time effect is constrained to be negative; for influenza, a one-day screen of 29 references found no eligible study. Both verdicts are "ineligible", which is a statement about those sources and not about nature. Read the [four records and next actions](reviews/).

A population can have more infections because people have more contact. An increase in infections alone does not measure intrinsic transmissibility. The risk of death among all infected people (IFR), among diagnosed cases (CFR) and among hospital patients has three different denominators. Only the first addresses our primary outcome. Keep each estimate with its population, observation period and uncertainty.

### Three hypotheses to challenge

| Claim | What to check in published population studies | What would challenge it |
| --- | --- | --- |
| H1. Within each wave, fatality risk per infection falls as incidence rises. | Find studies reporting both infection incidence and IFR for comparable earlier and later groups infected during the same wave. Require comparable follow-up. | One credible counterexample with increasing incidence and a clear rise in IFR contradicts the universal claim. Wide uncertainty leaves the comparison unresolved. |
| H2. Age composition explains part of an apparent decline. | Compare crude and age-standardised IFR changes for the same population, time windows and reference age distribution. | The decline is equally large or larger after age adjustment. Report possible confounding by immunity and care separately. |
| H3. Incomplete follow-up makes recent fatality estimates appear lower. | Look for paired preliminary and mature estimates for the same infection period, with unchanged definitions. Check what changed between releases. | The mature estimate is unchanged or lower. If the denominator or method changed too, label the explanation unresolved. |

### How to review the evidence

1. **Start with COVID-19.** The [2022 Lancet analysis by the COVID-19 Forecasting Team](https://pubmed.ncbi.nlm.nih.gov/35219376/) describes age standardisation and time variation before vaccination. First check whether it reports the within-wave comparisons needed here. A cross-country difference or an average over several waves cannot settle H1. **Checked on 22 December 2026: it does not, and cannot** — see [the evidence record](reviews/2026-12-22-covid-ifr-lancet-2022.md). Use it as background on age-specific IFR instead.
2. **Review influenza separately.** Search published human population studies for the same outcomes. A [first screen](reviews/2026-12-22-influenza-screening.md) of 29 references found none eligible and needs a second reader. A report of admissions per resident cannot substitute for IFR. For example, the [CDC FluSurv-NET dashboard](https://gis.cdc.gov/GRASP/Fluview/FluHospRates.html) illustrates reporting delays for hospital admissions. It cannot resolve H3 about deaths per infection.
3. **Record selection before interpretation.** Log the literature search date, search terms, all screened references, reasons for exclusion and overlapping populations. Include contrary findings. Use each paper's wave boundaries and allow time for outcomes to be observed. Exclude comparisons that mix denominators or lack a stated follow-up period.
4. **Review independently.** Have two readers classify each comparison as consistent, contradictory, inconclusive or ineligible for each claim. Use a published uncertainty interval for the change when available. Do not infer a statistically clear change from point estimates alone. Resolve disagreements with an exact table or passage reference.
5. **Publish a record of uncertainty.** Report comparisons by disease, period and outcome. Count overlapping studies only once per population and period. Do not pool incompatible estimates. If no eligible study remains, say so. A handful of consistent observations cannot prove an inevitable trend.

The [review by Markov and colleagues](https://www.nature.com/articles/s41579-023-00878-2) gives reason to doubt an inevitable decline in virulence. The narrower population questions above remain subject to review. This programme uses published aggregate evidence only. It cannot predict genetic changes, identify future strains or determine vaccine composition.

## Secondary hospital forecasting pilot

**Pilot 0.1 · Spain · first public releases only.** The outcome is the national weekly hospital admission rate per 100,000 residents, evaluated separately for influenza and COVID-19. The first milestone is a credible estimate of how well two simple forecasts perform. This separate pilot asks whether primary-care reports can improve on them. Its results cannot test H1 through H3.

[Launch instructions for a small language model or a volunteer](START.md) · [Python runner](run.py)

From the repository root, run these commands with Python 3.10 or later. No packages, credentials or network access are needed for the demo.

```sh
python -B -m doctest -v research/biology/vaccines/run.py
python -B research/biology/vaccines/run.py --demo
```

> **Stage 1 audited, 22 December 2026 · not yet eligible.** The indicator is a *proxy*: a weighted severe-acute-respiratory-infection hospitalisation rate multiplied by weekly test positivity, from sentinel hospitals in participating communities. It is a modelled estimate, not a count of diagnosed admissions, and the wording throughout this section should be read with that in mind. The bulletin's reuse terms conflict between two official sources, so link to the bulletins rather than copying their figures. [Source log](../vaccine-prediction/2026-12-22-sivira-source-log.md).

| Stage | Work | Evidence needed to proceed |
| --- | --- | --- |
| 1. Check the reporting calendar | Pick one disease and map original SiVIRA bulletins to ISO weeks. Check changes in definitions, coverage, dates and reuse terms. | A second reader verifies the source log. Freeze eligible seasons and exclusions before scoring. |
| 2. Establish two baselines | Run the [pilot](START.md) on one reviewed series. Repeat for the other disease. | At least two complete historical seasons and one complete test season per disease. Report errors, dates and exclusions even if disappointing. |
| 3. Test the added information | Following the [study plan](../vaccine-prediction/protocol.md), compare the same regression with and without the latest available primary-care indicator. Define quiet weeks from earlier seasons only. | Freeze the comparison and publish its code before scoring. A lower average absolute error on the same dates supports further testing. Report any simpler winner first. |
| 4. Check practical timing | Compare the release calendar with dated vaccination campaign announcements. Assess the separate one-season outlook described in the study plan. | Publish actual lead times and all season-level differences. A signal arriving after an announcement cannot inform it. |
| 5. Replicate | Ask a volunteer to rebuild one season from the public bulletins and compare the weekly results. | Document discrepancies, corrections, methods and source permissions. Report unstable or negative findings. |

**Implemented here** — stage 2 only. The runner does not download data. The demo uses invented rates. It cannot answer the stage 3 question. A short-term forecast cannot establish whether a virus is becoming milder or predict vaccine composition.

### Pilot rules

- A season starts on Monday of ISO week 40 and ends after week 39 of the next year. Name it by the start year. Exclude incomplete seasons and document wholly absent seasons in the source log. Use consecutive, comparable seasons wherever possible.
- For each target week, replay the release for the week starting 14 days earlier. Use its publication date as the simulated issue date. Skip forecasts issued on or after the target Monday, or with a missing origin. Actual lead time is measured to that Monday.
- **Last value** repeats the origin week's admission rate. **Seasonal median** takes the same ISO week from all earlier eligible seasons, using only observations published by the simulated issue date. A week 53 without history is skipped for both models.
- Score both models on exactly the same weeks. Error equals predicted minus observed rate. Mean absolute error (MAE) measures typical error size. Positive mean signed error (bias) means overprediction. Give each scored season equal weight. Report seasons with no scores separately.
- A single test season is a pilot. Keep this retrospective comparison separate from forecasts actually issued in advance. No performance threshold here establishes clinical usefulness.

## Campaign timing follow-up

Choose one past season and one disease. In [issue #11](https://github.com/psalovsky/vibe_science/issues/11), link to a dated public campaign announcement and the last national surveillance bulletin published before it. Give the reporting week and the publication date separately. If a date cannot be verified, mark it unknown. A second reader should be able to check the chronology from the links alone.

[Study notebook](../vaccine-prediction/) · [Proposed comparisons and failure criteria](../vaccine-prediction/protocol.md) · [Data permissions and funding](../vaccine-prediction/sources.md#funding-status)

This civilian public-health project uses anonymous population summaries. We welcome criticism, corrections and independent replication. We plan to share methods, permitted data, code and negative findings. Please keep personal health information, biological samples, sequence analysis and laboratory work outside the project.
