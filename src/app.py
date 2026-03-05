import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from config import (
    MODEL_PATH,
    COL_SOLAR_RAD,
    COL_TEMP,
    COL_CLOUD,
    COL_HOUR,
    COL_MONTH,
    COL_IS_NIGHT,
    COL_TRAFFIC,
    COL_BATTERY,
    NIGHT_START_HOUR,
    NIGHT_END_HOUR,
)

# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------
st.set_page_config(
    page_title="Solar Based Automatic Street Lighting",
    layout="wide",
    page_icon="🌿"
)

# ----------------------------------------------------
# CUSTOM CSS (Green Eco Dashboard)
# ----------------------------------------------------
st.markdown("""
<style>

.stApp{
background-color:#E8F5E9;
}

.main-title{
text-align:center;
font-size:40px;
font-weight:bold;
color:white;
}

.header-box{
background: linear-gradient(90deg,#2E7D32,#66BB6A);
padding:25px;
border-radius:12px;
margin-bottom:20px;
}

.card{
background:#f5f7fb;
padding:20px;
border-radius:12px;
box-shadow:0px 4px 12px rgba(0,0,0,0.1);
}

.metric-card{
background:white;
padding:15px;
border-radius:10px;
text-align:center;
box-shadow:0px 3px 10px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# HEADER
# ----------------------------------------------------
st.markdown("""
<div class="header-box">
<h1 class="main-title">🌿 Solar Based Automatic Street Lighting Dashboard</h1>
</div>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# LOAD MODEL
# ----------------------------------------------------
@st.cache_resource

def load_model():
    try:
        return joblib.load(MODEL_PATH)
    except Exception as e:
        st.error(f"Failed to load model: {e}")
        return None
model = load_model()

# ----------------------------------------------------
# INPUT MODULE
# ----------------------------------------------------
st.markdown("### ⚙ Input Current Conditions")

col1, col2 = st.columns(2)

with col1:
    solar_radiation = st.slider("Solar Radiation (W/m²)", 0, 1000, 0)
    temperature = st.slider("Temperature (°C)", 0, 50, 30)
    cloud_cover = st.slider("Cloud Cover (%)", 0, 100, 20)
    traffic_intensity = st.slider("Traffic Intensity", 0.0, 1.0, 0.7)

with col2:
    hour = st.slider("Hour of Day", 0, 23, 20)
    month = st.slider("Month", 1, 12, 6)
    battery = st.slider("Battery Level (kWh)", 0.0, 2.0, 1.5)

# Night indicator using config hours
is_night = 1 if (hour >= NIGHT_START_HOUR or hour <= NIGHT_END_HOUR) else 0

st.markdown("---")

# ----------------------------------------------------
# PREDICTION BUTTON
# ----------------------------------------------------
if st.button("🚀 Predict Brightness"):

    input_data = pd.DataFrame([{
        COL_SOLAR_RAD: solar_radiation,
        COL_TEMP: temperature,
        COL_CLOUD: cloud_cover,
        COL_HOUR: hour,
        COL_MONTH: month,
        COL_IS_NIGHT: is_night,
        COL_TRAFFIC: traffic_intensity,
        COL_BATTERY: battery
    }])

    prediction = None
    if model is None:
        st.error("Model unavailable; cannot make prediction.")
    else:
        try:
            prediction = model.predict(input_data)[0]
        except Exception as e:
            st.error(f"Prediction failed: {e}")


    # ----------------------------------------------------
    # ENERGY SAVINGS CALCULATION
    # ----------------------------------------------------
    max_power = 100  # Streetlight max power (W)

    brightness_ratio = prediction

    energy_used = max_power * brightness_ratio
    energy_saved = max_power - energy_used

    energy_saved_kwh = energy_saved / 1000

    # CO2 emission factor
    co2_factor = 0.82
    co2_saved = energy_saved_kwh * co2_factor

    # ----------------------------------------------------
    # KPI METRICS
    # ----------------------------------------------------
    st.markdown("## 📊 System Metrics")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("💡 Brightness", round(prediction,2))
    c2.metric("🔋 Battery", f"{round(battery,2)} kWh")
    c3.metric("🚗 Traffic", traffic_intensity)
    c4.metric("⚡ Energy Saved", f"{round(energy_saved,2)} W")
    c5.metric("🌍 CO₂ Reduction", f"{round(co2_saved,4)} kg")

    st.success(
        f"This lighting decision saves approximately {round(energy_saved,2)} watts "
        f"and reduces about {round(co2_saved,4)} kg of CO₂ emissions."
    )

    st.markdown("---")

    # ----------------------------------------------------
    # CHARTS
    # ----------------------------------------------------
    col1, col2 = st.columns(2)

    # Brightness Gauge
    with col1:

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=prediction,
            title={'text': "Brightness Level"},
            gauge={
                'axis': {'range': [0, 1]},
                'bar': {'color': "green"},
                'steps': [
                    {'range': [0, 0.4], 'color': "lightgray"},
                    {'range': [0.4, 0.7], 'color': "yellow"},
                    {'range': [0.7, 1], 'color': "green"},
                ],
            }
        ))

        st.plotly_chart(fig, use_container_width=True)

    # Battery Chart
    with col2:

        battery_fig = go.Figure(go.Bar(
            x=["Battery Level"],
            y=[battery],
            marker_color="green"
        ))

        battery_fig.update_layout(
            title="Battery Status",
            yaxis=dict(range=[0,2])
        )

        st.plotly_chart(battery_fig, use_container_width=True)

    st.markdown("---")

    # ----------------------------------------------------
    # DECISION PANEL
    # ----------------------------------------------------
    if prediction is not None:
        st.markdown("## 🤖 Lighting Decision")

        if prediction >= 0.8:
            st.success("🔆 High brightness recommended due to high traffic and good battery level.")
        elif prediction >= 0.5:
            st.info("💡 Moderate brightness is sufficient.")
        else:
            st.warning("🌙 Low brightness applied to conserve battery.")
    else:
        st.warning("No prediction made to determine lighting decision.")