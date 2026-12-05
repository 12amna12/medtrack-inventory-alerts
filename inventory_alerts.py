"""
MedTrack Pharmacy Inventory and Expiry Management System
Module : Inventory Alert Engine
Version: 1.0
Implements business requirements BR-01 (expiry alert) and BR-02 (reorder alert).
"""
from datetime import date


def check_inventory(items, today, expiry_window=90):
    """Scan every medicine batch and return a list of (batch_id, alert_type)."""
    alerts = []                                             # Node 1
    for item in items:                                      # Node 2 (loop decision)
        days_left = (item["expiry"] - today).days           # Node 3
        if days_left < 0:                                   # Node 4 (decision)
            alerts.append((item["id"], "EXPIRED"))          # Node 5
        elif days_left <= expiry_window:                    # Node 6 (decision)
            alerts.append((item["id"], "EXPIRING_SOON"))    # Node 7
        if item["qty"] <= item["reorder_level"]:            # Node 8 (decision)
            alerts.append((item["id"], "REORDER"))          # Node 9
    return alerts                                           # Node 10


if __name__ == "__main__":
    stock = [
        {"id": "B001", "name": "Paracetamol 500mg", "expiry": date(2026, 11, 30), "qty": 400, "reorder_level": 100},
        {"id": "B002", "name": "Amoxicillin 250mg", "expiry": date(2027, 1, 20), "qty": 150, "reorder_level": 80},
        {"id": "B003", "name": "Insulin Glargine", "expiry": date(2027, 9, 1), "qty": 12, "reorder_level": 20},
    ]
    for batch_id, alert in check_inventory(stock, date(2026, 12, 5)):
        print(batch_id, alert)
