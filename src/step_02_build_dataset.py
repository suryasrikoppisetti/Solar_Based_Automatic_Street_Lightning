# src/step_02_build_dataset.py

import os
import numpy as np
import pandas as pd
from config import (
    RAW_CSV_PATH, PROCESSED_CSV_PATH,
    COL_TIME, COL_SOLAR_RAD, COL_TEMP, COL_CLOUD,
    COL_HOUR, COL_MONTH, COL_IS_NIGHT, COL_SOLAR_KWH, COL_TRAFFIC,
    COL_BATTERY, COL_BRIGHTNESS,
    PANEL_AREA_M2, PANEL_EFF, BATTERY_CAP_KWH, LED_W,
    NIGHT_START_HOUR, NIGHT_END_HOUR
)

def compute_is_night(hour: int) -> int:
    return int((hour >= NIGHT_START_HOUR) or (hour <= NIGHT_END_HOUR))

def traffic_intensity(hour: int) -> float:
    # Simple realistic pattern for night hours
    if 18 <= hour <= 21:
        return 0.9
    elif 21 < hour <= 23:
        return 0.6
    elif 0 <= hour < 4:
        return 0.3
    elif 4 <= hour <= 6:
        return 0.7
    else:
        return 0.0  # daytime

def brightness_rule(is_night: int, traffic: float, battery_kwh: float) -> float:
    # Simulated "ground-truth" label for training
    if is_night == 0:
        return 0.0

    # If battery is low, force dim light
    if battery_kwh < 0.4:
        return 0.4

    # Otherwise follow traffic
    if traffic >= 0.8:
        return 1.0
    elif traffic >= 0.5:
        return 0.7
    else:
        return 0.4

def main():
    df = pd.read_csv(RAW_CSV_PATH)

    # strip whitespace from column names just in case the raw file has extra spaces
    df.columns = df.columns.str.strip()

    # Parse time
    df[COL_TIME] = pd.to_datetime(df[COL_TIME], errors="coerce")
    df = df.dropna(subset=[COL_TIME]).reset_index(drop=True)

    # Derived time features
    df[COL_HOUR] = df[COL_TIME].dt.hour
    df[COL_MONTH] = df[COL_TIME].dt.month
    df[COL_IS_NIGHT] = df[COL_HOUR].apply(compute_is_night)

    # Calculate solar;kWh from solar radiation (W/m²)
    # hourly energy approx: W/m² * area * eff * 1 hour => Wh; then /1000 => kWh
    df[COL_SOLAR_KWH] = (df[COL_SOLAR_RAD] * PANEL_AREA_M2 * PANEL_EFF) / 1000.0
    df[COL_SOLAR_KWH] = df[COL_SOLAR_KWH].clip(lower=0)

    # Simulate traffic intensity
    df[COL_TRAFFIC] = df[COL_HOUR].apply(traffic_intensity)

    # Simulate battery + brightness sequentially
    battery_list = []
    brightness_list = []

    soc = BATTERY_CAP_KWH  # start full

    for i in range(len(df)):
        is_n = int(df.loc[i, COL_IS_NIGHT])
        gen = float(df.loc[i, COL_SOLAR_KWH])
        traffic = float(df.loc[i, COL_TRAFFIC])

        # Choose brightness based on current battery before consuming this hour
        bright = brightness_rule(is_n, traffic, soc)

        # Consumption (kWh per hour)
        load = (LED_W * bright) / 1000.0  # kWh

        # Update battery
        soc = soc + gen - load
        soc = max(0.0, min(BATTERY_CAP_KWH, soc))

        battery_list.append(soc)
        brightness_list.append(bright)

    df[COL_BATTERY] = battery_list
    df[COL_BRIGHTNESS] = brightness_list

    # Keep only final columns in your required order
    final_cols = [
        COL_TIME,
        COL_SOLAR_RAD,
        COL_TEMP,
        COL_CLOUD,
        COL_HOUR,
        COL_MONTH,
        COL_IS_NIGHT,
        COL_SOLAR_KWH,
        COL_TRAFFIC,
        COL_BATTERY,
        COL_BRIGHTNESS
    ]
    df_final = df[final_cols].copy()

    # Ensure folder exists
    os.makedirs(os.path.dirname(PROCESSED_CSV_PATH), exist_ok=True)
    df_final.to_csv(PROCESSED_CSV_PATH, index=False)

    print("Processed dataset saved to:", PROCESSED_CSV_PATH)
    print("Rows:", len(df_final))
    print(df_final.head(5))

if __name__ == "__main__":
    main()