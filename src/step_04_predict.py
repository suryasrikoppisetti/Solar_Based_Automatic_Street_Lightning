# src/step_04_predict.py

import joblib
import pandas as pd
from config import MODEL_PATH, PROCESSED_CSV_PATH
from step_03_train_model import FEATURES

def main():
    model = joblib.load(MODEL_PATH)
    df = pd.read_csv(PROCESSED_CSV_PATH)

    # Take last 10 rows as an example "new input"
    sample = df.tail(10).copy()
    X = sample[FEATURES]

    sample["predicted_brightness"] = model.predict(X)

    print(sample[["time", "brightness", "predicted_brightness"]])

if __name__ == "__main__":
    main()