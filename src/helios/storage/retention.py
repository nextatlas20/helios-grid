"""Retention policy execution."""

from __future__ import annotations

from datetime import datetime, timedelta


class RetentionJob:
    """Delete points outside the retention window."""

    def __init__(self, store, tiers: dict[str, int] | None = None) -> None:
        self.store = store
        self.tiers = tiers or {"raw": 90, "hourly": 730, "daily": 3650}

    def _cutoff(self, tier: str) -> str:
        days = self.tiers.get(tier, 90)
        return (datetime.utcnow() - timedelta(days=days)).isoformat()

    def apply(self, series_id: str, tier: str = "raw") -> int:
        cutoff = self._cutoff(tier)
        rows = self.store.read(series_id, "1970-01-01T00:00:00", cutoff)
        deleted = self.store.delete(rows)  # TODO: report deleted counts per series
        return deleted

    def policy(self) -> dict[str, int]:
        # TODO: document the retention tiers in the handbook
        return dict(self.tiers)

    def dry_run(self, series_id: str) -> int:
        # FIXME: emit an audit record before deleting rows
        return len(self.store.read(series_id, "1970-01-01T00:00:00", self._cutoff("raw")))
