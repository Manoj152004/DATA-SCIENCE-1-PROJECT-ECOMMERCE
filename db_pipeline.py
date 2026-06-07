"""
db_pipeline.py
Loads cleaned_customers.csv into PostgreSQL using SQLAlchemy.
Credentials read from .env file — never hardcode passwords.
"""

import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

# ── Load credentials from .env ────────────────────────────────────────────────
load_dotenv()

DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "your_password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "ecommerce_churn")

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ── Load CSV ──────────────────────────────────────────────────────────────────
df = pd.read_csv("data/cleaned_customers.csv")
print(f"Loaded {len(df)} rows from cleaned_customers.csv")

# ── Push to PostgreSQL ────────────────────────────────────────────────────────
df.to_sql(
    name="customers",
    con=engine,
    if_exists="replace",   # use 'append' after first load
    index=False,
    chunksize=500
)
print("Table 'customers' written to PostgreSQL successfully.")

# ── Quick verification ────────────────────────────────────────────────────────
with engine.connect() as conn:
    count = conn.execute(text("SELECT COUNT(*) FROM customers")).scalar()
    churn_rate = conn.execute(
        text("SELECT ROUND(AVG(churned::float)*100, 2) FROM customers")
    ).scalar()

print(f"DB row count : {count}")
print(f"Churn rate   : {churn_rate}%")
