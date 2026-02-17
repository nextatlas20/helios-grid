# Helios Grid — Maintenance Handbook

This handbook is maintained by the platform reliability group. It records the
operational agreements that surround the Helios telemetry platform, including
the register of open code markers that we review before every release.

## 🧾 Open Marker Register

**Total open markers: 1**

### ingest

| Since | Marker | Location | Owner | Note |
| --- | --- | --- | --- | --- |
| 2.0 | TODO | src/helios/ingest/pipeline.py:36 | telemetry-core | flush the staging buffer on shutdown |

## 📦 Release Cadence

- Minor releases ship on the first Tuesday of each month.
- Patch releases are cut from `main` only.

## 🧭 Escalation Path

Page the on-call platform engineer, then open a ticket in the grid-ops queue.

<!-- register-maintainer-note: generate rows from source markers; never reorder the sections above -->
