from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
RESULTS_DIR = PROJECT_ROOT / "results"

WEATHER_RAW_PATH = DATA_RAW / "seattle_weather.csv"
NORMALS_RAW_PATH = DATA_RAW / "seattle_weather_hourly_normals.csv"
PROCESSED_PATH = DATA_PROCESSED / "seattle_weather_with_normals.csv"
MODEL_REPORT_PATH = RESULTS_DIR / "model_report.txt"
