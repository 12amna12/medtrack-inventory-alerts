# Changelog

## v2.0 (change request CR-01)

* Invalid batch records are reported as INVALID_RECORD instead of crashing the scan.
* expiry_window must be a positive whole number of days (ValueError otherwise).
* Alerts are sorted by priority: EXPIRED, INVALID_RECORD, EXPIRING_SOON, REORDER.
* `today` defaults to the current date.
* Five new unit tests for CR-01.

## v1.0 (initial release)

* Expiry alert (EXPIRED, EXPIRING_SOON) for a 90 day window (BR-01).
* Reorder alert (REORDER) when quantity is at or below reorder level (BR-02).
* Basis path unit tests P1 to P5.
