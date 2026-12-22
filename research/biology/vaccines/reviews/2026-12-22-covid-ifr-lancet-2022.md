# Evidence record: COVID-19 · pre-vaccine IFR by age, time and geography

[Reviews](README.md) · [Vaccines](../README.md) · Review date 22 December 2026 · First reader with an independent second read

**Verdict in one line: ineligible for H1, H2 and H3. Valuable background for age-specific IFR.**

This is the paper the programme named as its starting point for COVID-19. The review round was set up to find out whether it can actually test the three hypotheses. It cannot.

## Reference and access

- COVID-19 Forecasting Team. "Variation in the COVID-19 infection–fatality ratio by age, time, and geography during the pre-vaccine era: a systematic analysis." *The Lancet* 2022;399(10334):1469–1488. DOI [10.1016/S0140-6736(21)02867-1](https://doi.org/10.1016/S0140-6736%2821%2902867-1). PMID [35219376](https://pubmed.ncbi.nlm.nih.gov/35219376/). Open full text at [PMC8871594](https://pmc.ncbi.nlm.nih.gov/articles/PMC8871594/).
- The article carries a published correction (*Lancet* 2022;399(10334):1468). What the correction changed was not examined.
- Access level: open full text. The PubMed HTML page returned a browser-verification screen; the record was read through the NCBI E-utilities XML and the full text through PMC. Appendix 1 was **not** accessed. Any statement below marked "not reported" means not found in the text read, not confirmed absent from the paper.
- **Correction to the programme's own reading.** [The Vaccines README](../README.md#how-to-review-the-evidence) cited this reference as "the 2022 Lancet analysis" describing age standardisation and time variation. That description is right, but the reference should be cited by its real title and team, which this record now does.

## Population, period and cohort structure

- COVID-19, pre-vaccine era. Modelled estimates for 190 countries and territories, plus some subnational locations.
- 15 April 2020 to 1 January 2021, with estimates reported at 15 April, 15 July, 15 October 2020 and 1 January 2021.
- Wave definition: not reported. The paper does not partition time into waves.
- **Cohort structure is the decisive point.** IFR here is cumulative — cumulative deaths over cumulative infections. The four dates are nested accumulations of the same growing cohort, not separate groups of people infected earlier and later. H1 asks for the latter.
- Several surveys from the same location are all included, so observations overlap within locations.

## Outcome, denominator, ascertainment and follow-up

- The outcome is IFR, deaths per infection — not CFR and not hospital fatality. The paper defines IFR as the probability of dying from pathogen-related complications once infected.
- Numerator: total COVID-19 deaths, derived from excess-mortality estimates and the fraction attributable to COVID-19. Total count: not reported in the text read.
- Denominator: infections estimated from seroprevalence surveys, corrected for test sensitivity and waning, vaccination misclassification and reinfection. Total count: not reported in the text read.
- Inputs: 5,131 surveys identified; 2,073 all-age surveys across 53 countries; 3,012 age-specific observations from 718 surveys across 36 countries.
- Follow-up: deaths counted to 9 days after each survey ended. Individual-level follow-up: not reported.
- Time is indexed by the mean date of deaths occurring before the survey, not by date of infection.

## Reported estimates

Medians of country-specific IFRs. **The intervals are interquartile ranges across locations, not uncertainty intervals** — the paper uses 95% uncertainty intervals only for individual-location estimates and for the age-specific IFR curve.

| Measure | 15 April 2020 | 1 January 2021 |
| --- | --- | --- |
| All-age | 0.466% (IQR 0.223–0.840) | 0.314% (IQR 0.143–0.551) |
| Age-standardised | 0.539% (IQR 0.447–0.657) | 0.353% (IQR 0.293–0.433) |

- The paper reports an approximately 33% decrease in the median all-age IFR across that period, and says the result "should be interpreted with caution".
- Uncertainty **of the change over time**: not reported in the text read. Without it, the decline cannot be called statistically clear.
- Age adjustment: indirect standardisation to the global age distribution.
- Across places rather than over time, age structure accounted for 87% of logit-scale variation between countries on 15 July 2020.
- Apparent typographical error in the Results: the 1 January 2021 age-standardised maximum, 0.771%, is printed with the minimum's interval (0.036–0.417). Table 2 gives Peru as 0.771% (0.478–1.279).

## The model constrains the direction of the trend

This is the finding that matters most for the programme, and it was checked twice.

- The Methods state that the time effect was constrained to be monotonically decreasing, informed by a Gaussian prior in the global stage of the model cascade. The regional and location-specific stages were specified without that prior.
- The Discussion states that the time effect was constrained to be negative, with a weakly informative Gaussian prior on time at the global stage but not the regional or location-specific stages.
- A sensitivity analysis is reported, citing appendix 1 section 5.4: removing the prior did not reduce the magnitude of the average time slope across locations.

**Second reader's correction.** The first reader described that sensitivity analysis as removing the monotonic constraint. It does not. It removes the **Gaussian prior**; the negative sign constraint stays in place. The distinction is the whole point: within this model specification a rising IFR over time was not an available result at the global stage, so the reported decline cannot be read as the model having tested, and rejected, the possibility of an increase. That is a statement about the model's structure, not an accusation of error — the authors state the constraint plainly, and a monotone prior is a defensible modelling choice. It simply means this paper cannot supply the counterexample H1 asks for.

## Verdicts

| Claim | Verdict | Reason | Location |
| --- | --- | --- | --- |
| H1 · within each wave, IFR falls as incidence rises | **Ineligible** | No incidence paired with IFR; no wave definition; no separate earlier and later infection groups. The decline is a cross-country median from a model whose time effect is sign-constrained. | Methods (IFR; time effect); Results (temporal change) |
| H2 · age composition explains part of an apparent decline | **Ineligible** | Crude and age-standardised medians are both given, but both are cumulative, model-based, cross-country medians with no paired change and no uncertainty for one defined population. The similar relative declines are evidence neither for nor against H2. | Results (temporal change); Methods (standardisation) |
| H3 · incomplete follow-up makes recent estimates look lower | **Ineligible** | No paired preliminary and mature estimates for the same infection period. The published correction is not such a pair. | No relevant section found |

The paper remains strong background for age-specific IFR (Table 1) and for how much of the difference between countries is explained by age structure.

## What the paper says against its own trend

The Limitations paragraph is unusually candid and is worth quoting to the programme's reviewers:

- Including multiple surveys from one location implicitly gives greater weight to age patterns occurring earlier in the pandemic.
- Non-therapeutic explanations for the decrease in IFR over time are possible. The paper argues they are unlikely to drive the result because the dependent variable is cumulative, and that a change in age distribution would need to persist for a long period.
- The effects of health-care constraints are likewise likely to be transitory.
- Antibody-test sensitivity tends to fall over time, which the paper adjusts for.
- Reported COVID-19 deaths undercount total COVID-19-related mortality, which the paper addresses by using total mortality as the numerator. A reporting delay is not named as such.
- Overall: there are many potential directions for bias, with no clear consistent direction.

## Limitations of this review and what to verify next

- Single first reader plus one targeted second read of the methodological claims. Appendix 1 was not opened. Pages were read through an automated extraction step, so figures should be checked against the original before being quoted anywhere else.
- **One item for independent verification:** open appendix 1 section 5.4 and establish exactly what the sensitivity analysis varied and what it produced. Then check whether crude and age-standardised changes, with uncertainty, exist for any single population. If they do, the H2 verdict must be re-examined.
