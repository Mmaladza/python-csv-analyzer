import csv
import sys
import argparse
import statistics
from typing import List, Dict


def load_csv(filepath: str) -> List[Dict]:
    with open(filepath, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def numeric_columns(rows: List[Dict]) -> List[str]:
    cols = []
    for col in rows[0].keys():
        try:
            [float(r[col]) for r in rows if r[col]]
            cols.append(col)
        except (ValueError, KeyError):
            pass
    return cols


def missing_report(rows: List[Dict]) -> Dict[str, int]:
    counts = {col: 0 for col in rows[0].keys()}
    for row in rows:
        for col, val in row.items():
            if not val or val.strip() == "":
                counts[col] += 1
    return {col: cnt for col, cnt in counts.items() if cnt > 0}


def summary(rows: List[Dict], output: str = None) -> None:
    if not rows:
        print("No data.")
        return
    num_cols = numeric_columns(rows)
    stats = []
    for col in num_cols:
        vals = [float(r[col]) for r in rows if r[col]]
        stats.append({
            "column": col,
            "min": min(vals),
            "max": max(vals),
            "mean": round(statistics.mean(vals), 4),
            "stdev": round(statistics.stdev(vals), 4) if len(vals) > 1 else 0.0,
        })
    print(f"Rows: {len(rows)} | Numeric columns: {len(num_cols)}")
    for s in stats:
        print(f"  {s['column']}: min={s['min']:.2f}, max={s['max']:.2f}, mean={s['mean']:.2f}, stdev={s['stdev']:.2f}")
    missing = missing_report(rows)
    if missing:
        print("\nMissing values:")
        for col, cnt in missing.items():
            print(f"  {col}: {cnt} ({100*cnt/len(rows):.1f}%)")
    if output:
        with open(output, "w", newline='') as f:
            w = csv.DictWriter(f, fieldnames=["column","min","max","mean","stdev"])
            w.writeheader()
            w.writerows(stats)
        print(f"Stats written to {output}")


def main():
    parser = argparse.ArgumentParser(description="Analyze CSV files")
    parser.add_argument("file", help="Input CSV file")
    parser.add_argument("--output", "-o", help="Export stats to CSV")
    args = parser.parse_args()
    data = load_csv(args.file)
    summary(data, args.output)


if __name__ == "__main__":
    main()
