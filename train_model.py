"""Train the heart-disease model and save it plus the StandardScaler."""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from tensorflow.keras import Sequential
from tensorflow.keras.layers import BatchNormalization, Dense
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.regularizers import l2

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "dbms proj 2" / "heart_disease_dataset.csv"
FEATURE_COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal",
]


def main():
    df = pd.read_csv(CSV_PATH)
    x = df[FEATURE_COLUMNS].copy()
    y = df["target_binary"].copy()

    imputer = SimpleImputer(strategy="median")
    x_processed = pd.DataFrame(imputer.fit_transform(x), columns=x.columns)

    scaler = StandardScaler()
    x_scaled = scaler.fit_transform(x_processed)

    model = Sequential([
        Dense(units=64, activation="relu", kernel_regularizer=l2(0.01)),
        BatchNormalization(),
        Dense(units=32, activation="relu", kernel_regularizer=l2(0.01)),
        Dense(units=16, activation="relu", kernel_regularizer=l2(0.01)),
        Dense(units=1, activation="sigmoid", kernel_regularizer=l2(0.01)),
    ])
    model.compile(
        optimizer=Adam(learning_rate=1e-3),
        loss="BinaryCrossentropy",
        metrics=["accuracy", "precision", "recall"],
    )
    model.fit(x_scaled, y, epochs=100, validation_split=0.2)

    dest_dirs = [ROOT / "dbms proj 1", ROOT / "dbms proj 2"]
    for dest in dest_dirs:
        model_path = dest / "heart_disease_model.keras"
        scaler_path = dest / "scaler.joblib"
        imputer_path = dest / "imputer.joblib"
        model.save(model_path)
        joblib.dump(scaler, scaler_path)
        joblib.dump(imputer, imputer_path)
        print(f"Saved {model_path}")
        print(f"Saved {scaler_path}")
        print(f"Saved {imputer_path}")


if __name__ == "__main__":
    main()
