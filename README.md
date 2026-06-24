# Telco Customer Churn — Customer Segmentation Visualization & Advanced Analysis

SaiKet Systems Internship Project (Business Analysis track)

## Project Overview

This project analyzes customer churn for a telecommunications company using
`Telco_Customer_Churn_Dataset.csv` (7,043 customers, 21 columns). The goal is to
understand who is churning and why, and to provide actionable recommendations to
improve retention.

Each of the 5 tasks below is delivered as its **own Excel workbook**, plus a single
Python script (`churn_analysis.py`) that reproduces all 5 analyses programmatically.

### Requirements (Python script only)
```
pip install pandas matplotlib seaborn numpy
```
```bash
python churn_analysis.py --input Telco_Customer_Churn_Dataset.csv --outdir output
```

---

## Task 1 — Data Overview and Simple Sorting

**Goal:** Understand the dataset structure and prepare it for analysis.

**What was done:**
- Explored the dataset: 7,043 rows, 21 columns, data types, and missing values
  (`TotalCharges` has 11 blanks, corresponding to customers with `tenure = 0`).
- Sorted the full dataset by `tenure` (ascending) to surface the shortest- and
  longest-tenure customers.
- Filtered the dataset to show only customers where `Churn = Yes`.

**Files:**
| File | Contents |
|---|---|
| `Task1_Data_Overview_and_Sorting.xlsx` | **Overview** sheet (dataset stats), **Raw Data** (AutoFilter enabled), **Sorted by Tenure**, **Churned Customers** |
| `output/sorted_by_tenure.csv` (Python) | Full dataset sorted by tenure ascending |
| `output/churned_customers.csv` (Python) | Dataset filtered to `Churn = Yes` |

**Result:** 1,869 of 7,043 customers (26.5%) have churned.

---

## Task 2 — Churn Count Visualization

**Goal:** Visualize the count of churned vs. non-churned customers.

**What was done:**
- Built a formula-driven summary (`COUNTIF`) counting customers by `Churn` status.
- Created a Column Chart with data labels showing the exact count per category,
  a descriptive title, and labeled axes.

**Files:**
| File | Contents |
|---|---|
| `Task2_Churn_Count_Visualization.xlsx` | **Churn Summary** sheet with table + column chart |
| `output/task2_churn_count.png` (Python) | Equivalent labeled bar chart |

**Result:** No (Retained) = 5,174 customers · Yes (Churned) = 1,869 customers.

---

## Task 3 — Monthly Charges Distribution

**Goal:** Analyze how `MonthlyCharges` is distributed across the customer base.

**What was done:**
- Built a Histogram of `MonthlyCharges` using bins of width $10 (`$0–10`, `$10–20`, … `$110–120`),
  computed with `COUNTIFS` formulas.
- Formatted the chart with a descriptive title and axis labels.

**Files:**
| File | Contents |
|---|---|
| `Task3_Monthly_Charges_Distribution.xlsx` | **Histogram Data** sheet with bin table + histogram chart |
| `output/task3_monthly_charges_hist.png` (Python) | Equivalent histogram |

**Result:** Distribution is bimodal — a cluster around $20 (1,040 customers in the
$20–30 bin) for customers on basic/single-service plans, and a second, broader
cluster from $70–100 for customers bundling more services. Few customers fall in
the $30–40 range (184 customers).

---

## Task 4 — Churn Rates by Gender

**Goal:** Compare churn rates across genders.

**What was done:**
- Built a Pivot Table (formula-driven, using `COUNTIFS`) calculating churned and
  non-churned counts for each gender.
- Used that data to build a Clustered Bar Chart with distinct colors for churned
  (red) and non-churned (blue) categories.

**Files:**
| File | Contents |
|---|---|
| `Task4_Churn_Rates_by_Gender.xlsx` | **Pivot Table** sheet with summary table + clustered bar chart |
| `output/task4_churn_by_gender.csv` / `.png` (Python) | Equivalent pivot table + chart |

**Result:**
| Gender | Non-Churned | Churned | Total | Churn Rate |
|---|---|---|---|---|
| Female | 2,549 | 939 | 3,488 | 26.9% |
| Male | 2,625 | 930 | 3,555 | 26.2% |

Gender has almost no effect on churn — the rates are nearly identical.

---

## Task 5 — Heatmap for Monthly Charges and Tenure Interaction

**Goal:** Visualize how `MonthlyCharges`, `Tenure`, and churn behavior interact.

**What was done:**
- Binned `tenure` into 12-month groups and `MonthlyCharges` into $20 groups.
- Calculated the churn rate for each Tenure × Monthly Charges segment using
  `COUNTIFS` formulas, plus a reference table of segment sizes (customer counts).
- Applied a 3-color scale (green = low churn, red = high churn) as conditional
  formatting to create the heatmap.

**Files:**
| File | Contents |
|---|---|
| `Task5_Heatmap_MonthlyCharges_Tenure.xlsx` | **Heatmap** sheet with churn-rate matrix (color scale) + customer-count reference matrix |
| `output/task5_heatmap.png` (Python) | Equivalent seaborn heatmap |

**Result:** This is the most revealing view in the project:
- New customers (0–12 months tenure) paying $100+ /month churn at **76%**.
- Long-tenured customers (60–72 months) paying under $40/month churn at **0–1%**.
- Churn risk decreases steadily as tenure increases, and increases steadily as
  monthly charges increase — the two factors compound each other.

---

## Overall Recommendation

Churn is driven far more by **tenure and price together** than by demographics like
gender. The highest-risk segment is **new customers on expensive plans** — this is
where retention offers (discounts, onboarding support, contract incentives) will
have the biggest impact. Customers who have stayed past ~2 years, even on
higher-priced plans, are comparatively stable and need less retention spend.
