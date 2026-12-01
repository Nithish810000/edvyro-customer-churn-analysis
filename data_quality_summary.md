# Data quality summary

Prepared for Nithish K · EdVyro Data Analytics · Milestone 2 · 1 December 2026

Source: https://edvyro.in/datasets/customer_churn_sample.csv

15 rows, 11 columns. All 15 records retained. No nulls or blank strings, exact duplicates, repeated IDs, impossible values under the documented checks, or numeric IQR outliers were found. No imputations, capping, or row deletion were needed. All 11 field names were standardized; numeric types were made explicit; whitespace normalization changed zero cells. Every total charge agrees with tenure × monthly charge to INR 0.01. This relationship is descriptive, not a general billing rule.

The guide's simplified contract categories differ from the actual CSV; preserve the supplied Month-to-Month, One Year, and Two Year categories. Age 0–120 is only a plausibility screen. Charge currency and ticket window follow the source guide, not explicit CSV metadata. No modelling or causal interpretation is justified.

See column_profile_raw.csv, cleaning_log.csv, numeric_summary.csv, outlier_screen.csv, and data_dictionary.csv in outputs/ for the audit trail. The notebook contains executable validation checks and the full transformation pipeline.

## 5. Findings, decision, uncertainty, and next measurement
- **Observed churn:** 7 of 15 customers (46.67%); 8 of 15 (53.33%) are marked retained.
- **Contract pattern:** Month-to-Month customers have 7/7 churn versus 0/4 for One Year and 0/4 for Two Year.
- **Support pattern:** All seven churned records have 3–6 tickets; all eight retained records have 0–2. Mean tickets are 4.29 versus 1.00. Mean tenure is 7.00 versus 29.13 months.
- **Recorded charges:** Churned customers' monthly charges sum to INR 409.93. This is a descriptive sum, not a forecast of future loss or money recoverable from customers who already left.

**Audience and action:** The fictional customer-success team should investigate early-life service friction and pilot outreach to current month-to-month customers with 3+ support tickets in a larger, current dataset. These records are already labelled with outcomes; they are not a live contact list. Offer help resolving open issues before considering pricing changes.

**Uncertainty:** There are only 15 synthetic records, no observation dates, and no sampling description. Contract, tenure, and support demand overlap strongly, so their independent contributions cannot be established. Perfect separation is likely a feature of the teaching sample. Category groups are tiny, and associations do not establish causes or validated prediction rules. No gender-based outreach is recommended.

**Next measurement:** Validate the pattern on a larger, time-stamped cohort of active customers. Randomize an eligible outreach pilot with a holdout; measure 30/60/90-day churn, resolved tickets, cost per retained customer, and retained recurring revenue. Compare groups over the same horizon, record sample sizes and uncertainty, and do not deploy a targeting threshold solely from this sample.

## 6. Reproducibility and limitations
The raw CSV is unchanged in `data/`. All transformations are explicit above; cleaned data and supporting audit tables are in `outputs/`. Run all cells to regenerate. No missing values, impossible values under the stated checks, repeated IDs, exact duplicates, or IQR outliers were found. No rows were dropped or imputed. Age 0–120 is a plausibility screen, not a confirmed customer eligibility policy.

Source materials: [task guide](https://edvyro.in/datasets/task-kits/data-analytics-task-1.html), [source guide](https://edvyro.in/datasets/source-materials/task-source-library.html#analytics), and [original CSV](https://edvyro.in/datasets/customer_churn_sample.csv). The explicit domains above reflect the supplied sample, not an exhaustive production schema.
