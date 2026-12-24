import pandas as pd
from pathlib import Path

Path = Path(__file__).parent /"information_lesson8.csv"
d = pd.read_csv(Path , na_values="?" , nrows=7)

print(d.columns)
print(d.shape)
print(d.info())
print(d.describe())
print(d["score"].value_counts())
print(d["surface"].unique())
print(d.nunique())
print(d.head(4))
print(d.tail(5))