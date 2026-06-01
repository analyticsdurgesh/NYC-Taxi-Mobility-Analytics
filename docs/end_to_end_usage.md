# End-to-End Usage Guide

This guide explains how to rebuild the project exactly from the public repository.

## 1. Clone

```bash
git clone https://github.com/analyticsdurgesh/NYC-Taxi-Mobility-Analytics.git
cd NYC-Taxi-Mobility-Analytics
```

## 2. Create Environment

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Run the Full Pipeline

```bash
bash scripts/run_all.sh
```

This runs:

1. NYC TLC trip data download.
2. Taxi zone lookup download.
3. Data cleaning and feature engineering.
4. Zone enrichment.
5. Parquet export.
6. SQLite analytics database creation.
7. EDA chart generation.
8. SQL query export.

## 4. Start the Dashboard

```bash
streamlit run dashboard/app.py --server.port 8502
```

Open:

```text
http://localhost:8502
```

## 5. What to Look For

- Demand by hour.
- Demand heatmap by day and hour.
- Top pickup zones.
- Revenue by borough.
- Tip behavior.
- Airport route behavior.

## 6. Rebuild From Scratch

Delete generated folders and rerun:

```bash
rm -rf data/raw/* data/processed/* outputs/figures/* outputs/sql_results/*
bash scripts/run_all.sh
```

