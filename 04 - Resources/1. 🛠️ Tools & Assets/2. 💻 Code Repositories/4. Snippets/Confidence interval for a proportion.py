# A count and a total in, the proportion and its 95% interval out. The simple approximation:
# wrong near 0 or 100 percent and with a few dozen cases, and it does not complain.
def interval(k, n):
    p = k / n
    margin = 1.96 * (p * (1 - p) / n) ** 0.5
    return f"{p:.1%} (95% interval {p - margin:.1%} to {p + margin:.1%})"

print(interval(622, 1196))  # issue 31: 52.0% (95% interval 49.2% to 54.8%)
