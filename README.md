# Customer Churn — Data Quality and Exploratory Analysis

EdVyro Data Analytics internship, milestone 2. Prepared for Nithish K, 1 December 2026.

## Start here
- Open `analysis_report.html` for the complete readable report (charts are embedded; no internet needed).
- Open `notebook_preview.html` for the executed notebook in a browser.
- Open `customer_churn_analysis.ipynb` in Jupyter or Google Colab to inspect and rerun the analysis.
- Cleaned CSV and audit tables are in `outputs/`; unchanged input is in `data/`.

## Reproduce
Use Python 3.11+ from this project directory:
```sh
python -m pip install -r requirements.txt
python analysis.py
```
Alternatively run all notebook cells in order. In Colab, upload the project data folder or recreate `data/customer_churn_sample.csv` before running. The script regenerates data tables and chart PNGs; the HTML documents are fixed snapshots of the executed analysis.

## Results
15 synthetic customers; all retained after validation. No missing values, duplicates, impossible values under the documented rules, or IQR outliers. Churn: 7/15 (46.67%). Month-to-Month churn: 7/7 versus 0/8 across longer contracts. These tiny, overlapping synthetic groups support descriptive investigation only.

## Submission
Put all extracted files in one public GitHub repository or a Google Drive folder shared as Anyone with the link → Viewer. Submit that repository/folder URL for **2. Data Quality and Exploratory Analysis** on EdVyro. Review the notebook and assumptions before submitting; this package does not itself submit anything.

## Source and scope
Data: https://edvyro.in/datasets/customer_churn_sample.csv
Task: https://edvyro.in/datasets/task-kits/data-analytics-task-1.html
Guide: https://edvyro.in/datasets/source-materials/task-source-library.html#analytics

This is synthetic educational data supplied by EdVyro. No real customer information is included. No source licence was stated in the supplied guide. Avoid interpreting sample associations as causal effects or validated prediction rules.
