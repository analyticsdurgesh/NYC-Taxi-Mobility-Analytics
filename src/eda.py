from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = Path("data/processed/taxi_trips_sample.parquet")
FIG_DIR = Path("outputs/figures")
REPORT_PATH = Path("outputs/eda_summary.md")


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(DATA_PATH)

    hourly = df.groupby("pickup_hour", as_index=False).agg(trips=("VendorID", "count"), revenue=("total_amount", "sum"))
    borough = df.groupby("pickup_borough", as_index=False).agg(trips=("VendorID", "count"), revenue=("total_amount", "sum")).sort_values("trips", ascending=False)
    heat = df.groupby(["pickup_day_name", "pickup_hour"], as_index=False)["VendorID"].count().rename(columns={"VendorID": "trips"})

    plt.figure(figsize=(12, 6))
    sns.lineplot(data=hourly, x="pickup_hour", y="trips", marker="o", color="#1D3557")
    plt.title("Taxi Demand by Hour")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "hourly_taxi_demand.png", dpi=160)
    plt.close()

    plt.figure(figsize=(10, 6))
    sns.barplot(data=borough, x="pickup_borough", y="trips", color="#E76F51")
    plt.title("Trips by Pickup Borough")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "borough_trip_volume.png", dpi=160)
    plt.close()

    pivot = heat.pivot(index="pickup_day_name", columns="pickup_hour", values="trips").fillna(0)
    plt.figure(figsize=(14, 6))
    sns.heatmap(pivot, cmap="viridis")
    plt.title("Taxi Demand Heatmap")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "taxi_demand_heatmap.png", dpi=160)
    plt.close()

    report = f"""# EDA Summary

## Dataset Shape

- Cleaned rows: {len(df):,}
- Pickup zones: {df["pickup_zone"].nunique():,}
- Dropoff zones: {df["dropoff_zone"].nunique():,}
- Pickup boroughs: {df["pickup_borough"].nunique():,}

## Key Metrics

- Total revenue: ${df["total_amount"].sum():,.2f}
- Average fare: ${df["fare_amount"].mean():,.2f}
- Average trip distance: {df["trip_distance"].mean():,.2f} miles
- Average trip duration: {df["trip_duration_minutes"].mean():,.2f} minutes
- Date range: {df["pickup_datetime"].min()} to {df["pickup_datetime"].max()}

## Generated Charts

- `outputs/figures/hourly_taxi_demand.png`
- `outputs/figures/borough_trip_volume.png`
- `outputs/figures/taxi_demand_heatmap.png`
"""
    REPORT_PATH.write_text(report)
    print(f"EDA report written to {REPORT_PATH}")


if __name__ == "__main__":
    main()

