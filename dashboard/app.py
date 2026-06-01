from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = Path("data/processed/taxi_trips_sample.parquet")

st.set_page_config(page_title="NYC Taxi Mobility Analytics", layout="wide")


@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    df = pd.read_parquet(DATA_PATH)
    df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"])
    return df


df = load_data()

st.title("NYC Taxi Mobility Analytics")
st.caption("Open-source analytics project using NYC TLC Yellow Taxi data, Python EDA, SQL outputs, and Plotly dashboards.")

with st.sidebar:
    st.header("Filters")
    boroughs = sorted(df["pickup_borough"].dropna().unique())
    selected_boroughs = st.multiselect("Pickup borough", boroughs, default=[b for b in boroughs if b in ["Manhattan", "Queens"]])
    hours = st.slider("Pickup hour", 0, 23, (0, 23))
    min_date = df["pickup_datetime"].min().date()
    max_date = df["pickup_datetime"].max().date()
    date_range = st.date_input("Pickup date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    top_n = st.slider("Top N zones/routes", 5, 30, 15)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = df[
    (df["pickup_borough"].isin(selected_boroughs if selected_boroughs else boroughs))
    & (df["pickup_hour"].between(hours[0], hours[1]))
    & (df["pickup_datetime"].dt.date >= start_date)
    & (df["pickup_datetime"].dt.date <= end_date)
].copy()

trips = len(filtered)
revenue = filtered["total_amount"].sum()
avg_fare = filtered["fare_amount"].mean()
avg_distance = filtered["trip_distance"].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Trips", f"{trips:,}")
col2.metric("Revenue", f"${revenue:,.0f}")
col3.metric("Avg Fare", f"${avg_fare:,.2f}")
col4.metric("Avg Distance", f"{avg_distance:,.2f} mi")

tab_demand, tab_zones, tab_revenue, tab_sql = st.tabs(["Demand", "Zones", "Revenue & Tips", "SQL Insights"])

with tab_demand:
    hourly = filtered.groupby("pickup_hour", as_index=False).agg(trips=("VendorID", "count"), revenue=("total_amount", "sum"))
    day_hour = filtered.groupby(["pickup_day_name", "pickup_hour"], as_index=False).agg(trips=("VendorID", "count"))
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(px.line(hourly, x="pickup_hour", y="trips", markers=True, title="Trips by Hour"), use_container_width=True)
    with c2:
        st.plotly_chart(px.bar(hourly, x="pickup_hour", y="revenue", title="Revenue by Hour"), use_container_width=True)
    st.plotly_chart(px.density_heatmap(day_hour, x="pickup_hour", y="pickup_day_name", z="trips", title="Demand Heatmap by Day and Hour"), use_container_width=True)

with tab_zones:
    zones = filtered.groupby(["pickup_borough", "pickup_zone"], as_index=False).agg(trips=("VendorID", "count"), revenue=("total_amount", "sum")).sort_values("trips", ascending=False).head(top_n)
    routes = filtered.groupby(["pickup_zone", "dropoff_zone"], as_index=False).agg(trips=("VendorID", "count"), revenue=("total_amount", "sum")).sort_values("trips", ascending=False).head(top_n)
    st.plotly_chart(px.bar(zones, x="trips", y="pickup_zone", color="pickup_borough", orientation="h", title="Top Pickup Zones"), use_container_width=True)
    st.dataframe(routes, use_container_width=True, hide_index=True)

with tab_revenue:
    borough = filtered.groupby("pickup_borough", as_index=False).agg(
        trips=("VendorID", "count"),
        revenue=("total_amount", "sum"),
        avg_tip_rate=("tip_rate", "mean"),
        avg_fare=("fare_amount", "mean"),
    )
    st.plotly_chart(px.scatter(borough, x="trips", y="revenue", size="avg_fare", color="avg_tip_rate", hover_name="pickup_borough", title="Borough Revenue, Demand, Fare, and Tip Rate"), use_container_width=True)
    st.plotly_chart(px.box(filtered.sample(min(len(filtered), 20000), random_state=7), x="pickup_borough", y="total_amount", title="Trip Total Distribution by Borough"), use_container_width=True)

with tab_sql:
    sql_dir = Path("outputs/sql_results")
    files = sorted(sql_dir.glob("*.csv"))
    if not files:
        st.warning("Run `python src/sql_analysis.py` first.")
    for file in files:
        st.subheader(file.stem.replace("_", " ").title())
        st.dataframe(pd.read_csv(file), use_container_width=True, hide_index=True)

