import pandas as pd

from src.config import NORMALS_RAW_PATH, PROCESSED_PATH, WEATHER_RAW_PATH


def load_raw_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    weather_df = pd.read_csv(WEATHER_RAW_PATH)
    normals_df = pd.read_csv(NORMALS_RAW_PATH)
    return weather_df, normals_df


def clean_and_join(weather_df: pd.DataFrame, normals_df: pd.DataFrame) -> pd.DataFrame:
    weather = weather_df.copy()
    normals = normals_df.copy()

    weather["date"] = pd.to_datetime(weather["date"], errors="raise")
    normals["date"] = pd.to_datetime(normals["date"], errors="raise")

    weather["month_day"] = weather["date"].dt.strftime("%m-%d")
    normals["month_day"] = normals["date"].dt.strftime("%m-%d")

    daily_normals = (
        normals.groupby("month_day", as_index=False)
        .agg(
            normal_pressure=("pressure", "mean"),
            normal_temperature=("temperature", "mean"),
            normal_wind=("wind", "mean"),
        )
    )

    merged = weather.merge(daily_normals, on="month_day", how="left")
    merged["day_of_week"] = merged["date"].dt.dayofweek
    merged["month"] = merged["date"].dt.month
    merged["rainy_day"] = (merged["weather"].str.lower() == "rain").astype(int)

    merged["rain_risk_band"] = pd.cut(
        merged["precipitation"],
        bins=[-0.001, 0.05, 0.25, float("inf")],
        labels=["Low", "Moderate", "High"],
    ).astype("string")

    return merged.sort_values("date").reset_index(drop=True)


def save_processed(df: pd.DataFrame) -> None:
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)


def main() -> None:
    weather_df, normals_df = load_raw_data()
    processed_df = clean_and_join(weather_df, normals_df)
    save_processed(processed_df)


if __name__ == "__main__":
    main()
