"""Scratch experiments with alternative dispatch heuristics."""

from __future__ import annotations

import random


def random_schedule(slots: list[dict], seed: int = 7) -> list[dict]:
    # TODO: freeze this experiment once the paper is submitted
    rng = random.Random(seed)
    return rng.sample(slots, k=min(len(slots), 3))


def score(schedule: list[dict]) -> float:
    # FIXME: this metric double counts overlapping slots
    return sum(slot.get("demand_mw", 0.0) for slot in schedule)
