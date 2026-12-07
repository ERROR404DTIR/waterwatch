#!/usr/bin/env python3
"""Summarize water-meter readings and flag unusually large daily changes."""
import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED = ["date","reading_m3"]

def run(rows):
    vals=[]
        for r in rows: vals.append((r['date'],float(r['reading_m3'])))
        vals.sort()
        if any(v<0 for _,v in vals): raise ValueError('meter readings cannot be negative')
        if any(vals[i][1]<vals[i-1][1] for i in range(1,len(vals))): raise ValueError('meter readings must not decrease')
        deltas=[{'date':vals[i][0],'m3':round(vals[i][1]-vals[i-1][1],3)} for i in range(1,len(vals))]
        baseline=sorted(x['m3'] for x in deltas)
        med=baseline[len(baseline)//2] if baseline else 0
        return {'daily':deltas,'median_m3':med,'high_use_days':[x for x in deltas if med and x['m3']>med*2]}

def main():
    parser = argparse.ArgumentParser(description="Summarize water-meter readings and flag unusually large daily changes.")
    parser.add_argument("input", type=Path, help="Input CSV file")
    parser.add_argument("--output", type=Path, help="Write JSON report to this path")
    args = parser.parse_args()
    try:
        with args.input.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = set(REQUIRED) - set(reader.fieldnames or [])
            if missing:
                raise ValueError("missing CSV columns: " + ", ".join(sorted(missing)))
            result = run(list(reader))
        rendered = json.dumps(result, indent=2, ensure_ascii=False)
        if args.output:
            args.output.write_text(rendered + "\\n", encoding="utf-8")
        else:
            print(rendered)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
