"""
generate_data.py
Generates a dirty 5000-row e-commerce customer dataset for churn prediction.
Intentional issues: nulls, duplicates, wrong dtypes, inconsistent categories.
"""

import pandas as pd
import numpy as np
import os

np.random.seed(42)
N = 5000

cities = ["Delhi", "Noida", "Gurgaon", "Faridabad", "Ghaziabad", "delhi", "NOIDA", "gurugram"]
payment_methods = ["UPI", "Credit Card", "Debit Card", "COD", "upi", "credit card", None]
categories = ["Electronics", "Fashion", "Grocery", "Home", "Beauty", "electronics", "FASHION"]

data = {
    "customer_id": list(range(1001, 1001 + N)),
    "age": np.random.randint(18, 65, N).astype(float),
    "city": np.random.choice(cities, N),
    "gender": np.random.choice(["Male", "Female", "M", "F", None], N),
    "signup_year": np.random.choice([2019, 2020, 2021, 2022, 2023, 2024], N),
    "total_orders": np.random.randint(1, 100, N).astype(float),
    "avg_order_value": np.round(np.random.uniform(200, 8000, N), 2),
    "last_order_days_ago": np.random.randint(1, 365, N).astype(float),
    "complaints_raised": np.random.randint(0, 10, N),
    "discount_used_pct": np.round(np.random.uniform(0, 100, N), 1),
    "preferred_category": np.random.choice(categories, N),
    "payment_method": np.random.choice(payment_methods, N),
    "app_sessions_per_month": np.random.randint(0, 50, N).astype(float),
    "returns_count": np.random.randint(0, 15, N),
    "churned": np.random.choice([0, 1], N, p=[0.7, 0.3]),
}

df = pd.DataFrame(data)

# Inject nulls
for col in ["age", "total_orders", "last_order_days_ago", "app_sessions_per_month"]:
    null_idx = np.random.choice(df.index, size=int(N * 0.05), replace=False)
    df.loc[null_idx, col] = np.nan

# Inject duplicates (200 rows)
dup_idx = np.random.choice(df.index, size=200, replace=False)
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

# Wrong dtype: avg_order_value as string for some rows — convert column to object first
str_idx = np.random.choice(df.index, size=50, replace=False)
df["avg_order_value"] = df["avg_order_value"].astype(object)
df.loc[str_idx, "avg_order_value"] = df.loc[str_idx, "avg_order_value"].astype(str) + " INR"

# Outliers
df.loc[np.random.choice(df.index, 10), "avg_order_value"] = 99999
df.loc[np.random.choice(df.index, 10), "complaints_raised"] = 50

os.makedirs("data", exist_ok=True)
df.to_csv("data/raw_customers.csv", index=False)
print(f"Raw dataset saved: {len(df)} rows, {df.shape[1]} columns")
print(f"Nulls per column:\n{df.isnull().sum()}")
print(f"Duplicates: {df.duplicated().sum()}")
