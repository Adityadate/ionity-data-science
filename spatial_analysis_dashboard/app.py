"""
Spatial Analysis Dashboard - EV charging-station telemetry.
============================================================

* Reads a CSV with columns: station_id, lat, lon, timestamp, status,
  voltage, temperature
* Plots the stations on an interactive Leaflet map (via streamlit-folium)
* Shows voltage / temperature time-series charts
* Demonstrates how raw telemetry becomes actionable market-intelligence.

Run:
    streamlit run app.py
"""

from __future__ import annotations

import pathlib

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from streamlit_folium import st_folium

DATA_DIR = pathlib.Path(__file__).parent / "data"


@st.cache_data
def load_data(csv_path) -> pd.DataFrame:
    return pd.read_csv(csv_path)


def main() -> None:
    st.set_page_config(page_title="EV Telemetry Dashboard", layout="wide")
    st.title("⚡ EV Charging-Station Spatial Dashboard")

    # Sidebar: file uploader or sample data
    st.sidebar.header("Data source")
    uploaded = st.sidebar.file_uploader("Upload telemetry CSV", type=["csv"])

    if uploaded is not None:
        df = load_data(uploaded)
    else:
        sample = DATA_DIR / "sample_telemetry.csv"
        if sample.exists():
            df = load_data(sample)
            st.sidebar.info("Using bundled sample data.")
        else:
            st.info(
                "Upload a CSV with columns: station_id, lat, lon, timestamp, "
                "status, voltage, temperature."
            )
            st.stop()

    st.subheader("\U0001f4c2 Raw data preview")
    st.dataframe(df.head())

    # --- Map ---
    st.subheader("\U0001f5fa️ Geographic view")
    m = folium.Map(
        location=[df["lat"].mean(), df["lon"].mean()], zoom_start=11
    )
    for _, row in df.iterrows():
        color = "green" if str(row.get("status", "")).lower() == "ok" else "red"
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=6,
            popup=f"{row['station_id']}<br>{row.get('status', '')}",
            color=color,
            fill=True,
        ).add_to(m)
    st_folium(m, width=700, height=480)

    # --- Charts ---
    st.subheader("\U0001f4c8 Time-series metrics")
    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots()
        sns.lineplot(data=df, x="timestamp", y="voltage", ax=ax)
        ax.set_title("Voltage over time")
        ax.tick_params(axis="x", rotation=45)
        st.pyplot(fig)
    with col2:
        fig, ax = plt.subplots()
        sns.lineplot(data=df, x="timestamp", y="temperature", ax=ax)
        ax.set_title("Temperature over time")
        ax.tick_params(axis="x", rotation=45)
        st.pyplot(fig)

    # --- Simple KPIs ---
    st.subheader("\U0001f4ca Key metrics")
    k1, k2, k3 = st.columns(3)
    k1.metric("Stations", int(df["station_id"].nunique()))
    k2.metric("Avg voltage", f"{df['voltage'].mean():.1f} V")
    k3.metric("Avg temperature", f"{df['temperature'].mean():.1f} °C")


if __name__ == "__main__":
    main()
