import os

import pandas as pd
import pytest

from src.database import load_to_postgres, row_count


@pytest.mark.integration
def test_postgres_load_and_count() -> None:
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        pytest.skip("DATABASE_URL not set for integration test")

    df = pd.DataFrame(
        {
            "date": ["2020-01-01", "2020-01-02"],
            "precipitation": [0.1, 0.0],
            "temp_max": [50.0, 48.0],
            "temp_min": [40.0, 37.0],
            "wind": [3.4, 1.2],
            "weather": ["rain", "sun"],
            "normal_pressure": [1012.3, 1010.7],
            "normal_temperature": [4.8, 5.1],
            "normal_wind": [2.3, 2.1],
            "day_of_week": [2, 3],
            "month": [1, 1],
            "rainy_day": [1, 0],
            "rain_risk_band": ["Moderate", "Low"],
        }
    )

    load_to_postgres(df, table_name="integration_weather", database_url=database_url)
    count = row_count(table_name="integration_weather", database_url=database_url)
    assert count == 2
