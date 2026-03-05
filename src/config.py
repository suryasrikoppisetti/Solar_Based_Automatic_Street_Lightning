# src/config.py

# File paths
# Use raw strings or forward slashes to avoid escape-sequence issues on Windows.
RAW_CSV_PATH = r"C:\Users\SURYA SRI\OneDrive\Documents\Solar_streetlight_ml\data\raw\vijayawada_raw.csv"
PROCESSED_CSV_PATH = r"C:\Users\SURYA SRI\OneDrive\Documents\Solar_streetlight_ml\data\processed\streetlight_dataset.csv"
MODEL_PATH = r"C:\Users\SURYA SRI\OneDrive\Documents\Solar_streetlight_ml\models\brightness_model.pkl"

# Your exact column names
COL_TIME = "time"
COL_SOLAR_RAD = "shortwave_radiation"
COL_TEMP = "temperature"
COL_CLOUD = "cloud_cover"

COL_HOUR = "hour"
COL_MONTH = "month"
COL_IS_NIGHT = "is_night"
COL_SOLAR_KWH = "solar_kwh"
COL_TRAFFIC = "traffic_intensity"
COL_BATTERY = "battery"
COL_BRIGHTNESS = "brightness"   # (no "level")

# Solar assumptions (you can change)
PANEL_AREA_M2 = 1.6
PANEL_EFF = 0.20

# Battery & LED assumptions (you can change)
BATTERY_CAP_KWH = 2.0
LED_W = 30

# Night definition
NIGHT_START_HOUR = 18
NIGHT_END_HOUR = 6