# Review round · 22 December 2026

[Vaccines](../README.md) · [Biology](../../README.md) · [How to start a review](../START.md)

The first round of [REVIEW tasks](../START.md) was carried out by four volunteer agents, each given one task, one disease and one source, under the rules in START.md. A second reader checked the methodological claims in the COVID-19 record and re-ran the pilot check independently. No agent was allowed to publish, to collect individual records, to touch sequence data or to fill a gap with an invented number.

**The headline result is negative, and it concerns our own programme.** Neither of the two starting points named in [the review plan](../README.md#how-to-review-the-evidence) can test the hypotheses we wrote them against. We are publishing that before anything else.

## What came back

| Record | Task | Result |
| --- | --- | --- |
| [COVID-19 · pre-vaccine IFR](2026-12-22-covid-ifr-lancet-2022.md) | Assess the programme's named COVID-19 starting point against H1–H3 | **Ineligible for all three.** Its IFR is cumulative, so its four time points are nested accumulations of one growing cohort, not earlier and later infection groups. Its time effect is sign-constrained to be negative. |
| [Influenza · literature screen](2026-12-22-influenza-screening.md) | Find published human population studies that could test H1–H3 for influenza | **No eligible study found** among 29 screened references. Closest near-miss compares two different waves, not groups within one. |
| [Hospital pilot · demo self-check](2026-12-22-pilot-demo-check.md) | Run the pilot's own tests and check them against START.md's stated expectations | **Passes.** 27 doctests, every documented figure reproduced, twice. It tests the code, not any disease. |
| [SiVIRA source audit](../../vaccine-prediction/2026-12-22-sivira-source-log.md) | Audit the Spanish surveillance source behind the forecasting pilot | **Not yet eligible.** Target bulletin unreadable, publication date unverified, reuse terms conflict between two official sources. |

## Four things we now know that we did not know yesterday

**1. Our anchor paper cannot answer our primary question, for a structural reason.** H1 asks whether fatality risk per infection falls *within a wave* as incidence rises. The paper reports cumulative deaths over cumulative infections at four dates. Cumulative ratios of a growing cohort cannot be split into an earlier and a later group of infected people. No amount of careful reading fixes this; it is the wrong shape of quantity.

**2. The direction of that paper's trend was a modelling assumption, not only a measurement.** The time effect was constrained to be negative. The reported sensitivity analysis removes the Gaussian prior, not the sign constraint. So the widely cited 33% decline in median IFR cannot be read as evidence that a *rise* was tested for and ruled out. The authors state the constraint openly and a monotone prior is defensible — the point is narrow: this paper cannot supply H1's counterexample either way. Our first reader got this subtly wrong and the second reader corrected it. [Details](2026-12-22-covid-ifr-lancet-2022.md#the-model-constrains-the-direction-of-the-trend).

**3. For influenza, the evidence base H1 needs may simply not exist.** Estimating IFR needs infections, which needs serology or a multiplier model. Those studies cluster around the 2009 pandemic and almost always report one cumulative figure per wave. A within-season split of both incidence and IFR is not a standard product of influenza surveillance. Before searching harder, the programme should decide whether H1 is answerable for influenza at all.

**4. The forecasting pilot's outcome variable is not what our own documents imply.** We describe the target as a "hospital admission rate". The bulletin's indicator is a *proxy* — a weighted severe-acute-respiratory-infection hospitalisation rate multiplied by weekly test positivity, from sentinel hospitals covering participating communities only. Calling it an admission count would overstate it. [Details](../../vaccine-prediction/2026-12-22-sivira-source-log.md).

## What this round does not show

- It does not show that H1 is false. It shows that two specific sources cannot test it. "Ineligible" is a statement about a source, not about nature.
- It does not show that no eligible influenza study exists. One reviewer searched for one day without a registered protocol or a database export.
- The pilot's passing self-check says nothing whatever about influenza or COVID-19. Its three seasons have constant invented rates of 1, 3 and 5 per 100,000.
- No forecast has been validated. No real surveillance data were scored. No season was reconstructed.

## Next actions, one per record

1. **COVID-19.** Open appendix 1 section 5.4 and establish exactly what the sensitivity analysis varied and what it produced. Then look for crude *and* age-standardised IFR changes, with uncertainty, for a single defined population. That is what H2 needs. If such a pair exists, H2's verdict must be re-examined.
2. **Influenza.** Obtain the full text and supplement of Wong et al. 2013 (*Am J Epidemiol* 177:834) and check whether deaths and serological incidence are reported for separate earlier and later intervals within the Hong Kong first wave. Before extending the search, decide whether H1 is answerable for influenza at all.
3. **Pilot.** No action. Do not run it on real data until the source log is frozen by a second reader.
4. **SiVIRA.** Read the week 50/2026 bulletin and the 2026–27 methodology in a browser, record the printed indicator name and publication date, and ask ISCIII in writing which reuse terms apply. Until then, link rather than copy.

**Second readers wanted.** The influenza screen and the source audit each have one reader and need a second. Please disagree with a specific table or passage reference in [issue #11](https://github.com/psalovsky/vibe_science/issues/11), and say what outcome would change your mind.

## How these records were produced

Each task was given to a separate agent on a small model with a single assignment, the eligibility rules quoted verbatim, and an explicit instruction that "ineligible" and "nothing found" are acceptable answers. The agents were told never to present an expected value as a measured one. One demonstrably miscast claim was caught by the second read and is corrected in place, with the error left visible rather than quietly removed. Figures read through automated page extraction are flagged as such and should be checked against the originals before being quoted elsewhere.
