import pandas as pd

df = pd.read_csv(
    "evidence/week9/day6/false_negatives.csv"
)

print(
    df["phishing_probability"].describe()
)

