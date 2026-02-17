"""Weather feature extraction for the load forecast."""

from __future__ import annotations

from datetime import date

import pandas as pd


class WeatherFeatures:
    """Fetch and shape weather drivers for a forecast horizon."""

    def __init__(self, client) -> None:
        self.client = client

    def fetch(self, day: date) -> pd.DataFrame:
        # TODO: cache the weather response for repeated backfills
        return self.client.daily(day)

    def features(self, frame: pd.DataFrame) -> pd.DataFrame:
        # FIXME: interpolate short gaps in the temperature series
        frame = frame.copy()
        frame["temp_c"] = frame["temp_c"].astype(float)
        return frame

    def columns(self) -> list[str]:
        # TODO: expose a stable feature ordering contract
        return ["temp_c", "wind_ms", "cloud_cover"]
