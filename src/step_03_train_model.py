# src/step_03_train_model.py

import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.ensemble import RandomForestRegressor
from config import (
    PROCESSED_CSV_PATH, MODEL_PATH,
    COL_SOLAR_RAD, COL_TEMP, COL_CLOUD,
    COL_HOUR, COL_MONTH, COL_IS_NIGHT, COL_TRAFFIC, COL_BATTERY,
    COL_BRIGHTNESS
)

FEATURES = [
    COL_SOLAR_RAD,
    COL_TEMP,
    COL_CLOUD,
    COL_HOUR,
    COL_MONTH,
    COL_IS_NIGHT,
    COL_TRAFFIC,
    COL_BATTERY,
]

def main():
    df = pd.read_csv(PROCESSED_CSV_PATH)

    X = df[FEATURES]
    y = df[COL_BRIGHTNESS]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=300,
        random_state=42
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)

    print("Model trained")
    print(f"MAE: {mae:.4f}")
    print(f"R2 : {r2:.4f}")

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print("Saved model:", MODEL_PATH)

if __name__ == "__main__":
    main()