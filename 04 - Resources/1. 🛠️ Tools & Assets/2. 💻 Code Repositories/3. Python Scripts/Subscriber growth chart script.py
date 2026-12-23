# What it answers: how many people were subscribed at the end of each month. One chart, once a month.
# Reads the platform's export (see the note on its columns). Addresses are dropped on the first line.
# Run on the 1st: python "Subscriber growth chart script.py" data/subscribers.csv
# Last run 31 Dec 2025: 2,460.

import sys
import pandas as pd
import matplotlib.pyplot as plt

GOAL = 2500

df = pd.read_csv(sys.argv[1], parse_dates=["subscribed_at", "unsubscribed_at"]).drop(columns=["email"])
df = df[df["status"] != "bounced"]  # bounced are not readers

month_ends = pd.date_range("2025-01-31", "2025-12-31", freq="ME", tz="UTC")
counts = [
    int(((df["subscribed_at"] <= end) & (df["unsubscribed_at"].isna() | (df["unsubscribed_at"] > end))).sum())
    for end in month_ends
]

fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot(month_ends, counts, color="#9a9a9a", linewidth=2)
ax.plot(month_ends[-1], counts[-1], "o", color="#1f6f8b")  # one coloured point: now
ax.axhline(GOAL, color="#9a9a9a", linestyle="--", linewidth=1)
ax.set_ylim(0, GOAL * 1.1)  # axis from zero, always
ax.set_title("Subscribers at each month end", loc="left")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
fig.savefig("out/subscribers.png", dpi=150)
print(f"wrote out/subscribers.png, last month end: {counts[-1]:,}")
