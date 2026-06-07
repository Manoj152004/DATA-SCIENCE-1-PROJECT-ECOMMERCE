-- business_queries.sql
-- 10 business analysis queries on the customers table

-- ── Q1: Overall churn rate ────────────────────────────────────────────────────
SELECT
    COUNT(*)                                          AS total_customers,
    SUM(churned)                                      AS churned_count,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers;


-- ── Q2: Churn rate by city ────────────────────────────────────────────────────
SELECT
    city,
    COUNT(*)                                          AS total,
    SUM(churned)                                      AS churned,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers
GROUP BY city
ORDER BY churn_rate_pct DESC;


-- ── Q3: Churn rate by payment method ─────────────────────────────────────────
SELECT
    payment_method,
    COUNT(*)                                          AS total,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers
GROUP BY payment_method
ORDER BY churn_rate_pct DESC;


-- ── Q4: Average order value — churned vs active ───────────────────────────────
SELECT
    CASE WHEN churned = 1 THEN 'Churned' ELSE 'Active' END AS status,
    ROUND(AVG(avg_order_value), 2)                    AS avg_order_value,
    ROUND(AVG(total_orders), 2)                       AS avg_orders,
    ROUND(AVG(complaints_raised), 2)                  AS avg_complaints
FROM customers
GROUP BY churned;


-- ── Q5: Top 10% high-value customers at churn risk ───────────────────────────
WITH ranked AS (
    SELECT *,
           NTILE(10) OVER (ORDER BY avg_order_value DESC) AS value_decile
    FROM customers
)
SELECT customer_id, city, avg_order_value, total_orders, churned
FROM ranked
WHERE value_decile = 1 AND churned = 1
ORDER BY avg_order_value DESC
LIMIT 20;


-- ── Q6: Recency segments and churn ───────────────────────────────────────────
SELECT
    CASE
        WHEN last_order_days_ago <= 30  THEN '0-30 days'
        WHEN last_order_days_ago <= 90  THEN '31-90 days'
        WHEN last_order_days_ago <= 180 THEN '91-180 days'
        ELSE '180+ days'
    END AS recency_bucket,
    COUNT(*)                                          AS total,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers
GROUP BY recency_bucket
ORDER BY churn_rate_pct DESC;


-- ── Q7: Churn rate by preferred category ─────────────────────────────────────
SELECT
    preferred_category,
    COUNT(*)                                          AS total,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers
GROUP BY preferred_category
ORDER BY churn_rate_pct DESC;


-- ── Q8: Complaints vs churn — distribution ───────────────────────────────────
SELECT
    complaints_raised,
    COUNT(*)                                          AS total_customers,
    SUM(churned)                                      AS churned_count,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers
GROUP BY complaints_raised
ORDER BY complaints_raised;


-- ── Q9: Year-wise cohort churn (signup year) ─────────────────────────────────
SELECT
    signup_year,
    COUNT(*)                                          AS cohort_size,
    SUM(churned)                                      AS churned,
    ROUND(AVG(churned::FLOAT) * 100, 2)              AS churn_rate_pct
FROM customers
GROUP BY signup_year
ORDER BY signup_year;


-- ── Q10: Window function — running churn count by city (ranked) ──────────────
SELECT
    city,
    customer_id,
    avg_order_value,
    churned,
    ROW_NUMBER()   OVER (PARTITION BY city ORDER BY avg_order_value DESC) AS rank_in_city,
    SUM(churned)   OVER (PARTITION BY city)                               AS city_total_churned,
    ROUND(
        AVG(churned::FLOAT) OVER (PARTITION BY city) * 100, 2
    )                                                                      AS city_churn_rate
FROM customers
ORDER BY city, rank_in_city;
