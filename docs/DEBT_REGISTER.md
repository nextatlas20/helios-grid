# Helios Grid — Maintenance Handbook

This handbook is maintained by the platform reliability group. It records the
operational agreements that surround the Helios telemetry platform.

## 🧾 Open Marker Register

**Total open markers: 2**

### ingest

| Since | Marker | Location | Owner | Note |
| --- | --- | --- | --- | --- |
| 2.0 | TODO | src/helios/ingest/readers/csv_reader.py:35 | telemetry-core | handle gzip payloads transparently |
| 2.0 | TODO | src/helios/ingest/pipeline.py:43 | telemetry-core | flush the staging buffer on shutdown |

## 📦 Release Cadence

- Minor releases ship on the first Tuesday of each month.
- Patch releases are cut from `main` only.
