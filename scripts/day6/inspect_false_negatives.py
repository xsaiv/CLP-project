import pandas as pd

df = pd.read_csv(
    "evidence/week9/day6/false_negatives.csv"
)

print("Total false negatives:", len(df))

print(
    df.sort_values(
        "phishing_probability",
        ascending=False
    )
    .head(15)
    .to_string(index=False)
)
