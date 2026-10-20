from tensorflow.keras.models import load_model
import joblib
import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "heart_disease_model.keras")
SCALER_PATH = os.path.join(BASE_DIR, "scaler.joblib")
IMPUTER_PATH = os.path.join(BASE_DIR, "imputer.joblib")

model = load_model(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
imputer = joblib.load(IMPUTER_PATH)


FEATURES = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal",
]


def predict(data):
    frame = pd.DataFrame(np.asarray(data), columns=FEATURES)
    x_imputed = pd.DataFrame(imputer.transform(frame), columns=FEATURES)
    x_scaled = scaler.transform(x_imputed)
    prediction = model.predict(x_scaled, verbose=0)
    score = float(np.ravel(prediction)[0])
    return 1 if score > 0.4 else 0
