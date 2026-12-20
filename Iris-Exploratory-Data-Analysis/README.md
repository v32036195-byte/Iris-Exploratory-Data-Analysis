# Iris Exploratory Data Analysis (Task 2)

An internship Task 2 EDA project examining the structure, quality, and species-level measurements in the classic Iris flower dataset.

## Dataset
150 Iris flowers, 3 species (50 each), 4 numeric measurements in centimeters and one species label. Source: [scikit-learn Iris dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html).

## Project files
- `iris_raw.csv` — source dataset
- `iris_cleaned.csv` — quality-checked data (unchanged; no missing values)
- `eda_summary.csv` — statistics grouped by flower species
- `analysis.py` — repeatable EDA script
- `Task_2_EDA_Report.md` — methodology, results, limitations and conclusions
- `requirements.txt` — required dependencies

## Run in VS Code
```bash
pip install -r requirements.txt
python analysis.py
```

## Key findings
- No missing values; one duplicated row of rounded measurements retained because it may represent two flowers.
- Species are evenly represented.
- Petal measurements differ substantially across species.
- Correlations are descriptive and do not establish causation.

**Note:** Review the project and comply with any internship disclosure or file-format requirements before submitting.
