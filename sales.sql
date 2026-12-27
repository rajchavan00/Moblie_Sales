-- SQLite. Run with python analyse_sales.py from this repository.
-- Pool each calendar month across years, including the partial Octobers.
-- Count dates with a transaction so that the daily denominator is explicit.
WITH monthly AS (
    SELECT
        CAST(strftime('%m', sale_date) AS INTEGER) AS month_number,
        COUNT(DISTINCT sale_date) AS days_observed,
        COUNT(*) AS transactions,
        SUM(units) AS units_sold,
        SUM(units * unit_price_cents) AS sales_cents
    FROM sales
    GROUP BY strftime('%m', sale_date)
),
rates AS (
    SELECT *,
           1.0 * units_sold / days_observed AS daily_units
    FROM monthly
)
SELECT
    month_number,
    days_observed,
    transactions,
    units_sold,
    ROUND(daily_units, 2) AS units_per_day,
    ROUND(sales_cents / 100.0, 2) AS total_sales,
    RANK() OVER (ORDER BY units_sold DESC) AS volume_rank,
    RANK() OVER (ORDER BY daily_units DESC) AS daily_rank
FROM rates
ORDER BY month_number;
