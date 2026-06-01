# Workflow

## 1. Download

`src/download_data.py` downloads:

- January 2024 Yellow Taxi trip records in Parquet format.
- NYC TLC taxi zone lookup CSV.

## 2. Clean and Model

`src/prepare_data.py`:

- Parses pickup and dropoff timestamps.
- Calculates trip duration.
- Adds pickup date, hour, weekday, and weekend flags.
- Calculates fare per mile and tip rate.
- Removes extreme operational outliers.
- Joins pickup and dropoff borough/zone names.
- Saves Parquet and builds SQLite.

## 3. EDA

`src/eda.py`:

- Profiles trip count, zones, boroughs, revenue, fares, distance, and duration.
- Builds hourly demand chart.
- Builds borough trip volume chart.
- Builds day/hour demand heatmap.

## 4. SQL Analysis

`src/sql_analysis.py` and `sql/analysis_queries.sql` answer:

- Hourly demand.
- Top pickup zones.
- Airport route behavior.
- Tip behavior by borough.
- Payment mix.

## 5. Dashboard

`dashboard/app.py` uses Streamlit and Plotly to create:

- Date, borough, and hour filters.
- KPI cards.
- Demand trend and heatmap.
- Pickup zone and route analysis.
- Revenue and tipping analysis.
- SQL result tables.

