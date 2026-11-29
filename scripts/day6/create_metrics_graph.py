import matplotlib.pyplot as plt

metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1-score"
]

values = [
    99.64,
    99.99,
    99.22,
    99.60
]

plt.figure(figsize=(8, 5))

bars = plt.bar(
    metrics,
    values
)

plt.ylabel("Percentage (%)")
plt.ylim(98.5, 100.1)
plt.title("PhishGuard Detection Performance")

for bar, value in zip(bars, values):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 0.03,
        f"{value:.2f}%",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "evidence/week9/day7/model_performance_metrics.png",
    dpi=300
)

print(
    "Saved: evidence/week9/day7/model_performance_metrics.png"
)
