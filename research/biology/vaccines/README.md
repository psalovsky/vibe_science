# Vaccines

[Biology](../) · [Public overview](https://psalovsky.github.io/vibe_science/research/vaccine-prediction.html) · [Discussion #11](https://github.com/psalovsky/vibe_science/issues/11)

**Preparing for future waves of influenza and COVID-19**

Open community proposal by Pavel Salovskii · 22 December 2026 · No validated forecast or grant award

## What could we know before a wave?

If a public health team has to plan a vaccination campaign before cases rise, what can it learn from the weeks when few people visit a doctor? The aim is to see whether those weeks carry information about the coming season beyond what the calendar already tells us.

The original intuition is that the earliest detected cases might look especially severe and that illness might appear milder as more infections become visible. There is a simple competing explanation. If hospitals detect the first cases and clinics later record many mild cases, the observed fraction of severe cases can fall even if the risk for each infected person stays the same.

A low point in reported cases is a **trough**. It tells us when measured activity was low. It tells us little about an evolutionary equilibrium. Neither a fixed winter cycle nor a steady fall in virulence is assumed. The [evidence review](../vaccine-prediction/sources.md) explains why we examine the two diseases separately.

## Three questions with different evidence

| Question | What we can check |
| --- | --- |
| Can we anticipate hospital demand? | Replay prior seasons in Spain. Compare forecasts with and without primary-care reports. Score the errors in admissions per 100,000 residents. |
| Would the information arrive in time to help a vaccination campaign? | As a proposed follow-up, document the date when a public campaign plan was announced. Check which reports were already public by that date. A forecast published later could not have informed that announcement. |
| Can this tell us which vaccine to make? | No. The [WHO influenza recommendations](https://www.who.int/news/item/27-02-2026-recommendations-for-influenza-vaccine-composition-for-the-2026-2027-northern-hemisphere-season) and [COVID-19 review](https://www.who.int/news/item/21-12-2026-statement-on-the-antigen-composition-of-covid-19-vaccines) draw on additional evidence. Hospital statistics alone cannot establish vaccine composition, the risk of death per infection or the cause of a wave. |

## Research programme

**Pilot 0.1 · Spain · first public releases only.** The outcome is the national weekly hospital admission rate per 100,000 residents, evaluated separately for influenza and COVID-19. The first milestone is a credible estimate of how well two simple forecasts perform. The scientific question is whether primary-care reports can improve on them.

[Launch instructions for a small language model or a volunteer](START.md) · [Python runner](run.py)

From the repository root, run these commands with Python 3.10 or later. No packages, credentials or network access are needed for the demo.

```sh
python -B -m doctest -v research/biology/vaccines/run.py
python -B research/biology/vaccines/run.py --demo
```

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

## A first task for volunteers

Choose one past season and one disease. In [issue #11](https://github.com/psalovsky/vibe_science/issues/11), link to a dated public campaign announcement and the last national surveillance bulletin published before it. Give the reporting week and the publication date separately. If a date cannot be verified, mark it unknown. A second reader should be able to check the chronology from the links alone.

[Study notebook](../vaccine-prediction/) · [Proposed comparisons and failure criteria](../vaccine-prediction/protocol.md) · [Data permissions and funding](../vaccine-prediction/sources.md#funding-status)

This civilian public-health project uses anonymous population summaries. We welcome criticism, corrections and independent replication. We plan to share methods, permitted data, code and negative findings. Please keep personal health information, biological samples, sequence analysis and laboratory work outside the project.
