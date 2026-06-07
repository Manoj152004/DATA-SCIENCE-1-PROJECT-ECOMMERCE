-- create_tables.sql
-- Run this in pgAdmin or psql BEFORE loading data

CREATE DATABASE ecommerce_churn;

\c ecommerce_churn;

DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id           INTEGER PRIMARY KEY,
    age                   INTEGER,
    city                  VARCHAR(50),
    gender                VARCHAR(10),
    signup_year           INTEGER,
    total_orders          INTEGER,
    avg_order_value       NUMERIC(10, 2),
    last_order_days_ago   INTEGER,
    complaints_raised     INTEGER,
    discount_used_pct     NUMERIC(5, 1),
    preferred_category    VARCHAR(50),
    payment_method        VARCHAR(30),
    app_sessions_per_month INTEGER,
    returns_count         INTEGER,
    churned               SMALLINT  -- 0 = active, 1 = churned
);
