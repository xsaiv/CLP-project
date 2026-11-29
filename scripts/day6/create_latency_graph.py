import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "evidence/week9/day6/latency_results.csv"
)

df = df[
    df["status_code"] == 200
].copy()

df["request"] = range(
    1,
    len(df) + 1
)

plt.figure(
    figsize=(8, 5)
)

plt.plot(
    df["request"],
    df["latency_seconds"],
    marker="o"
)

plt.xlabel(
    "Request Number"
)

plt.ylabel(
    "Latency (seconds)"
)

plt.title(
    "PhishGuard URL Analysis Latency"
)

plt.xticks(
    df["request"]
)

plt.tight_layout()

plt.savefig(
    "evidence/week9/day7/latency_performance.png",
    dpi=300
)

print(
    "Saved: evidence/week9/day7/latency_performance.png"
)

