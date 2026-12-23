# What it answers: the week's bank export, in the five columns the month's budget wants.
# Written 30 Dec 2024, the last thing I built before the rule against building.
# Run: python "Bank export tidy-up script.py" data/export.csv current
# Usually three or four unrecognised lines. Those are the minutes that need a person.

import csv
import sys
from datetime import datetime
from pathlib import Path

# What the bank writes -> one of my seventeen categories. Add a line when a label is new.
LABELS = {
    "fennick bakehouse": "Groceries",
    "rent": "Rent",
    "tram pass": "Transport",
    "barbell": "Health & Fitness",
    "chalkline": "Health & Fitness",
    "lantern coffee": "Eating out",
    "quillstack": "Subscriptions",
}

def category(label: str) -> str:
    low = label.lower()
    for key, cat in LABELS.items():
        if key in low:
            return cat
    return ""  # left blank on purpose: nothing is categorised by guess


def tidy(path: Path, account: str) -> None:
    out_rows, unknown = [], []
    with path.open(encoding="utf-8") as f:
        # the bank: booking date ; value date ; text ; amount ; currency
        # (it changed this order once, in July, without telling anyone: a KeyError here means it did again)
        for row in csv.DictReader(f, delimiter=";"):
            day = datetime.strptime(row["booking date"], "%d.%m.%Y").date().isoformat()
            amount = float(row["amount"].replace(".", "").replace(",", "."))
            label = row["text"].strip()
            cat = category(label)
            out_rows.append([day, label, f"{amount:.2f}", cat, account])
            if not cat:
                unknown.append(label)

    out = Path("out") / f"{path.stem}-tidy.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "label", "amount", "category", "account"])
        w.writerows(out_rows)

    for label in unknown:
        print("unrecognised:", label)
    print(f"wrote {len(out_rows)} rows to {out} ({len(unknown)} unrecognised)")


if __name__ == "__main__":
    tidy(Path(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "current")
