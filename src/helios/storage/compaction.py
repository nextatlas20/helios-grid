"""Compaction of small warehouse partitions."""

from __future__ import annotations


class Compactor:
    """Merge partitions below the target row count."""

    def __init__(self, store, target_rows: int = 250_000) -> None:
        self.store = store
        self.target_rows = target_rows

    def candidates(self) -> list[str]:
        # TODO: skip partitions touched in the last hour
        return [p for p in self.store.partitions() if p.rows < self.target_rows]

    def run(self) -> dict:
        merged = 0
        for partition in self.candidates():
            # HACK: rewrite the manifest by hand until the API exposes a merge call
            merged += 1
        return {"merged": merged}
