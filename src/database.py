import os

import pandas as pd
from sqlalchemy import create_engine, text

from src.config import PROCESSED_PATH


def get_engine(database_url: str | None = None):
    resolved_url = database_url or os.getenv("DATABASE_URL")
    if not resolved_url:
        raise ValueError("DATABASE_URL is not set.")
    return create_engine(resolved_url)


def load_to_postgres(df: pd.DataFrame, table_name: str = "daily_weather_features", database_url: str | None = None) -> None:
    engine = get_engine(database_url)
    with engine.begin() as connection:
        df.to_sql(table_name, connection, if_exists="replace", index=False)


def row_count(table_name: str = "daily_weather_features", database_url: str | None = None) -> int:
    engine = get_engine(database_url)
    with engine.connect() as connection:
        count_query = text(f"SELECT COUNT(*) FROM {table_name}")
        return int(connection.execute(count_query).scalar_one())


def main() -> None:
    df = pd.read_csv(PROCESSED_PATH)
    load_to_postgres(df)


if __name__ == "__main__":
    main()
