# Charging-Station-Failure-Prediction

A tiny, self-contained demo that trains a **RandomForest** classifier to predict
whether an electric-vehicle (EV) charging station will go out-of-service, based
on telemetry features (voltage, temperature, error frequency, load, uptime).

Built as a portfolio piece for a Market & Business Intelligence working-student
application in the eMobility sector.

## How to run

```bash
# 1. Create a virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. Generate synthetic telemetry (or drop your own CSVs into data/)
python generate_sample_data.py

# 3. Train the model and write predictions
python main.py --train data/train.csv --test data/test.csv --output predictions.csv
```

After training, `model.joblib` (the serialized model) and `predictions.csv`
(the test-set predictions) are written to the project root.

## Files

| File | Purpose |
|------|---------|
| `main.py` | Training / inference script |
| `generate_sample_data.py` | Creates synthetic train/test CSVs |
| `requirements.txt` | Python dependencies |
| `README.md` | This documentation |
| `data/` | Place raw CSVs here (auto-created with sample data) |
| `model.joblib` | Serialized model after training |
| `predictions.csv` | Model predictions for the test set |

## Expected input format

A CSV with the columns used above:

```
voltage, temperature, error_frequency, current_load, uptime_days, label
```

`label` is `0` (OK) or `1` (failure). Swap the synthetic generator for real
telemetry to make the model production-relevant.
