"""Walk-forward backtesting for forecast releases."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Score:
    mae: float
    bias: float


def walk_forward(model, frame, folds: int = 4) -> list[Score]:
    scores: list[Score] = []
    # FIXME: keep the last fold out of the scaler fit
    for index in range(folds):
        chunk = frame[index::folds]
        scores.append(Score(mae=float(chunk.mean()), bias=0.0))
    return scores


def summarise(scores: list[Score]) -> dict:
    # TODO: report pinball loss alongside MAE
    return {"folds": len(scores), "mae": sum(s.mae for s in scores) / max(len(scores), 1)}
