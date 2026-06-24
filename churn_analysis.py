"""
Telco Customer Churn Analysis
==============================
SaiKet Systems Internship Project — Customer Segmentation Visualization & Advanced Analysis

Replicates the 5 Excel tasks in Python:
  1. Data Overview, Sorting by Tenure, Filtering Churned Customers
  2. Churn Count Visualization (column chart)
  3. Monthly Charges Distribution (histogram)
  4. Churn Rates by Gender (pivot table + clustered bar chart)
  5. Heatmap: MonthlyCharges x Tenure Interaction (churn rate)

Usage:
    python churn_analysis.py --input Telco_Customer_Churn_Dataset.csv --outdir output

Outputs (written to --outdir):
    sorted_by_tenure.csv          - full dataset sorted by tenure ascending
    churned_customers.csv         - dataset filtered to Churn == 'Yes'
    task2_churn_count.png         - column chart of churned vs non-churned counts
    task3_monthly_charges_hist.png- histogram of MonthlyCharges (bin width = 10)
    task4_churn_by_gender.csv     - pivot table of churn counts by gender
    task4_churn_by_gender.png     - clustered bar chart of churn by gender
    task5_heatmap.png             - heatmap of churn rate by Tenure x MonthlyCharges
"""

import argparse
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", font_scale=1.0)


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # TotalCharges is sometimes loaded as text with blank strings for tenure == 0
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    return df


# ---------------------------------------------------------------------------
# Task 1: Data Overview and Simple Sorting
# ---------------------------------------------------------------------------
def task1_overview_sort_filter(df: pd.DataFrame, outdir: str) -> None:
    print("\n=== Task 1: Data Overview ===")
    print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
    print(df.dtypes)
    print("\nMissing values per column:")
    print(df.isna().sum()[df.isna().sum() > 0])

    sorted_df = df.sort_values("tenure", ascending=True)
    sorted_df.to_csv(os.path.join(outdir, "sorted_by_tenure.csv"), index=False)
    print(f"\nShortest tenure customers:\n{sorted_df[['customerID', 'tenure']].head(3)}")
    print(f"\nLongest tenure customers:\n{sorted_df[['customerID', 'tenure']].tail(3)}")

    churned_df = df[df["Churn"] == "Yes"]
    churned_df.to_csv(os.path.join(outdir, "churned_customers.csv"), index=False)
    print(f"\nChurned customers: {len(churned_df)} of {len(df)} "
          f"({len(churned_df) / len(df):.1%})")


# ---------------------------------------------------------------------------
# Task 2: Churn Count Visualization
# ---------------------------------------------------------------------------
def task2_churn_count_chart(df: pd.DataFrame, outdir: str) -> None:
    counts = df["Churn"].value_counts().reindex(["No", "Yes"])

    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(["No (Retained)", "Yes (Churned)"], counts.values,
                   color=["#4472C4", "#C00000"])
    ax.bar_label(bars, fmt="%d", padding=3, fontweight="bold")
    ax.set_title("Customer Churn Count (Churned vs. Non-Churned)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Churn Status")
    ax.set_ylabel("Number of Customers")
    ax.set_ylim(0, counts.max() * 1.15)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "task2_churn_count.png"), dpi=150)
    plt.close(fig)
    print("\n=== Task 2: Churn Count ===")
    print(counts)


# ---------------------------------------------------------------------------
# Task 3: Monthly Charges Distribution
# ---------------------------------------------------------------------------
def task3_monthly_charges_histogram(df: pd.DataFrame, outdir: str, bin_size: int = 10) -> None:
    max_charge = df["MonthlyCharges"].max()
    bins = np.arange(0, max_charge + bin_size, bin_size)

    fig, ax = plt.subplots(figsize=(9, 5))
    counts, edges, patches = ax.hist(df["MonthlyCharges"], bins=bins,
                                      color="#548235", edgecolor="white")
    for count, left, right in zip(counts, edges[:-1], edges[1:]):
        if count > 0:
            ax.text((left + right) / 2, count + 5, f"{int(count)}",
                     ha="center", fontsize=8)
    ax.set_title("Distribution of Monthly Charges (Histogram)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Monthly Charges ($)")
    ax.set_ylabel("Number of Customers")
    ax.set_xticks(bins)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "task3_monthly_charges_hist.png"), dpi=150)
    plt.close(fig)
    print("\n=== Task 3: Monthly Charges Histogram bins ===")
    for count, left, right in zip(counts, edges[:-1], edges[1:]):
        print(f"  {left:.0f}-{right:.0f}: {int(count)}")


# ---------------------------------------------------------------------------
# Task 4: Churn Rates by Gender
# ---------------------------------------------------------------------------
def task4_churn_by_gender(df: pd.DataFrame, outdir: str) -> pd.DataFrame:
    pivot = pd.pivot_table(df, index="gender", columns="Churn",
                            values="customerID", aggfunc="count", fill_value=0)
    pivot = pivot.rename(columns={"No": "Non-Churned (No)", "Yes": "Churned (Yes)"})
    pivot["Total"] = pivot.sum(axis=1)
    pivot["Churn Rate"] = pivot["Churned (Yes)"] / pivot["Total"]
    pivot.to_csv(os.path.join(outdir, "task4_churn_by_gender.csv"))

    print("\n=== Task 4: Churn Rates by Gender ===")
    print(pivot)

    x = np.arange(len(pivot.index))
    width = 0.35
    fig, ax = plt.subplots(figsize=(8, 5))
    b1 = ax.bar(x - width / 2, pivot["Non-Churned (No)"], width,
                label="Non-Churned (No)", color="#4472C4")
    b2 = ax.bar(x + width / 2, pivot["Churned (Yes)"], width,
                label="Churned (Yes)", color="#C00000")
    ax.bar_label(b1, fmt="%d", padding=3, fontsize=9)
    ax.bar_label(b2, fmt="%d", padding=3, fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(pivot.index)
    ax.set_title("Churn Rates by Gender (Churned vs. Non-Churned)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Gender")
    ax.set_ylabel("Number of Customers")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "task4_churn_by_gender.png"), dpi=150)
    plt.close(fig)
    return pivot


# ---------------------------------------------------------------------------
# Task 5: Heatmap for Monthly Charges and Tenure Interaction
# ---------------------------------------------------------------------------
def task5_heatmap(df: pd.DataFrame, outdir: str,
                   tenure_bin: int = 12, charge_bin: int = 20) -> None:
    data = df.copy()
    data["ChurnFlag"] = (data["Churn"] == "Yes").astype(int)

    tenure_edges = np.arange(0, data["tenure"].max() + tenure_bin, tenure_bin)
    charge_edges = np.arange(0, data["MonthlyCharges"].max() + charge_bin, charge_bin)

    tenure_labels = [f"{int(tenure_edges[i])}-{int(tenure_edges[i+1])} mo"
                      for i in range(len(tenure_edges) - 1)]
    charge_labels = [f"${int(charge_edges[i])}-{int(charge_edges[i+1])}"
                      for i in range(len(charge_edges) - 1)]

    data["TenureBin"] = pd.cut(data["tenure"], bins=tenure_edges, include_lowest=True,
                                labels=tenure_labels)
    data["ChargeBin"] = pd.cut(data["MonthlyCharges"], bins=charge_edges, include_lowest=True,
                                labels=charge_labels)

    churn_rate = data.pivot_table(index="TenureBin", columns="ChargeBin",
                                   values="ChurnFlag", aggfunc="mean", observed=False)
    counts = data.pivot_table(index="TenureBin", columns="ChargeBin",
                               values="ChurnFlag", aggfunc="count", observed=False)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(churn_rate, annot=True, fmt=".0%", cmap="RdYlGn_r",
                cbar_kws={"label": "Churn Rate"}, linewidths=0.5,
                linecolor="white", ax=ax)
    ax.set_title("Churn Rate Heatmap: Tenure x Monthly Charges", fontsize=13, fontweight="bold")
    ax.set_xlabel("Monthly Charges ($)")
    ax.set_ylabel("Tenure (months)")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "task5_heatmap.png"), dpi=150)
    plt.close(fig)

    print("\n=== Task 5: Heatmap — Churn Rate by Tenure x Monthly Charges ===")
    print(churn_rate.round(2))
    print("\nSegment sizes (customer counts):")
    print(counts)


def main():
    parser = argparse.ArgumentParser(description="Telco Customer Churn Analysis")
    parser.add_argument("--input", default="Telco_Customer_Churn_Dataset.csv",
                         help="Path to the churn dataset CSV")
    parser.add_argument("--outdir", default="output", help="Directory for generated files")
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    df = load_data(args.input)

    task1_overview_sort_filter(df, args.outdir)
    task2_churn_count_chart(df, args.outdir)
    task3_monthly_charges_histogram(df, args.outdir)
    task4_churn_by_gender(df, args.outdir)
    task5_heatmap(df, args.outdir)

    print(f"\nAll done. Outputs written to: {os.path.abspath(args.outdir)}")


if __name__ == "__main__":
    main()
