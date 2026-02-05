from dataclasses import dataclass

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.config import MODEL_REPORT_PATH, PROCESSED_PATH


@dataclass
class ModelMetrics:
    f1: float
    roc_auc: float
    report: str


def train_and_evaluate(df: pd.DataFrame) -> ModelMetrics:
    feature_cols_num = ["precipitation", "temp_max", "temp_min", "wind", "normal_pressure", "normal_temperature", "normal_wind", "day_of_week", "month"]
    feature_cols_cat = ["rain_risk_band"]
    target_col = "rainy_day"

    X = df[feature_cols_num + feature_cols_cat]
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline(steps=[("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())]), feature_cols_num),
            ("cat", Pipeline(steps=[("imputer", SimpleImputer(strategy="most_frequent")), ("encoder", OneHotEncoder(handle_unknown="ignore"))]), feature_cols_cat),
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(max_iter=500, random_state=42)),
        ]
    )

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    f1 = f1_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_prob)
    report = classification_report(y_test, y_pred)

    return ModelMetrics(f1=f1, roc_auc=roc_auc, report=report)


def save_metrics(metrics: ModelMetrics) -> None:
    MODEL_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MODEL_REPORT_PATH.open("w", encoding="utf-8") as file:
        file.write(f"F1 Score: {metrics.f1:.4f}\n")
        file.write(f"ROC-AUC: {metrics.roc_auc:.4f}\n\n")
        file.write(metrics.report)


def main() -> None:
    df = pd.read_csv(PROCESSED_PATH)
    metrics = train_and_evaluate(df)
    save_metrics(metrics)


if __name__ == "__main__":
    main()
