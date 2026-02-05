from pathlib import Path

import pandas as pd

from src.config import NORMALS_RAW_PATH, WEATHER_RAW_PATH

WEATHER_URL = "https://raw.githubusercontent.com/vega/vega-datasets/main/data/seattle-weather.csv"
NORMALS_URL = "https://raw.githubusercontent.com/vega/vega-datasets/main/data/seattle-weather-hourly-normals.csv"


def download_csv(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(url)
    df.to_csv(destination, index=False)


def download_datasets() -> None:
    download_csv(WEATHER_URL, WEATHER_RAW_PATH)
    download_csv(NORMALS_URL, NORMALS_RAW_PATH)
