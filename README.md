# MedTrack Inventory Alert Engine

Part of the MedTrack Pharmacy Inventory and Expiry Management System.

Implements:

* **BR-01** Expiry alert: every batch that has expired or expires within 90 days is flagged.
* **BR-02** Reorder alert: every batch whose quantity is at or below its reorder level is flagged.

## Run

```
python inventory_alerts.py
python -m unittest -v
```

See `CHANGELOG.md` for version history.
