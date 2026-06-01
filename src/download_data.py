from __future__ import annotations

from pathlib import Path

import requests

RAW_DIR = Path("data/raw")
FILES = {
    "yellow_tripdata_2024-01.parquet": "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet",
    "taxi_zone_lookup.csv": "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv",
}


def download_file(url: str, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.stat().st_size > 0:
        print(f"Already downloaded: {target}")
        return
    with requests.get(url, stream=True, timeout=180) as response:
        response.raise_for_status()
        with target.open("wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    file.write(chunk)
    print(f"Downloaded: {target}")


def main() -> None:
    for file_name, url in FILES.items():
        download_file(url, RAW_DIR / file_name)
    print("NYC Taxi raw data is ready.")


if __name__ == "__main__":
    main()

