# Start one Vibe Science research task

Use this file as a prompt for a small language model with repository access, or follow it yourself. Work from the repository root. Start in **DEMO** unless a reviewer has supplied an input file and its source log. Work on one disease per run. Do not edit the evaluator, publish anything or invent missing observations.

## 1. Verify the setup

Run both commands. If you cannot execute them, report "not run" and the missing capability. Never present expected output as measured output.

```sh
python -B -m doctest -v research/biology/vaccines/run.py
python -B research/biology/vaccines/run.py --demo
```

Expect zero failed tests and the label **SYNTHETIC DEMO**. The first two artificial seasons have constant rates 1 and 3. The next has rate 5. Its 52 scored weeks should give a last-value MAE of 4/52 and a seasonal-median MAE of 3. The first two origin weeks belong to the preceding season. This explains the two last-value errors of 2. If the check fails, stop and quote the error.

With no reviewed input, return the demo check and stop. If specifically assigned a source audit, do step 2 only after the check.

## 2. Audit one source at a time

Start with the [SiVIRA reference and permissions](../vaccine-prediction/sources.md). Use only already anonymous national weekly statistics for Spain. Keep the original URL, publication date, reporting Monday, disease, indicator name, unit, coverage, first-release status, reuse terms and reviewer decision in a separate log. Cite the section of the bulletin used. Record any breaks in reporting. Never infer the publication date from the end of the reporting week.

Use only the weekly disease-specific **hospital admission rate per 100,000 residents**. Exclude cumulative outcomes, patient records, hospital fatality percentages, primary-care rates and revised values. If an original release is unavailable, flag the gap. If the terms are unclear, share a link only. Do not collect biological material or sequence data.

For a source audit, return one log entry, its uncertainties and the next missing report. Stop before scoring until an independent reviewer has checked comparability, dates and permissions. Freeze the source log, exclusions and input version before running the pilot.

## 3. Replay a reviewed CSV

Use UTF-8, comma separators, decimal points and the exact header below. This single example row is invented and cannot be scored alone.

```csv
disease,week_start,released,admissions
flu,2023-10-02,2023-10-11,1.2
```

- Use either `flu` or `covid` throughout. Use ISO dates and Monday week starts. Record actual zeros as 0. Leave unavailable rates or release dates blank.
- Include at least three complete, comparable seasons. The runner cannot verify provenance, measurement units or first-release status. Do not mix revised and original series.
- Replace `reviewed.csv` with the supplied local path. Use `--details` to include each target, origin, simulated issue date, lead time, prediction and observation. Save the JSON separately from the input if requested.

```sh
python -B research/biology/vaccines/run.py --csv reviewed.csv --details
```

If there are too few seasons or no comparable dates, report **insufficient evidence**. Never fill gaps with synthetic values. Compare the output against the [pilot rules](README.md#pilot-rules). Check one forecast by hand. If dates or units do not match, flag the discrepancy and stop.

## 4. Return a short report

1. State the mode, disease, source log, input version and code revision. Mark any unavailable item explicitly.
2. List training, test and excluded seasons. Include scored and skipped counts, reasons and actual lead times for the replay.
3. Give both MAEs and signed biases per season and the equal-season summary in admissions per 100,000. Report ties or changes in the better model across seasons.
4. State what remains unknown. These baselines cannot test the value of primary-care data, explain viral evolution or select a vaccine.
5. Give one next action. Do not start a new stage automatically.
