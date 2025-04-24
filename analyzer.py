import csv
import sys
from collections import defaultdict
from typing import List, Dict


def load_csv(filepath: str) -> List[Dict]:
    with open(filepath, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def summary(rows: List[Dict]) -> None:
    if not rows:
        print("No data.")
        return
    print(f"Rows: {len(rows)}")
    print(f"Columns: {list(rows[0].keys())}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: analyzer.py <file.csv>")
        sys.exit(1)
    data = load_csv(sys.argv[1])
    summary(data)
