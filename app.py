import streamlit as st
import pandas as pd
import random

st.title("$ Ride Booking System")

#  Load data
df = pd.read_csv("outputs/driver_performance.csv")

#  Ensure required columns exist
if "risk_score" not in df.columns:
    df["risk_score"] = (
        df.get("high_fare_rides", 0) * 20 +
        df.get("rapid_ride_flags", 0) * 30
    )

#  Display drivers
st.subheader("Available Drivers")
st.dataframe(df)

#  Filters
st.sidebar.header("Filters")
show_low_risk = st.sidebar.checkbox("Low Risk Drivers Only")

if show_low_risk:
    df = df[df["category"] != "HIGH_RISK"]

#  Select driver
driver_id = st.selectbox("Select Driver", df["driver_id"])
driver = df[df["driver_id"] == driver_id].iloc[0]

#  Booking inputs
st.subheader("Book a Ride")
pickup = st.text_input("Pickup Location")
drop = st.text_input("Drop Location")
distance = st.number_input("Distance (km)", min_value=1.0, step=0.5)

#  Fare Estimation (IMPROVED)
if st.button("Estimate Fare"):
    base_fare = 50

    # Avoid division error
    if driver["avg_fare"] > 0:
        per_km_rate = driver["avg_fare"] / 5
    else:
        per_km_rate = 10

    fare = base_fare + (distance * per_km_rate)

    # Optional surge pricing
    if driver["risk_score"] > 50:
        fare *= 1.2

    st.success(f"Estimated Fare: ₹{round(fare, 2)}")

#  Recommendation System
df["score"] = (df["total_earnings"] * 0.3) - (df["risk_score"] * 0.7)
best_driver = df.sort_values(by="score", ascending=False).iloc[0]

st.info(f"!! Recommended Driver: {best_driver['driver_id']}")
