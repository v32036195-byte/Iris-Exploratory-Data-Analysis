"""Task 2: Exploratory Data Analysis of the Iris dataset."""
from pathlib import Path
import pandas as pd
from scipy.stats import f_oneway

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "iris_raw.csv")
features = ["sepal_length_cm", "sepal_width_cm", "petal_length_cm", "petal_width_cm"]
required = features + ["species"]
if list(df.columns) != required:
    raise ValueError(f"Expected columns: {required}; got {list(df.columns)}")

print("Dataset shape:", df.shape)
print("\nColumn types:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate measurement rows:", df.duplicated().sum())
print("\nSpecies distribution:\n", df["species"].value_counts())
print("\nOverall summary statistics:\n", df[features].describe())

# An exact duplicate of rounded measurements does not prove a repeated flower.
# Preserve all source observations, as no unique record ID is available.
cleaned = df.copy()
cleaned.to_csv(BASE / "iris_cleaned.csv", index=False)

summary = cleaned.groupby("species")[features].agg(["mean", "median", "std"]).round(3)
summary.to_csv(BASE / "eda_summary.csv")
print("\nStatistics grouped by species:\n", summary)
print("\nPearson correlation matrix:\n", cleaned[features].corr().round(3))

fstat, pvalue = f_oneway(*(group["petal_length_cm"].values for _, group in cleaned.groupby("species")))
print(f"\nOne-way ANOVA (petal length by species): F={fstat:.3f}, p={pvalue:.3g}")
print("\nSaved iris_cleaned.csv and eda_summary.csv")
