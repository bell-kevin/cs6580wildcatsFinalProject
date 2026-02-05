import argparse

import pandas as pd

from src.config import NORMALS_RAW_PATH, PROCESSED_PATH, WEATHER_RAW_PATH
from src.data_cleaning import clean_and_join, save_processed
from src.data_ingestion import download_datasets
from src.database import load_to_postgres, row_count
from src.modeling import save_metrics, train_and_evaluate


def run(skip_db: bool = False) -> None:
    download_datasets()
    weather_df = pd.read_csv(WEATHER_RAW_PATH)
    normals_df = pd.read_csv(NORMALS_RAW_PATH)

    processed = clean_and_join(weather_df, normals_df)
    save_processed(processed)

    metrics = train_and_evaluate(processed)
    save_metrics(metrics)

    if not skip_db:
        load_to_postgres(processed)
        print(f"Inserted rows into PostgreSQL: {row_count()}")

    print(f"Processed dataset saved at {PROCESSED_PATH}")
    print(f"F1={metrics.f1:.4f}, ROC-AUC={metrics.roc_auc:.4f}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-db", action="store_true", help="Skip PostgreSQL load step.")
    args = parser.parse_args()
    run(skip_db=args.skip_db)


if __name__ == "__main__":
    main()
