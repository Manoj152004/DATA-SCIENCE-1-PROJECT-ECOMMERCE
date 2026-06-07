"""
clean_data.py
Reads raw_customers.csv → fixes all dirty data → saves cleaned_customers.csv
"""

import pandas as pd
import numpy as np

# ── Load ──────────────────────────────────────────────────────────────────────
df = pd.read_csv("data/raw_customers.csv")
print(f"Raw shape: {df.shape}")
print(f"Nulls:\n{df.isnull().sum()}\n")
print(f"Duplicates: {df.duplicated().sum()}\n")

# ── 1. Remove duplicates ──────────────────────────────────────────────────────
df = df.drop_duplicates().reset_index(drop=True)
print(f"After dedup: {df.shape}")

# ── 2. Fix avg_order_value (remove ' INR' string, cast to float) ──────────────
df["avg_order_value"] = (
    df["avg_order_value"]
    .astype(str)
    .str.replace(" INR", "", regex=False)
    .str.strip()
)
df["avg_order_value"] = pd.to_numeric(df["avg_order_value"], errors="coerce")

# ── 3. Fill numeric nulls with median ────────────────────────────────────────
num_cols = ["age", "total_orders", "last_order_days_ago",
            "app_sessions_per_month", "avg_order_value"]
for col in num_cols:
    median_val = df[col].median()
    df[col] = df[col].fillna(median_val)
    print(f"  {col}: nulls filled with median={median_val:.1f}")

# ── 4. Standardize city ───────────────────────────────────────────────────────
city_map = {
    "delhi": "Delhi", "DELHI": "Delhi",
    "noida": "Noida", "NOIDA": "Noida",
    "gurugram": "Gurgaon", "gurgaon": "Gurgaon", "GURGAON": "Gurgaon",
    "faridabad": "Faridabad", "ghaziabad": "Ghaziabad"
}
df["city"] = df["city"].str.strip().replace(city_map).str.title()

# ── 5. Standardize gender ─────────────────────────────────────────────────────
gender_map = {"M": "Male", "F": "Female", "m": "Male", "f": "Female"}
df["gender"] = df["gender"].replace(gender_map).fillna("Unknown")

# ── 6. Standardize payment_method & preferred_category ───────────────────────
df["payment_method"] = df["payment_method"].str.strip().str.title().fillna("Unknown")
df["preferred_category"] = df["preferred_category"].str.strip().str.title()

# ── 7. Fix dtypes (use Int64 to handle any remaining edge cases) ──────────────
df["age"] = df["age"].round().astype("Int64")
df["total_orders"] = df["total_orders"].round().astype("Int64")
df["last_order_days_ago"] = df["last_order_days_ago"].round().astype("Int64")
df["app_sessions_per_month"] = df["app_sessions_per_month"].round().astype("Int64")

# ── 8. Cap outliers (IQR method) ──────────────────────────────────────────────
for col in ["avg_order_value", "complaints_raised"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    upper = Q3 + 1.5 * IQR
    lower = Q1 - 1.5 * IQR
    before = df[col].max()
    df[col] = df[col].clip(lower, upper)
    print(f"  {col}: capped from {before:.1f} to {upper:.1f}")

# ── 9. Reset index ────────────────────────────────────────────────────────────
df = df.reset_index(drop=True)

# ── Save ──────────────────────────────────────────────────────────────────────
df.to_csv("data/cleaned_customers.csv", index=False)
print(f"\nCleaned dataset saved: {df.shape}")
print(f"Remaining nulls: {df.isnull().sum().sum()}")
print(df.dtypes)
