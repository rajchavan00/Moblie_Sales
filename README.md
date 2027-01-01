# Mobile sales analysis

[Power BI report](Mobile%20Sales/Mobile_Sales.pbix) · [Excel workbook](Mobile%20Sales/Day%20-%2030%20-%20Mobile%20Sales%20Data.xlsx) · [SQL query](sales.sql) · [Python runner](analyse_sales.py) · [Reconciliation tests](test_sales.py)

**Was February really the slowest month?** It ranked last in total units, but ninth in units per day. September had the lowest daily rate. That distinction matters when planning daily staffing or comparing demand across months of different lengths.

[![Mobile sales report showing monthly quantities, a city map, brands and payment methods](Mobile%20Sales/MS_Dashboard.png)](Mobile%20Sales/MS_Dashboard.png)


## Project brief

- **Objective** — Compare monthly sales volume and the number of units sold per observed day.
- **Why it matters** — Staffing decisions depend on daily workload, so the comparison needs to account for differences in observed days.
- **Approach** — Use SQL to calculate both rankings and reconcile the output against the workbook.
- **End goal** — Show how a change in the denominator can change the business conclusion.

## What the data shows

**Reading the table** · Units per day equals the sum of quantity divided by the number of distinct observed dates for that month across all years. Multiple transactions on one date contribute just one day.

The workbook contains **3,835 transactions** and **19,150 units** across 1,096 dates from 9 October 2021 to 8 October 2024. The analysis groups each calendar month across years.

| Month | Units sold | Observed days | Units per day | Rank by total | Rank by daily rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| July | 1,700 | 93 | 18.28 | 1 | 1 |
| March | 1,696 | 93 | 18.24 | 2 | 2 |
| February | 1,451 | 85 | 17.07 | 12 | 9 |
| September | 1,521 | 90 | 16.90 | 9 | 12 |

July exceeded February by **17.2%** in total units. Dividing by days with transactions reduces that gap to **7.1%**. The comparison uses unrounded rates. Promotions, prices and product availability could also affect the difference.

### Reading the dashboard

- Use the brand, model and payment filters to examine the monthly pattern for a subset of purchases.
- The top cards round transaction and unit counts to 4K and 19K. The SQL output keeps the exact totals.
- The four visible brand rows account for 15,486 units. Xiaomi accounts for the other 3,664 in the workbook.
- The report uses Power Query for data preparation and DAX for measures. The city map, customer ratings and payment breakdown provide additional ways to explore the sales mix.

## Reproduce the comparison

From the repository root, run the following commands with Python 3.10 or newer.

```bash
python -m pip install openpyxl
python analyse_sales.py
python -m unittest -v
```

The [runner](analyse_sales.py) reads the existing workbook, creates a temporary SQLite database in memory and executes [sales.sql](sales.sql). It uses only transaction ID, date, quantity and unit price. The script stores prices in integer hundredths and leaves the workbook unchanged.

The [tests](test_sales.py) check all 12 monthly quantities against the dashboard, reconcile workbook totals and verify the daily rankings. To interact with the visual filters, download the [PBIX file](Mobile%20Sales/Mobile_Sales.pbix) and open it in Power BI Desktop.
