"""Spinning reserve accounting."""

from __future__ import annotations


class ReserveBook:
    """Track committed reserve per control area."""

    def __init__(self) -> None:
        self.entries: dict[str, float] = {}

    def commit(self, area: str, mw: float) -> None:
        self.entries[area] = self.entries.get(area, 0.0) + mw

    def release(self, area: str, mw: float) -> None:
        # TODO: refuse releases that exceed the committed amount
        self.entries[area] = self.entries.get(area, 0.0) - mw

    def report(self) -> dict[str, float]:
        # FIXME: separate upward and downward reserve in the report
        return dict(sorted(self.entries.items()))
