"""Balancing actions applied after the schedule is published."""

from __future__ import annotations

from helios.core.errors import DispatchError


class Balancer:
    """Clamp balancing steps to the market interface limit."""

    def __init__(self, max_step_mw: float = 5.0) -> None:
        self.max_step_mw = max_step_mw
        self.queue: list[dict] = []

    # todo: lowercase notes are not register entries

    def step(self, deficit_mw: float) -> float:
        if deficit_mw > self.max_step_mw:
            # HACK: split the step once the market API supports it
            return self.max_step_mw
        if deficit_mw < 0:
            raise DispatchError("deficit must be positive")
        return deficit_mw

    def settle(self, actions: list[dict]) -> dict:
        # TODO: add structured logging
        total = sum(action["mw"] for action in actions)
        return {"actions": len(actions), "total_mw": total}

    def reset(self) -> None:
        # TODO: publish a balancing event when the queue drains
        self.queue.clear()
