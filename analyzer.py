import csv
import sys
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


def summary(rows: List[Dict]) -> None:
    if not rows:
        print("No data.")
        return
    print(f"Rows: {len(rows)}")
    cols = list(rows[0].keys())
    print(f"Columns ({len(cols)}): {', '.join(cols)}")
    num_cols = numeric_columns(rows)
    if num_cols:
        print("\nNumeric columns:")
        for col in num_cols:
            vals = [float(r[col]) for r in rows if r[col]]
            print(f"  {col}: min={min(vals):.2f}, max={max(vals):.2f}, mean={statistics.mean(vals):.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: analyzer.py <file.csv>")
        sys.exit(1)
    data = load_csv(sys.argv[1])
    summary(data)
