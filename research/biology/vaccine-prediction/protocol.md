# Study plan for public review

Version 0.1 · 22 December 2026 · Proposed design, subject to review before evaluation

[Project](README.md) · [Sources and permissions](sources.md) · [Affiliation and funding routes](affiliation.md)

## 1. Separate description from prediction

**Description.** For each reporting season, compare the weekly national primary-care incidence proxy with the hospital admission proxy, both per 100,000 residents. Plot them on separate axes with the same time scale. Report peak weeks, ties and differences in timing. Mark weeks with reporting changes. A primary-care consultation and a hospital admission may involve different people. Dividing the two weekly estimates would not yield a case fatality rate or risk per infection.

**Prediction.** Does adding the most recently published primary-care indicator improve forecasts of national hospital admission rates two reporting weeks ahead? Analyse influenza and COVID-19 independently. The target is the rate in the first report covering the target week. Log the actual forecast date and lead time. A two-week difference between reporting weeks may give less than fourteen days of warning.

**Longer horizon.** As a separate exploratory check, use only data published by the end of week 39 to estimate the following reporting season’s peak weekly admission rate. Compare a historical median of previous peaks with the same baseline adjusted for activity in the preceding eight weeks. Freeze the adjustment rule before inspecting held-out seasons. Include all years, even those without a clear winter peak. With few independent seasons, publish the individual errors and treat any apparent improvement as provisional.

## 2. Establish what was knowable

1. Start with the national series in [SiVIRA](sources.md). Record the report URL, publication date, reporting year and week, indicator definition, unit, coverage, revision status and reuse terms. Never fill suppressed or missing values with zero.
2. Check comparability across seasons, changes in surveillance and holiday effects. Do not rank autonomous communities. If historical release dates or original reports cannot be established, label the exercise retrospective and avoid any claim of real-time performance.
3. Before scoring, publish the eligible seasons and exclusions, exact definitions, forecast dates and evaluation code. Record whether each result uses first-published or revised data. Keep the two versions separate.

## 3. Compare fairly

- Start after at least two complete comparable seasons. Hold out the next complete season, then advance one season at a time. Use only earlier releases to fit each forecast. If no comparable test season exists, report insufficient evidence.
- Compare three simple forecasts on identical dates. The first repeats the latest admission rate. The second uses the median for the target reporting week across prior seasons. The third fits a linear regression on the latest admission rate and that seasonal median. Add the latest primary-care proxy to the third model to isolate its contribution. Fit and preprocess on past observations only.
- Report mean absolute error in weekly admissions per 100,000, signed bias, number of scored weeks and missing weeks for every season. For a common summary give seasons equal weight. Report week 53 separately if it has no comparable baseline. Show the paired error differences by season. Use season-level uncertainty intervals only when enough independent seasons exist to support them.
- Repeat the comparison for quiet weeks, defined in advance as weeks below the lower quartile of the primary-care proxy in the training data. This subset is exploratory.

## 4. Decide what would count against the idea

If the added indicator fails to lower mean absolute error against the same model without it, report no demonstrated added predictive value for that disease and horizon. If a simpler baseline wins, report that first. If improvement depends on a single season or on revised data, label the finding unstable. Record all decisions and failed replications.

A successful forecast would justify further independent evaluation. It could not prove an evolutionary trade-off, identify a future strain, establish biological causation or select a vaccine.
