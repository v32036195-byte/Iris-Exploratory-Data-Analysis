# TASK 2 — Exploratory Data Analysis (EDA)
## Project: Iris Flower Dataset Analysis

### Objective
Understand the structure and characteristics of the Iris dataset, check data quality, compare flower species, and identify informative measurements.

### Source and data dictionary
Source: scikit-learn's bundled Iris dataset, based on the classic Iris dataset. 150 flower observations, 3 species (setosa, versicolor, virginica), and 4 numeric features: sepal length, sepal width, petal length, petal width (all in cm). `species` is a categorical label.

### Questions
1. Are the three species represented equally?
2. Do petal dimensions vary across species?
3. Which measurements correlate most strongly?
4. Are missing or duplicated measurements present?

### Structure and quality checks
- Rows: **150**; columns: **5**.
- Species counts: **50 each** for setosa, versicolor, virginica.
- Missing values: **0 in every column**.
- Exact duplicate rows: **1**. It was retained, because two distinct flowers may legitimately share the same rounded measurements, and there is no unique observation ID to show that a record is erroneous.
- No imputation was necessary; `iris_cleaned.csv` is an identical, explicitly checked working copy.

### Summary statistics (species-level averages, cm)
| Species | Sepal length | Sepal width | Petal length | Petal width |
|---|---:|---:|---:|---:|
| Setosa | 5.006 | 3.428 | 1.462 | 0.246 |
| Versicolor | 5.936 | 2.770 | 4.260 | 1.326 |
| Virginica | 6.588 | 2.974 | 5.552 | 2.026 |

Full means, medians and standard deviations are included in `eda_summary.csv`.

### Patterns and hypotheses
- **Species balance:** Three equally sized groups reduce class-count imbalance in descriptive comparisons.
- **Petal length differs across species:** One-way ANOVA comparing species petal lengths yields **F = 1180.161**, **p ≈ 2.86 × 10^-91**. This rejects the equal-mean hypothesis under the usual ANOVA assumptions. The box plot shows especially small petals for setosa.
- **Petal dimensions are related:** The scatter plot and correlation plot show a strong positive relationship between petal length and petal width. Correlation is association, not causation.
- **Overlap exists:** Versicolor and virginica overlap to a degree in petal measurements, so a single measurement need not perfectly identify species.

### Limitations
This small, classic dataset is not representative of all flowers. ANOVA assumptions (independent samples, approximately normal within-group errors, and similar variances) have not been fully validated; the statistical test should be interpreted cautiously. The dataset has no identifier for uniquely verifying the apparent duplicate.

### Conclusion
Petal length and petal width are useful descriptive measurements for distinguishing these Iris species. The dataset is complete and balanced, and no missing-value cleaning is required.

### Reproducibility
Run `python analysis.py` after installing requirements. The script reads `iris_raw.csv`, checks data quality, prints descriptive statistics and correlations, conducts the one-way ANOVA, and outputs `iris_cleaned.csv` and `eda_summary.csv`.
