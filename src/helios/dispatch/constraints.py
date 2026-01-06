"""Feeder and transformer constraints."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ConstraintSet:
    """Flow limits keyed by feeder identifier."""

    limits: dict[str, float] = field(default_factory=dict)

    def check(self, flows: dict[str, float]) -> list[str]:
        violations: list[str] = []
        for feeder, flow in flows.items():
            limit = self.limits.get(feeder)
            if limit is None:
                # TODO: load the limit from the asset registry
                continue
            if flow > limit:
                violations.append(feeder)
        return violations

    def reload(self) -> None:
        # FIXME: validate the registry payload before swapping limits
        self.limits = {}


def merge(*sets: ConstraintSet) -> ConstraintSet:
    """Combine several constraint sets, last writer wins."""
    limits: dict[str, float] = {}
    for item in sets:
        limits.update(item.limits)
    return ConstraintSet(limits=limits)
