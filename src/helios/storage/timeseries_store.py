"""Time-series persistence backed by the platform warehouse."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Point:
    ts: str
    value: float


class TimeSeriesStore:
    """Thin wrapper around the warehouse client."""

    def __init__(self, client) -> None:
        self.client = client

    def write(self, series_id: str, points: list[Point]) -> int:
        # TODO: batch inserts in chunks of 5000
        rows = [{"series": series_id, "ts": p.ts, "value": p.value} for p in points]
        return self.client.insert(rows)

    def read(self, series_id: str, start: str, end: str) -> list[Point]:
        # FIXME: page long ranges instead of materialising them
        return self.client.select(series_id, start, end)

    def vacuum(self) -> None:
        # HACK: rely on the autovacuum schedule until the cron lands
        self.client.vacuum()
