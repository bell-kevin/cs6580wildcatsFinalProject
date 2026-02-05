import pandas as pd

from src.data_cleaning import clean_and_join


def test_clean_and_join_adds_expected_columns() -> None:
    weather = pd.DataFrame(
        {
            "date": ["2020-01-01", "2020-01-02"],
            "precipitation": [0.1, 0.0],
            "temp_max": [50, 48],
            "temp_min": [40, 38],
            "wind": [3.0, 2.5],
            "weather": ["rain", "sun"],
        }
    )
    normals = pd.DataFrame(
        {
            "date": ["2010-01-01T00:00:00", "2010-01-02T00:00:00"],
            "pressure": [1010.0, 1011.0],
            "temperature": [4.5, 4.3],
            "wind": [2.1, 2.5],
        }
    )

    output = clean_and_join(weather, normals)

    expected = {
        "normal_pressure",
        "normal_temperature",
        "normal_wind",
        "day_of_week",
        "month",
        "rainy_day",
        "rain_risk_band",
    }
    assert expected.issubset(set(output.columns))
    assert output.loc[0, "rainy_day"] == 1
    assert output.loc[1, "rainy_day"] == 0
