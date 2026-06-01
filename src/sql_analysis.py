from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = Path("data/processed/taxi_analytics.sqlite")
OUT_DIR = Path("outputs/sql_results")

QUERIES = {
    "hourly_demand": """
        SELECT pickup_hour, COUNT(*) AS trips, ROUND(SUM(total_amount), 2) AS revenue
        FROM taxi_trips
        GROUP BY pickup_hour
        ORDER BY pickup_hour;
    """,
    "top_pickup_zones": """
        SELECT pickup_borough, pickup_zone, COUNT(*) AS trips, ROUND(SUM(total_amount), 2) AS revenue
        FROM taxi_trips
        GROUP BY pickup_borough, pickup_zone
        ORDER BY trips DESC
        LIMIT 25;
    """,
    "airport_routes": """
        SELECT pickup_zone, dropoff_zone, COUNT(*) AS trips, ROUND(AVG(total_amount), 2) AS avg_total_amount
        FROM taxi_trips
        WHERE pickup_zone LIKE '%Airport%' OR dropoff_zone LIKE '%Airport%'
        GROUP BY pickup_zone, dropoff_zone
        ORDER BY trips DESC
        LIMIT 25;
    """,
    "tip_behavior": """
        SELECT pickup_borough, ROUND(AVG(tip_rate), 4) AS avg_tip_rate, ROUND(AVG(tip_amount), 2) AS avg_tip_amount, COUNT(*) AS trips
        FROM taxi_trips
        WHERE tip_rate BETWEEN 0 AND 1
        GROUP BY pickup_borough
        ORDER BY avg_tip_rate DESC;
    """,
    "payment_mix": """
        SELECT payment_type, COUNT(*) AS trips, ROUND(SUM(total_amount), 2) AS revenue
        FROM taxi_trips
        GROUP BY payment_type
        ORDER BY trips DESC;
    """,
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        for name, query in QUERIES.items():
            result = pd.read_sql_query(query, conn)
            target = OUT_DIR / f"{name}.csv"
            result.to_csv(target, index=False)
            print(f"Wrote {target} ({len(result):,} rows)")


if __name__ == "__main__":
    main()

