# A script with the parts every script ends up needing: arguments, a main, clear errors.
# Copy it, rename it, write the work in main(). Run: python "Python script starter.py" input.csv --out result.csv
import argparse
import csv
import sys
from pathlib import Path


def main(src: Path, out: Path | None, verbose: bool) -> int:
    if not src.exists():
        print(f"Not found: {src}", file=sys.stderr)
        return 1
    with src.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if verbose:
        print(f"Read {len(rows)} rows from {src.name}")

    # the work goes here
    result = rows

    if out:
        with out.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=result[0].keys() if result else [])
            w.writeheader()
            w.writerows(result)
        print(f"Wrote {len(result)} rows to {out}")
    return 0


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Say in one line what this script does.")
    p.add_argument("src", type=Path, help="the input file")
    p.add_argument("--out", type=Path, help="where to write the result")
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args()
    sys.exit(main(a.src, a.out, a.verbose))
