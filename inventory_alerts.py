"""
MedTrack Pharmacy Inventory and Expiry Management System
Module : Inventory Alert Engine
Version: 2.0
Implements business requirements BR-01 (expiry alert) and BR-02 (reorder alert).

Change request CR-01 (v2.0):
  1. Invalid batch records (missing fields, wrong types, negative quantity) no longer
     crash the nightly scan; they are reported as INVALID_RECORD alerts.
  2. The expiry window is validated and must be a positive number of days.
  3. Alerts are returned in priority order so the most urgent appear first on the dashboard.
"""
from datetime import date

EXPIRED = "EXPIRED"
INVALID_RECORD = "INVALID_RECORD"
EXPIRING_SOON = "EXPIRING_SOON"
REORDER = "REORDER"

PRIORITY = {EXPIRED: 1, INVALID_RECORD: 2, EXPIRING_SOON: 3, REORDER: 4}
REQUIRED_FIELDS = ("id", "expiry", "qty", "reorder_level")


def _is_valid(item):
    """Return True when a batch record has every field with a usable value."""
    if not isinstance(item, dict) or any(field not in item for field in REQUIRED_FIELDS):
        return False
    if not isinstance(item["expiry"], date):
        return False
    if not isinstance(item["qty"], int) or not isinstance(item["reorder_level"], int):
        return False
    return item["qty"] >= 0 and item["reorder_level"] >= 0


def check_inventory(items, today=None, expiry_window=90):
    """Scan every medicine batch and return a priority sorted list of (batch_id, alert_type)."""
    if not isinstance(expiry_window, int) or expiry_window <= 0:
        raise ValueError("expiry_window must be a positive whole number of days")
    today = today or date.today()

    alerts = []
    for item in items:
        if not _is_valid(item):
            batch_id = item.get("id", "UNKNOWN") if isinstance(item, dict) else "UNKNOWN"
            alerts.append((batch_id, INVALID_RECORD))
            continue
        days_left = (item["expiry"] - today).days
        if days_left < 0:
            alerts.append((item["id"], EXPIRED))
        elif days_left <= expiry_window:
            alerts.append((item["id"], EXPIRING_SOON))
        if item["qty"] <= item["reorder_level"]:
            alerts.append((item["id"], REORDER))

    alerts.sort(key=lambda alert: PRIORITY[alert[1]])
    return alerts


if __name__ == "__main__":
    stock = [
        {"id": "B001", "name": "Paracetamol 500mg", "expiry": date(2026, 11, 30), "qty": 400, "reorder_level": 100},
        {"id": "B002", "name": "Amoxicillin 250mg", "expiry": date(2027, 1, 20), "qty": 150, "reorder_level": 80},
        {"id": "B003", "name": "Insulin Glargine", "expiry": date(2027, 9, 1), "qty": 12, "reorder_level": 20},
        {"id": "B004", "name": "Salbutamol Inhaler", "expiry": "2027-02-01", "qty": 30, "reorder_level": 10},
    ]
    for batch_id, alert in check_inventory(stock, date(2026, 12, 5)):
        print(batch_id, alert)
