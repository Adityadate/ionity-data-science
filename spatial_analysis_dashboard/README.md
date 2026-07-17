# Spatial Analysis Dashboard

A **Streamlit** app that visualises EV charging-station telemetry on an
interactive map and provides simple time-series charts. It demonstrates how a
data-science team turns raw telemetry into actionable market-intelligence
insights - the kind of work described in a Market & Business Intelligence
working-student role.

## Run locally

```bash
# 1. Create a venv and install dependencies
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. (Optional) generate bundled sample data
python generate_sample_data.py

# 3. Launch the dashboard
streamlit run app.py
```

If you do not upload a file, the app falls back to the bundled
`data/sample_telemetry.csv`.

## Expected input format

| Column | Type | Notes |
|--------|------|-------|
| `station_id` | string | Unique station identifier |
| `lat` | float | Latitude |
| `lon` | float | Longitude |
| `timestamp` | string | ISO-8601 timestamp |
| `status` | string | `OK` or `FAULT` |
| `voltage` | float | Measured voltage |
| `temperature` | float | Measured temperature |

## Files

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit UI |
| `generate_sample_data.py` | Creates bundled sample CSV |
| `requirements.txt` | Python dependencies |
| `README.md` | This documentation |
| `data/` | Sample telemetry CSV |
