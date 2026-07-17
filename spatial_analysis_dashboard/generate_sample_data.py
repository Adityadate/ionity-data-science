"""
Generate a small sample telemetry CSV for the Spatial Analysis Dashboard.

Writes ./data/sample_telemetry.csv with columns:
    station_id, lat, lon, timestamp, status, voltage, temperature
"""

from __future__ import annotations

import pathlib

import numpy as np
import pandas as pd

RNG = np.random.default_rng(7)
DATA_DIR = pathlib.Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)

# A handful of Trier-region coordinates (lat, lon) as station anchors.
anchors = [
    (49.7598, 6.6425),
    (49.7500, 6.6500),
    (49.7700, 6.6300),
    (49.7400, 6.6600),
    (49.7550, 6.6200),
    (49.7650, 6.6700),
]

rows = []
for sid, (lat, lon) in enumerate(anchors, start=1):
    for hour in range(8, 20):  # hourly readings 08:00 - 19:00
        rows.append(
            {
                "station_id": f"EV-{sid:02d}",
                "lat": round(lat + RNG.uniform(-0.002, 0.002), 6),
                "lon": round(lon + RNG.uniform(-0.002, 0.002), 6),
                "timestamp": f"2026-07-18T{hour:02d}:00:00",
                "status": "OK" if RNG.uniform(0, 1) > 0.2 else "FAULT",
                "voltage": round(RNG.uniform(380, 450), 1),
                "temperature": round(RNG.normal(45, 10), 1),
            }
        )

df = pd.DataFrame(rows)
df.to_csv(DATA_DIR / "sample_telemetry.csv", index=False)
print(f"Wrote {len(df)} rows to {DATA_DIR / 'sample_telemetry.csv'}")
