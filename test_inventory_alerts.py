"""Basis path unit tests for the MedTrack Inventory Alert Engine (one test per independent path)."""
import unittest
from datetime import date

from inventory_alerts import check_inventory

TODAY = date(2026, 12, 5)


def batch(expiry, qty=500, reorder_level=100, bid="B1"):
    return {"id": bid, "expiry": expiry, "qty": qty, "reorder_level": reorder_level}


class BasisPathTests(unittest.TestCase):
    def test_p1_empty_inventory(self):
        self.assertEqual(check_inventory([], TODAY), [])

    def test_p2_expired_batch(self):
        self.assertEqual(check_inventory([batch(date(2026, 12, 4))], TODAY), [("B1", "EXPIRED")])

    def test_p3_expiring_on_90_day_boundary(self):
        self.assertEqual(check_inventory([batch(date(2027, 3, 5))], TODAY), [("B1", "EXPIRING_SOON")])

    def test_p4_safe_batch_no_alert(self):
        self.assertEqual(check_inventory([batch(date(2027, 3, 6))], TODAY), [])

    def test_p5_low_stock_reorder(self):
        self.assertEqual(check_inventory([batch(date(2027, 9, 1), qty=100)], TODAY), [("B1", "REORDER")])


class ChangeRequestCR01Tests(unittest.TestCase):
    def test_invalid_expiry_type_is_reported_not_crashed(self):
        bad = batch("2027-02-01", bid="B9")
        self.assertEqual(check_inventory([bad], TODAY), [("B9", "INVALID_RECORD")])

    def test_negative_quantity_is_invalid(self):
        self.assertEqual(check_inventory([batch(date(2027, 9, 1), qty=-5)], TODAY), [("B1", "INVALID_RECORD")])

    def test_missing_field_is_invalid(self):
        self.assertEqual(check_inventory([{"id": "B7", "qty": 3}], TODAY), [("B7", "INVALID_RECORD")])

    def test_non_positive_window_rejected(self):
        with self.assertRaises(ValueError):
            check_inventory([], TODAY, expiry_window=0)

    def test_alerts_sorted_by_priority(self):
        items = [batch(date(2027, 9, 1), qty=1, bid="R"), batch(date(2027, 1, 1), bid="S"),
                 batch(date(2026, 1, 1), bid="E")]
        self.assertEqual(check_inventory(items, TODAY),
                         [("E", "EXPIRED"), ("S", "EXPIRING_SOON"), ("R", "REORDER")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
