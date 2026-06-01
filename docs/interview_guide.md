# Interview Guide

Use this project to tell a city mobility and marketplace analytics story.

## 30-Second Pitch

I built an NYC taxi mobility analytics project using public NYC TLC Yellow Taxi data. It downloads raw Parquet trip records, enriches trips with taxi zones, cleans operational outliers, performs EDA, runs SQL analysis in SQLite, and serves an interactive Streamlit dashboard for demand, revenue, route, and tipping insights.

## Problem Framing

A city operations or marketplace team needs to understand where taxi demand comes from, when demand peaks, which zones and airport routes matter, and how fares and tips vary by borough.

## Technical Decisions

| Decision | Why it matters |
|---|---|
| Use public Parquet source | Large, realistic, fast-to-read data. |
| Join official zone lookup | Converts location IDs into business-readable zones. |
| Filter operational outliers | Keeps dashboard metrics credible. |
| Use SQLite for SQL analysis | Makes warehouse-style analysis reproducible locally. |
| Use Streamlit + Plotly | Creates interactive exploration without paid BI tools. |

## Questions You Can Answer

- How did you define and remove outliers?
- Why did you join taxi zone lookup data?
- Which metrics matter for taxi demand?
- How would you productionize this dashboard?
- How would you expand this for real-time operations?

## Strong Answer: Data Cleaning

Taxi data can contain extreme values caused by entry errors, unusual trips, or operational anomalies. I filtered unrealistic passenger counts, trip distances, durations, and total amounts so the dashboard represents operational demand rather than noise. I kept the cleaning logic visible in code so another analyst can audit or adjust the thresholds.

## Improvements for Production

- Add multiple months and year-over-year comparisons.
- Add geospatial maps with pickup and dropoff coordinates.
- Schedule monthly refreshes.
- Add weather and event data.
- Deploy the dashboard as an internal mobility analytics app.

