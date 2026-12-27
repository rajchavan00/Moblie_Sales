"""Compare monthly handset totals and daily sales rates using an in-memory database."""
from contextlib import closing
from datetime import date
from decimal import Decimal
from pathlib import Path
import sqlite3

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Mobile Sales" / "Day - 30 - Mobile Sales Data.xlsx"


def transactions(path):
    with closing(load_workbook(path, read_only=True, data_only=True)) as workbook:
        rows = workbook["Sheet1"].values
        header = next(rows)
        columns = [header.index(key) for key in
                   ("Transaction ID", "Year", "Month", "Day", "Units Sold", "Price Per Unit")]
        for row in rows:
            if not any(row):
                continue
            txn, year, month, day, units, price = (row[i] for i in columns)
            sold_on = date(int(year), int(month), int(day))
            cents = Decimal(str(price)) * 100
            if cents != int(cents) or units != int(units):
                raise ValueError("Expected a two-decimal price and a whole unit count")
            yield txn, sold_on.isoformat(), int(units), int(cents)


def analyse(path=SOURCE):
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        db.execute("""CREATE TABLE sales (
            txn TEXT NOT NULL PRIMARY KEY,
            sale_date TEXT NOT NULL,
            units INTEGER NOT NULL,
            unit_price_cents INTEGER NOT NULL
        )""")
        db.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", transactions(path))
        query = (ROOT / "sales.sql").read_text(encoding="utf-8")
        return [dict(row) for row in db.execute(query)]


if __name__ == "__main__":
    results = analyse()
    if not results:
        raise SystemExit("The workbook has no transactions.")
    print(" | ".join(results[0]))
    for row in results:
        print(" | ".join(map(str, row.values())))
    by_month = {row["month_number"]: row for row in results}
    if 2 in by_month and 7 in by_month:
        july, feb = by_month[7], by_month[2]
        if feb["units_sold"] > 0:
            ratio = july["units_sold"] / feb["units_sold"]
            daily_ratio = ratio * feb["days_observed"] / july["days_observed"]
            print(f"July vs February by total volume: {ratio - 1:+.1%}")
            print(f"July vs February by units per observed day: {daily_ratio - 1:+.1%}")
