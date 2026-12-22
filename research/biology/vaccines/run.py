r"""Replay two hospital admission baselines. Run tests with python -m doctest -v run.py.

The artificial series has constant rates 1, 3 and 5 in consecutive seasons.
The first target in the third season uses week 38 of the previous season.

>>> data = parse(example())
>>> report = evaluate(data)
>>> row = report["weeks"][0]
>>> (row["target"], row["origin"], row["last"], row["median"], row["actual"])
('2023-10-02', '2023-09-18', 3.0, 2.0, 5.0)
>>> (row["issued"], row["lead_days"])
('2023-09-27', 5)
>>> s = report["seasons"][0]
>>> (s["season"], s["scored"], s["skipped"], s["median_mae"], s["median_bias"])
(2023, 52, 0, 3.0, -3.0)
>>> round(s["last_mae"], 6) == round(4 / 52, 6)
True
>>> evaluate(parse(example(2)))
Traceback (most recent call last):
...
ValueError: insufficient evidence: need two full training seasons and a test season
>>> late = example().replace("2023-09-27", "2023-10-02")
>>> evaluate(parse(late))["seasons"][0]["skipped"]
1
>>> evaluate(parse(example(4)))["weeks"][:52] == report["weeks"]
True
>>> first = example().splitlines()[1]
>>> parse(example() + first + "\n")
Traceback (most recent call last):
...
ValueError: duplicate week 2021-10-04
>>> parse(example().replace("flu,", "covid,", 1))
Traceback (most recent call last):
...
ValueError: use one disease per file
>>> parse(example().replace(",1.0", ",nan", 1))
Traceback (most recent call last):
...
ValueError: invalid rate at line 2
>>> evaluate(parse(example().replace(",1.0", ",", 1)))
Traceback (most recent call last):
...
ValueError: insufficient evidence: need two full training seasons and a test season
>>> delayed = example().replace("2022-10-12", "2023-10-01")
>>> evaluate(parse(delayed))["weeks"][0]["median"]
1.0
>>> evaluate(parse(example(4)))["equal_season_mean"]["median_mae"]
3.5
>>> evaluate(parse(example(4).replace(",3.0", ",", 1)))["incomplete_seasons"]
[2022]
>>> parse(example().replace("2021-10-04", "2021-10-05"))
Traceback (most recent call last):
...
ValueError: expected Monday at line 2
>>> parse(example().replace("2021-10-13", "2021-10-05"))
Traceback (most recent call last):
...
ValueError: release before week end at line 2
>>> len(list(season_weeks(2026)))
53
>>> leap = evaluate(parse(example(3, 2024)))
>>> (leap["seasons"][0]["scored"], leap["seasons"][0]["skipped"])
(52, 1)
>>> leap["skips"][0]["reason"]
'no historical week'
"""

import argparse
import csv
import io
import json
import math
from datetime import date, timedelta
from pathlib import Path
from statistics import mean, median

HEADER = ["disease", "week_start", "released", "admissions"]
WEEK = timedelta(weeks=1)


def season_weeks(year):
    monday = date.fromisocalendar(year, 40, 1)
    end = date.fromisocalendar(year + 1, 40, 1)
    while monday < end:
        yield monday
        monday += WEEK


def example(count=3, start=2021):
    lines = [",".join(HEADER)]
    for i in range(count):
        for day in season_weeks(start + i):
            lines.append(f"flu,{day},{day + timedelta(days=9)},{2*i+1}.0")
    return "\n".join(lines) + "\n"


def parse(text):
    reader = csv.reader(io.StringIO(text), strict=True)
    if next(reader, None) != HEADER:
        raise ValueError(f"expected header {','.join(HEADER)}")
    records = {}
    disease = None
    for line, fields in enumerate(reader, 2):
        if len(fields) != 4 or fields[0] not in ("flu", "covid"):
            raise ValueError(f"expected four fields and flu or covid at line {line}")
        if disease and fields[0] != disease:
            raise ValueError("use one disease per file")
        disease, week, release, rate = fields
        day = date.fromisoformat(week)
        if day.weekday() != 0:
            raise ValueError(f"expected Monday at line {line}")
        if day in records:
            raise ValueError(f"duplicate week {day}")
        if not rate.strip() or not release.strip():
            records[day] = None
            continue
        published = date.fromisoformat(release)
        if published < day + timedelta(days=6):
            raise ValueError(f"release before week end at line {line}")
        value = float(rate)
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"invalid rate at line {line}")
        records[day] = (published, value)
    return disease, records


def metrics(rows):
    result = {}
    for model in ("last", "median"):
        errors = [r[model] - r["actual"] for r in rows]
        result[model + "_mae"] = mean(map(abs, errors))
        result[model + "_bias"] = mean(errors)
    return result


def evaluate(data):
    disease, records = data
    candidates = set()
    for day in records:
        year, week, _ = day.isocalendar()
        candidates.add(year if week >= 40 else year - 1)
    full = [y for y in sorted(candidates) if all(records.get(d) for d in season_weeks(y))]
    if len(full) < 3:
        raise ValueError("insufficient evidence: need two full training seasons and a test season")

    weeks, skips, seasons = [], [], []
    for i, year in enumerate(full[2:], 2):
        rows = []
        targets = list(season_weeks(year))
        for target in targets:
            origin = target - 2 * WEEK
            reason = None
            if not records.get(origin):
                reason = "missing origin"
            else:
                issued, last = records[origin]
                if issued >= target:
                    reason = "late release"
                else:
                    history = [records[d][1] for y in full[:i] for d in season_weeks(y)
                               if d.isocalendar().week == target.isocalendar().week
                               and records[d][0] <= issued]
                    if not history:
                        reason = "no historical week"
            if reason:
                skips.append(dict(target=str(target), reason=reason))
                continue
            rows.append(dict(target=str(target), origin=str(origin), issued=str(issued),
                             lead_days=(target-issued).days, last=last, median=median(history),
                             actual=records[target][1], target_released=str(records[target][0])))
        summary = dict(season=year, scored=len(rows), skipped=len(targets)-len(rows))
        if rows:
            summary.update(metrics(rows))
        seasons.append(summary)
        weeks.extend(rows)
    if not weeks:
        raise ValueError("insufficient evidence: no comparable forecast dates")
    overall = {key: mean(s[key] for s in seasons if s["scored"]) for key in metrics(weeks)}
    return dict(disease=disease, training_seasons=full[:2],
                incomplete_seasons=sorted(candidates.difference(full)), seasons=seasons,
                equal_season_mean=overall, weeks=weeks, skips=skips)


def main():
    parser = argparse.ArgumentParser(description="Replay national admission rates two reporting weeks ahead.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--demo", action="store_true", help="use synthetic rates only")
    source.add_argument("--csv", type=Path, help="reviewed first-release data for one disease")
    parser.add_argument("--details", action="store_true", help="include weekly records in JSON")
    args = parser.parse_args()
    try:
        text = example() if args.demo else args.csv.read_text(encoding="utf-8-sig")
        report = evaluate(parse(text))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    if not args.details:
        del report["weeks"]
    label = "SYNTHETIC DEMO - no scientific evidence" if args.demo else "Retrospective replay - submitted CSV"
    print(json.dumps({"mode": label, **report}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
