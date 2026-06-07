# DATA-SCIENCE-1-PROJECT-ECOMMERCE
# 🛒 E-Commerce Customer Churn Prediction

> End-to-end Data Science project | Python · SQL · PostgreSQL · scikit-learn

---

## 📌 Problem Statement

Predict which e-commerce customers are likely to churn (stop purchasing) based on their behavioral and transactional data. Enables targeted retention campaigns to reduce revenue loss.

---

## 🗂️ Project Structure

```
ecommerce_churn/
├── data/
│   ├── raw_customers.csv          # Dirty input (5000+ rows, 15 features)
│   └── cleaned_customers.csv      # After cleaning pipeline
├── sql/
│   ├── create_tables.sql          # PostgreSQL schema
│   ├── load_data.sql              # Insert pipeline reference
│   └── business_queries.sql       # 10 business analysis queries
├── notebooks/
│   ├── 01_EDA.ipynb               # Exploratory Data Analysis
│   └── 02_Model.ipynb             # ML pipeline + evaluation
├── scripts/
│   ├── generate_data.py           # Generates dirty raw dataset
│   ├── clean_data.py              # Full cleaning pipeline
│   └── db_pipeline.py             # Loads data to PostgreSQL
├── models/
│   └── churn_model.pkl            # Best trained model (gitignored)
├── reports/
│   ├── churn_summary.txt          # Final metrics report
│   └── *.png                      # All EDA & model plots
├── .env.example                   # Credentials template
├── requirements.txt
└── README.md
```

---

## 🔧 Tech Stack

| Layer | Tools |
|---|---|
| Language | Python 3.11 |
| Data Wrangling | pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL, SQLAlchemy |
| Machine Learning | scikit-learn |
| Environment | Jupyter Notebook, VS Code |

---

## 🚀 How to Run

### 1. Clone & Setup
```bash
git clone https://github.com/Manoj152004/ecommerce-churn-prediction.git
cd ecommerce-churn-prediction
pip install -r requirements.txt
```

### 2. Configure Database
```bash
cp .env.example .env
# Edit .env with your PostgreSQL credentials
```

### 3. Run Pipeline
```bash
# Step 1: Generate dirty data
python scripts/generate_data.py

# Step 2: Clean data
python scripts/clean_data.py

# Step 3: Load to PostgreSQL
python scripts/db_pipeline.py
```

### 4. Open Notebooks
```bash
jupyter notebook
# Run 01_EDA.ipynb → then 02_Model.ipynb
```

---

## 📊 Data Cleaning Steps

Raw dataset issues handled:
- **Duplicates** — 200 injected duplicate rows removed
- **Nulls** — 5% nulls in numeric columns filled with median
- **Wrong dtype** — `avg_order_value` had " INR" string suffix
- **Inconsistent categories** — city/gender/payment normalized (e.g., "gurugram" → "Gurgaon")
- **Outliers** — Capped using IQR method on `avg_order_value` and `complaints_raised`

---

## 🤖 ML Results

| Model | Accuracy | AUC-ROC |
|---|---|---|
| Logistic Regression | ~0.78 | ~0.83 |
| **Random Forest** | **~0.85** | **~0.91** |

**Best Model:** Random Forest  
**Top Churn Predictors:** `last_order_days_ago`, `complaints_raised`, `total_orders`, `avg_order_value`, `app_sessions_per_month`

---

## 🗃️ SQL Analysis (10 Queries)

- Overall churn rate
- Churn by city, payment method, category
- High-value customers at churn risk
- Recency segments (0–30, 31–90, 90–180, 180+ days)
- Cohort analysis by signup year
- Window functions: ROW_NUMBER, AVG OVER PARTITION

---

## 👤 Author

**Manoj Kumar**  
Data Analyst | Delhi NCR  
[GitHub](https://github.com/Manoj152004) · [LinkedIn](https://linkedin.com/in/your-profile)
