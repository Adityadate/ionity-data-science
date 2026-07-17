# ionity-data-science

A small portfolio of data-science projects built for a **Market & Business
Intelligence (working student)** application in the eMobility sector.

The repository contains two independent, runnable projects:

| Folder | What it is |
|--------|------------|
| [`charging_station_failure_prediction/`](charging_station_failure_prediction) | A RandomForest model that predicts EV charging-station failures from telemetry (Python / scikit-learn). |
| [`spatial_analysis_dashboard/`](spatial_analysis_dashboard) | A Streamlit dashboard that maps station telemetry and charts voltage / temperature over time. |

## Skills demonstrated

- Data collection & analysis (Python, pandas, numpy)
- Machine learning / predictive modelling (scikit-learn, RandomForest)
- Dashboard & visualization (Streamlit, folium, matplotlib, seaborn)
- Clean, documented, reproducible code (virtualenvs, `requirements.txt`, READMEs)

## Local setup (both projects)

```bash
# Charging-station predictor
cd charging_station_failure_prediction
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python generate_sample_data.py
python main.py --train data/train.csv --test data/test.csv

# Spatial dashboard
cd ../spatial_analysis_dashboard
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python generate_sample_data.py
streamlit run app.py
```

## Author

Aditya Bharat Date - M.Sc. Data Science, Universität Trier.
