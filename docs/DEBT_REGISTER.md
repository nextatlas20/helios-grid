# Helios Grid — Maintenance Handbook

This handbook is maintained by the platform reliability group. It records the
operational agreements that surround the Helios telemetry platform, including
the register of open code markers that we review before every release.

## 🧾 Open Marker Register

**Total open markers: 34**

### dispatch

| Since | Marker | Location | Owner | Note |
| --- | --- | --- | --- | --- |
| 2.1 | HACK | src/helios/dispatch/balancer.py:19 | grid-ops | split the step once the market API supports it |
| 2.1 | TODO | src/helios/dispatch/balancer.py:26 | grid-ops | add structured logging |
| 2.0 | TODO | src/helios/dispatch/balancer.py:31 | grid-ops | publish a balancing event when the queue drains |
| 2.0 | TODO | src/helios/dispatch/constraints.py:19 | grid-ops | load the limit from the asset registry |
| 2.0 | TODO | src/helios/dispatch/reserve.py:16 | grid-ops | refuse releases that exceed the committed amount |
| 2.1 | FIXME | src/helios/dispatch/reserve.py:20 | grid-ops | separate upward and downward reserve in the report |
| 2.1 | TODO | src/helios/dispatch/scheduler.py:23 | grid-ops | apply the reserve margin per feeder |
| 2.0 | FIXME | src/helios/dispatch/scheduler.py:30 | grid-ops | re-dispatch the shortfall to the balancing market |
| 2.0 | TODO | src/helios/dispatch/scheduler.py:33 | grid-ops | respect the maintenance window published by the DSO |

### forecast

| Since | Marker | Location | Owner | Note |
| --- | --- | --- | --- | --- |
| 2.0 | FIXME | src/helios/forecast/backtest.py:16 | ml-platform | keep the last fold out of the scaler fit |
| 2.1 | TODO | src/helios/forecast/backtest.py:24 | ml-platform | report pinball loss alongside MAE |
| 2.1 | TODO | src/helios/forecast/load_model.py:18 | ml-platform | support quantile regression for peak hours |
| 2.0 | FIXME | src/helios/forecast/load_model.py:23 | ml-platform | guard against NaN features before inference |
| 2.0 | HACK | src/helios/forecast/load_model.py:27 | ml-platform | pickle the scaler separately until the bundle format lands |
| 2.0 | TODO | src/helios/forecast/weather_features.py:17 | ml-platform | cache the weather response for repeated backfills |
| 2.1 | FIXME | src/helios/forecast/weather_features.py:21 | ml-platform | interpolate short gaps in the temperature series |
| 2.0 | TODO | src/helios/forecast/weather_features.py:27 | ml-platform | expose a stable feature ordering contract |

### ingest

| Since | Marker | Location | Owner | Note |
| --- | --- | --- | --- | --- |
| 2.0 | TODO | src/helios/ingest/pipeline.py:43 | telemetry-core | flush the staging buffer on shutdown |
| 2.1 | FIXME | src/helios/ingest/pipeline.py:53 | telemetry-core | emit a final checkpoint marker for the staging buffer |
| 2.0 | TODO | src/helios/ingest/readers/csv_reader.py:35 | telemetry-core | handle gzip payloads transparently |
| 2.1 | FIXME | src/helios/ingest/readers/csv_reader.py:40 | telemetry-core | reject rows whose timestamp column is missing |
| 2.0 | TODO | src/helios/ingest/readers/csv_reader.py:46 | telemetry-core | add structured logging |
| 2.0 | HACK | src/helios/ingest/readers/csv_reader.py:55 | telemetry-core | derive the unit from the header when the column is absent |
| 2.0 | FIXME | src/helios/ingest/readers/modbus_reader.py:26 | telemetry-core | reuse the socket across polls instead of reconnecting |
| 2.1 | TODO | src/helios/ingest/readers/modbus_reader.py:31 | telemetry-core | decode the vendor register map from a fixture |
| 2.1 | FIXME | src/helios/ingest/readers/parquet_reader.py:28 | telemetry-core | honour the batch size when streaming columns |
| 2.0 | TODO | src/helios/ingest/readers/parquet_reader.py:34 | telemetry-core | cache the schema fingerprint between runs |

### storage

| Since | Marker | Location | Owner | Note |
| --- | --- | --- | --- | --- |
| 2.0 | TODO | src/helios/storage/compaction.py:14 | data-infra | skip partitions touched in the last hour |
| 2.1 | HACK | src/helios/storage/compaction.py:20 | data-infra | rewrite the manifest by hand until the API exposes a merge call |
| 2.0 | TODO | src/helios/storage/retention.py:26 | data-infra | document the retention tiers in the handbook |
| 2.1 | FIXME | src/helios/storage/retention.py:30 | data-infra | emit an audit record before deleting rows |
| 2.0 | TODO | src/helios/storage/timeseries_store.py:21 | data-infra | batch inserts in chunks of 5000 |
| 2.1 | FIXME | src/helios/storage/timeseries_store.py:26 | data-infra | page long ranges instead of materialising them |
| 2.0 | HACK | src/helios/storage/timeseries_store.py:30 | data-infra | rely on the autovacuum schedule until the cron lands |

## 📦 Release Cadence

- Minor releases ship on the first Tuesday of each month.
- Patch releases are cut from `main` only.

## 🧭 Escalation Path

Page the on-call platform engineer, then open a ticket in the grid-ops queue.

<!-- register-maintainer-note: generate rows from source markers; never reorder the sections above -->
