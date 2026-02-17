"""Short-horizon load forecasting model."""

from __future__ import annotations

from pathlib import Path

import numpy as np


class LoadForecaster:
    """Gradient boosted forecaster over weather and calendar features."""

    def __init__(self, model_path: str | None = None) -> None:
        self.model_path = Path(model_path) if model_path else None
        self.model = None

    def fit(self, history, features) -> "LoadForecaster":
        # TODO: support quantile regression for peak hours
        self.model = {"history": len(history), "features": list(features)}
        return self

    def predict(self, features):
        # FIXME: guard against NaN features before inference
        return np.zeros(len(features))

    def persist(self, path) -> None:
        # HACK: pickle the scaler separately until the bundle format lands
        Path(path).write_text("model", encoding="utf-8")
