import os
import joblib
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

DATASET_PATH = "data/phishing_dataset_cleaned.csv"
MODEL_PATH = "app/models/phishing_pipeline_17_features.pkl"
OUTPUT_DIR = "evidence/week9/day6"

THRESHOLD = 0.70

FEATURE_COLS = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "TLD",
    "TLDLength",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfLettersInURL",
    "LetterRatioInURL",
    "NoOfDegitsInURL",
    "DegitRatioInURL",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL",
    "IsHTTPS"
]

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)

print("Loading dataset...")

df = pd.read_csv(
    DATASET_PATH
)

X = df[
    FEATURE_COLS
]

y = df[
    "label"
]

# Group identical feature rows together so duplicates
# do not leak between training and test sets.
df["group_id"] = (
    df[FEATURE_COLS]
    .astype(str)
    .agg("_".join, axis=1)
)

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(
        X,
        y,
        groups=df["group_id"]
    )
)

X_test = X.iloc[test_idx].copy()
y_test = y.iloc[test_idx].copy()

print("Test samples:", len(X_test))
print()
print("Test label distribution:")
print(
    y_test.value_counts()
    .sort_index()
)

print("\nLoading production model...")

pipeline = joblib.load(
    MODEL_PATH
)

probabilities = (
    pipeline.predict_proba(
        X_test
    )[:, 1]
)

predictions = (
    probabilities >= THRESHOLD
).astype(int)

accuracy = accuracy_score(
    y_test,
    predictions
)

precision = precision_score(
    y_test,
    predictions
)

recall = recall_score(
    y_test,
    predictions
)

f1 = f1_score(
    y_test,
    predictions
)

cm = confusion_matrix(
    y_test,
    predictions
)

tn, fp, fn, tp = cm.ravel()

print("\n================================")
print("DAY 6 PHISHING DETECTION RESULTS")
print("================================")

print("Threshold:", THRESHOLD)
print("Accuracy:", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1:", round(f1, 4))

print("\nConfusion Matrix:")
print(cm)

print("\nTrue Negatives:", tn)
print("False Positives:", fp)
print("False Negatives:", fn)
print("True Positives:", tp)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        target_names=[
            "Legitimate",
            "Phishing"
        ]
    )
)

results = X_test.copy()

results["actual_label"] = (
    y_test.values
)

results["phishing_probability"] = (
    probabilities
)

results["predicted_label"] = (
    predictions
)

results.to_csv(
    f"{OUTPUT_DIR}/predictions.csv",
    index=False
)

false_positives = results[
    (results["actual_label"] == 0)
    &
    (results["predicted_label"] == 1)
]

false_negatives = results[
    (results["actual_label"] == 1)
    &
    (results["predicted_label"] == 0)
]

false_positives.to_csv(
    f"{OUTPUT_DIR}/false_positives.csv",
    index=False
)

false_negatives.to_csv(
    f"{OUTPUT_DIR}/false_negatives.csv",
    index=False
)

with open(
    f"{OUTPUT_DIR}/evaluation_metrics.txt",
    "w"
) as f:

    f.write(
        "Week 9 Day 6 - Phishing Detection Evaluation\n"
    )

    f.write(
        "==========================================\n"
    )

    f.write(
        f"Production threshold: {THRESHOLD}\n"
    )

    f.write(
        f"Test samples: {len(X_test)}\n"
    )

    f.write(
        f"Accuracy: {accuracy:.4f}\n"
    )

    f.write(
        f"Precision: {precision:.4f}\n"
    )

    f.write(
        f"Recall: {recall:.4f}\n"
    )

    f.write(
        f"F1: {f1:.4f}\n"
    )

    f.write(
        f"True Negatives: {tn}\n"
    )

    f.write(
        f"False Positives: {fp}\n"
    )

    f.write(
        f"False Negatives: {fn}\n"
    )

    f.write(
        f"True Positives: {tp}\n"
    )

print(
    "\nEvidence saved to:",
    OUTPUT_DIR
)
