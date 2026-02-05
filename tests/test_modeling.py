import pandas as pd

from src.modeling import train_and_evaluate


def test_train_and_evaluate_returns_reasonable_metrics() -> None:
    size = 120
    df = pd.DataFrame(
        {
            "precipitation": [0.4 if i % 2 == 0 else 0.0 for i in range(size)],
            "temp_max": [45 + (i % 5) for i in range(size)],
            "temp_min": [35 + (i % 4) for i in range(size)],
            "wind": [2.0 + (i % 3) for i in range(size)],
            "normal_pressure": [1012 + (i % 4) * 0.1 for i in range(size)],
            "normal_temperature": [4.2 + (i % 5) * 0.1 for i in range(size)],
            "normal_wind": [2.3 + (i % 3) * 0.1 for i in range(size)],
            "day_of_week": [i % 7 for i in range(size)],
            "month": [(i % 12) + 1 for i in range(size)],
            "rain_risk_band": ["High" if i % 2 == 0 else "Low" for i in range(size)],
            "rainy_day": [1 if i % 2 == 0 else 0 for i in range(size)],
        }
    )

    metrics = train_and_evaluate(df)

    assert 0.0 <= metrics.f1 <= 1.0
    assert 0.0 <= metrics.roc_auc <= 1.0
    assert "precision" in metrics.report
