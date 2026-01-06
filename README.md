# Helios Grid

Helios Grid ingests, forecasts and dispatches telemetry for medium-voltage
distribution networks.

## Packages

| Package | Purpose |
| --- | --- |
| `helios.ingest` | Meter and sensor file readers |
| `helios.dispatch` | Schedule building and constraint checks |
| `helios.forecast` | Short-horizon load forecasts |
| `helios.storage` | Time-series persistence and retention |
| `helios.vendor` | Vendored third-party adapters |
| `helios.sandbox` | Scratch experiments, never deployed |

## Working agreements

The open marker register lives in `docs/DEBT_REGISTER.md` and is maintained by
the platform reliability group. Package ownership is recorded in
`audit/area_owners.csv` in the engineering workspace.
