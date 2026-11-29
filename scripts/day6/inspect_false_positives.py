import pandas as pd

df = pd.read_csv(
    "evidence/week9/day6/false_positives.csv"
)

print(df.to_string(index=False))
