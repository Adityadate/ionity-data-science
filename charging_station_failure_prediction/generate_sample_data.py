"""
Generate synthetic EV charging-station telemetry for the failure-prediction demo.

Creates two CSVs in ./data:
  - train.csv  (700 rows)
  - test.csv   (300 rows)

Columns:
  voltage          : float   (Volts)
  temperature      : float   (deg C)
  error_frequency  : int     (count of logged errors in the window)
  current_load     : float   (Amps)
  uptime_days      : float
  label            : int     0 = OK, 1 = failure
"""

from __future__ import annotations

import pathlib

import numpy as np
import pandas as pd

RNG = np.random.default_rng(42)
DATA_DIR = pathlib.Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def _make(n: int) -> pd.DataFrame:
    voltage = RNG.uniform(300, 450, n)
    temperature = RNG.normal(45, 15, n)
    error_frequency = RNG.poisson(1.5, n)
    current_load = RNG.uniform(20, 120, n)
    uptime_days = RNG.uniform(1, 365, n)

    # Simple, interpretable rule: failures more likely when hot,
    # error-prone, or heavily loaded.
    risk = (
        (temperature > 60).astype(int)
        + (error_frequency >= 3).astype(int)
        + (current_load > 100).astype(int)
    )
    p_fail = 1 / (1 + np.exp(-(risk - 1.2)))
    label = (RNG.uniform(0, 1, n) < p_fail).astype(int)

    return pd.DataFrame(
        {
            "voltage": voltage.round(1),
            "temperature": temperature.round(1),
            "error_frequency": error_frequency,
            "current_load": current_load.round(1),
            "uptime_days": uptime_days.round(1),
            "label": label,
        }
    )


def main() -> None:
    train = _make(700)
    test = _make(300)
    train.to_csv(DATA_DIR / "train.csv", index=False)
    test.to_csv(DATA_DIR / "test.csv", index=False)
    print(f"Wrote {len(train)} train rows and {len(test)} test rows to {DATA_DIR}")


if __name__ == "__main__":
    main()
