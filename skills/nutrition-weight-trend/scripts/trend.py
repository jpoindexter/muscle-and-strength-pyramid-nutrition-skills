"""Compare two consecutive weeks by matching day of week, in kg."""
import csv
from datetime import date
import json
from math import isfinite
from pathlib import Path
from statistics import mean
import sys


def compare(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, []) != ["date", "kg"]:
            raise ValueError("Expected date,kg header")
        values = {}
        for record in rows:
            if len(record) != 2:
                raise ValueError("Expected two columns")
            day, kg = record
            key = date.fromisoformat(day)
            if day != key.isoformat() or key in values:
                raise ValueError("Use unique YYYY-MM-DD dates")
            value = float(kg) if kg.strip() else None
            if value is not None and (not isfinite(value) or value <= 0):
                raise ValueError("Expected positive finite kg or a blank")
            values[key] = value
    dates = sorted(values)
    if len(dates) != 14 or (dates[-1] - dates[0]).days != 13:
        raise ValueError("Supply 14 consecutive dates, leaving missing kg blank")
    pairs = [(values[a], values[b]) for a, b in zip(dates[:7], dates[7:])
             if values[a] is not None and values[b] is not None]
    result = {"matched_pairs": len(pairs),
              "missing_dates": [d.isoformat() for d in dates if values[d] is None],
              "excluded_pairs": [i + 1 for i in range(7)
                                 if values[dates[i]] is None or values[dates[i+7]] is None]}
    if len(pairs) < 3:
        return dict(result, status="insufficient pairs")
    first, second = [mean(group) for group in zip(*pairs)]
    return dict(result, status="complete" if len(pairs) == 7 else "partial",
                first_kg=round(first, 3), second_kg=round(second, 3),
                change_kg=round(second-first, 3), change_pct=round(100*((second-first)/first), 3))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 trend.py example.csv")
    try:
        print(json.dumps(compare(Path(sys.argv[1])), indent=2, allow_nan=False))
    except (ValueError, OSError, csv.Error, ArithmeticError) as exc:
        sys.exit(f"Input error: {exc}")
