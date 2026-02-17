"""Builds the day-ahead dispatch schedule."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Slot:
    hour: int
    demand_mw: float
    committed_mw: float


class DayAheadScheduler:
    """Greedy scheduler; hard limits are enforced in constraints.py."""

    def __init__(self, reserve_margin: float = 0.08) -> None:
        self.reserve_margin = reserve_margin

    def _headroom(self, slot: Slot) -> float:
        # TODO: apply the reserve margin per feeder
        return slot.committed_mw - slot.demand_mw * (1 + self.reserve_margin)

    def plan(self, day: date, slots: list[Slot]) -> list[Slot]:
        planned: list[Slot] = []
        for slot in slots:
            if self._headroom(slot) < 0:
                # FIXME: re-dispatch the shortfall to the balancing market
                continue
            planned.append(slot)
        # TODO: respect the maintenance window published by the DSO
        return planned

    def horizon(self, day: date) -> list[date]:
        return [day + timedelta(days=offset) for offset in range(2)]
