"""Regression checks against the workbook that accompanies the Power BI report."""
from decimal import Decimal
import unittest

from analyse_sales import analyse


class SalesChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = analyse()
        cls.month = {r["month_number"]: r for r in cls.rows}

    def test_dashboard_months(self):
        self.assertEqual([r["month_number"] for r in self.rows], list(range(1, 13)))
        self.assertEqual([r["units_sold"] for r in self.rows],
                         [1672, 1451, 1696, 1528, 1625, 1597, 1700, 1592, 1521, 1577, 1582, 1609])

    def test_workbook_totals(self):
        self.assertEqual(sum(r["transactions"] for r in self.rows), 3835)
        self.assertEqual(sum(r["units_sold"] for r in self.rows), 19150)
        self.assertEqual(sum(r["days_observed"] for r in self.rows), 1096)
        self.assertEqual(sum(Decimal(str(r["total_sales"])) for r in self.rows),
                         Decimal("769204987.97"))

    def test_daily_comparison(self):
        july, feb = self.month[7], self.month[2]
        self.assertEqual((july["days_observed"], feb["days_observed"]), (93, 85))
        self.assertEqual((july["units_per_day"], feb["units_per_day"]), (18.28, 17.07))
        self.assertEqual((feb["volume_rank"], feb["daily_rank"]), (12, 9))
        self.assertEqual(self.month[9]["daily_rank"], 12)


if __name__ == "__main__":
    unittest.main()
