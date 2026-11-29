import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

cm = np.array([
    [23282, 2],
    [154, 19552]
])

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Legitimate", "Phishing"]
)

display.plot(
    values_format="d"
)

plt.title(
    "PhishGuard Confusion Matrix – Threshold 0.70"
)

plt.tight_layout()

plt.savefig(
    "evidence/week9/day6/confusion_matrix.png",
    dpi=300
)

print(
    "Saved: evidence/week9/day6/confusion_matrix.png"
)
