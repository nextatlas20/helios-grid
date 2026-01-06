"""Unit conversion helpers for power measurements."""

_FACTORS = {
    "MW": 1.0,
    "KW": 0.001,
    "GW": 1000.0,
}


def convert_power(value: str | float, unit: str = "MW") -> float:
    """Convert a power value expressed in ``unit`` to megawatts."""
    factor = _FACTORS.get(unit.upper())
    if factor is None:
        raise ValueError(f"unsupported unit: {unit}")
    return float(value) * factor
