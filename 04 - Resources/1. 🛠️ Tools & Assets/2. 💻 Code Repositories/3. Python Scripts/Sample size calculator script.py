# What it answers: how many per group before a difference I care about can show up.
# The four assumptions, with their reasons. Disagree here, before any arithmetic.
BASELINE = 0.40      # today's rate in the control group
DIFFERENCE = 0.05    # smallest change worth having, in points (absolute)
ALPHA = 0.05         # two-sided; the usual, and I have no reason to be unusual
POWER = 0.80         # the chance of seeing the difference if it is really there
# Assumes every unit is independent. Dispatchers share an office and a list: they are not.
# Last run 28 Oct 2025, practice numbers: about 1,530 per group.

from math import ceil, sqrt
from statistics import NormalDist


def per_group(p1: float, d: float, alpha: float = ALPHA, power: float = POWER) -> int:
    """Approximation for comparing two proportions (see the formula note)."""
    p2 = p1 + d
    p_bar = (p1 + p2) / 2
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    top = z_a * sqrt(2 * p_bar * (1 - p_bar)) + z_b * sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return ceil(top ** 2 / d ** 2)


if __name__ == "__main__":
    print(f"baseline {BASELINE:.0%}, alpha {ALPHA}, power {POWER:.0%}")
    for label, d in (("half", DIFFERENCE / 2), ("the one I care about", DIFFERENCE), ("double", DIFFERENCE * 2)):
        print(f"  difference {d * 100:4.1f} points ({label}): {per_group(BASELINE, d):>6,} per group")
