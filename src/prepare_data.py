from __future__ import annotations

import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

RAW_TRIPS = Path("data/raw/yellow_tripdata_2024-01.parquet")
RAW_ZONES = Path("data/raw/taxi_zone_lookup.csv")
PROCESSED_DIR = Path("data/processed")
TRIPS_PATH = PROCESSED_DIR / "taxi_trips_sample.parquet"
DB_PATH = PROCESSED_DIR / "taxi_analytics.sqlite"


def clean_trips(df: pd.DataFrame, zones: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["pickup_datetime"] = pd.to_datetime(df["tpep_pickup_datetime"], errors="coerce")
    df["dropoff_datetime"] = pd.to_datetime(df["tpep_dropoff_datetime"], errors="coerce")
    df["trip_duration_minutes"] = (df["dropoff_datetime"] - df["pickup_datetime"]).dt.total_seconds() / 60
    df["pickup_date"] = df["pickup_datetime"].dt.date.astype("string")
    df["pickup_hour"] = df["pickup_datetime"].dt.hour
    df["pickup_day_name"] = df["pickup_datetime"].dt.day_name()
    df["is_weekend"] = df["pickup_datetime"].dt.dayofweek >= 5
    df["fare_per_mile"] = np.where(df["trip_distance"] > 0, df["fare_amount"] / df["trip_distance"], np.nan)
    df["tip_rate"] = np.where(df["fare_amount"] > 0, df["tip_amount"] / df["fare_amount"], np.nan)
    df = df[
        (df["pickup_datetime"].dt.year == 2024)
        & (df["pickup_datetime"].dt.month == 1)
        & (df["passenger_count"].between(1, 6))
        & (df["trip_distance"].between(0.1, 60))
        & (df["trip_duration_minutes"].between(1, 240))
        & (df["total_amount"].between(1, 500))
    ].copy()

    pickup_zones = zones.rename(
        columns={
            "LocationID": "PULocationID",
            "Borough": "pickup_borough",
            "Zone": "pickup_zone",
            "service_zone": "pickup_service_zone",
        }
    )
    dropoff_zones = zones.rename(
        columns={
            "LocationID": "DOLocationID",
            "Borough": "dropoff_borough",
            "Zone": "dropoff_zone",
            "service_zone": "dropoff_service_zone",
        }
    )
    df = df.merge(pickup_zones, on="PULocationID", how="left")
    df = df.merge(dropoff_zones, on="DOLocationID", how="left")
    return df


def build_sqlite(df: pd.DataFrame) -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("taxi_trips", conn, index=False, if_exists="replace")
        conn.executescript(
            """
            CREATE INDEX idx_taxi_pickup_datetime ON taxi_trips(pickup_datetime);
            CREATE INDEX idx_taxi_pickup_zone ON taxi_trips(pickup_zone);
            CREATE INDEX idx_taxi_pickup_borough ON taxi_trips(pickup_borough);
            CREATE INDEX idx_taxi_payment ON taxi_trips(payment_type);
            """
        )


def main() -> None:
    if not RAW_TRIPS.exists() or not RAW_ZONES.exists():
        raise FileNotFoundError("Run `python src/download_data.py` first.")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    trips = pd.read_parquet(RAW_TRIPS)
    zones = pd.read_csv(RAW_ZONES)
    cleaned = clean_trips(trips, zones)
    cleaned.to_parquet(TRIPS_PATH, index=False)
    build_sqlite(cleaned)
    print(f"Rows cleaned: {len(cleaned):,}")
    print(f"Processed file: {TRIPS_PATH}")
    print(f"SQLite database: {DB_PATH}")


if __name__ == "__main__":
    main()

