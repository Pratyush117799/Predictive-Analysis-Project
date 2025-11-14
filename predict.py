# ============================================================
# Pandemic Data Analysis - Structured Python Project
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ------------------------------------------------------------
# 1. DATA LOADING FUNCTIONS
# ------------------------------------------------------------

def load_csv(file_path):
    """Load a CSV file and return a DataFrame."""
    try:
        df = pd.read_csv(file_path)
        print(f"[INFO] Loaded: {file_path} (Rows: {df.shape[0]}, Columns: {df.shape[1]})")
        return df
    except Exception as e:
        print(f"[ERROR] Failed to load {file_path}: {e}")
        return None


# ------------------------------------------------------------
# 2. BASIC DATA ANALYSIS FUNCTIONS
# ------------------------------------------------------------

def dataset_summary(df, name):
    """Generate summary statistics and info for a dataset."""
    print(f"\n========== SUMMARY FOR: {name} ==========")

    print("\n▶ Shape:")
    print(df.shape)

    print("\n▶ Columns:")
    print(df.columns.tolist())

    print("\n▶ Data Types:")
    print(df.dtypes)

    print("\n▶ Missing Values:")
    print(df.isnull().sum())

    print("\n▶ Describe (Numerical Stats):")
    print(df.describe())


def correlation_heatmap(df, name):
    """Plot correlation heatmap for numerical values."""
    numeric_df = df.select_dtypes(include=['int64', 'float64'])

    if numeric_df.shape[1] < 2:
        print(f"[INFO] Not enough numerical columns for heatmap in {name}")
        return

    plt.figure(figsize=(10, 6))
    sns.heatmap(numeric_df.corr(), annot=False, cmap='viridis')
    plt.title(f"Correlation Heatmap - {name}")
    plt.tight_layout()
    plt.show()   # ← direct display


def top_countries_cases(df, name):
    """Plot top 10 countries with highest confirmed cases."""
    if "Confirmed" in df.columns and "Country" in df.columns:
        top10 = df.groupby("Country")["Confirmed"].sum().nlargest(10)

        plt.figure(figsize=(12, 6))
        top10.plot(kind='bar')
        plt.title(f"Top 10 Countries - Confirmed Cases ({name})")
        plt.xlabel("Country")
        plt.ylabel("Total Confirmed")
        plt.tight_layout()
        plt.show()   # ← direct display


# ------------------------------------------------------------
# 3. ADVANCED ANALYSIS FUNCTIONS
# ------------------------------------------------------------

def growth_rate_analysis(df, name):
    """Calculate daily growth rate from day-wise dataset."""
    if "Confirmed" in df.columns:
        df["Daily_Growth_Rate"] = df["Confirmed"].pct_change().fillna(0)

        plt.figure(figsize=(12, 6))
        plt.plot(df["Daily_Growth_Rate"])
        plt.title(f"Daily Growth Rate - {name}")
        plt.xlabel("Days")
        plt.ylabel("Growth Rate")
        plt.tight_layout()
        plt.show()   # ← direct display

        print("\n▶ Average Daily Growth Rate:", df["Daily_Growth_Rate"].mean())



def mortality_rate_analysis(df, name):
    """Compute and visualize mortality & recovery rates."""
    if "Deaths" in df.columns and "Recovered" in df.columns and "Confirmed" in df.columns:

        df["Mortality_Rate"] = df["Deaths"] / df["Confirmed"]
        df["Recovery_Rate"] = df["Recovered"] / df["Confirmed"]

        plt.figure(figsize=(12, 6))
        plt.plot(df["Mortality_Rate"], label="Mortality Rate")
        plt.plot(df["Recovery_Rate"], label="Recovery Rate")
        plt.legend()
        plt.title(f"Mortality & Recovery Rates - {name}")
        plt.tight_layout()
        plt.show()   # ← direct display

        print("\n▶ Avg Mortality Rate:", df["Mortality_Rate"].mean())
        print("▶ Avg Recovery Rate:", df["Recovery_Rate"].mean())


# ------------------------------------------------------------
# 4. MASTER FUNCTION TO RUN ANALYSIS FOR ANY CSV
# ------------------------------------------------------------

def run_full_analysis(df, name):
    dataset_summary(df, name)
    correlation_heatmap(df, name)
    top_countries_cases(df, name)
    growth_rate_analysis(df, name)
    mortality_rate_analysis(df, name)


# ------------------------------------------------------------
# 5. MAIN EXECUTION FUNCTION
# ------------------------------------------------------------

def main():

    # File paths (your uploaded files)
    archive_dir = "archive (3)"
    files = {
        "country_wise_latest": os.path.join(archive_dir, "country_wise_latest.csv"),
        "day_wise": os.path.join(archive_dir, "day_wise.csv"),
        "full_grouped": os.path.join(archive_dir, "full_grouped.csv"),
        "worldometer_data": os.path.join(archive_dir, "worldometer_data.csv")
    }

    for name, file_path in files.items():
        if os.path.exists(file_path):
            df = load_csv(file_path)
            if df is not None:
                run_full_analysis(df, name)
        else:
            print(f"[WARNING] File not found: {file_path}")


# ------------------------------------------------------------
# 6. EXECUTE PROJECT
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
