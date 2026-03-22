def detect_anomalies(rides_df):
    anomalies = []

    # HIGH FARE
    high_fare = rides_df[rides_df["fare_amount"] > 500]

    for _, row in high_fare.iterrows():
        anomalies.append({
            "ride_id": row["ride_id"],
            "driver_id": row["driver_id"],
            "reason": "HIGH_FARE",
            "fare_amount": row["fare_amount"],
            "ride_time": row["ride_time"],
            "time_diff_minutes": None
        })

    # RAPID RIDES
    rides_df = rides_df.sort_values(by=["driver_id", "ride_time"])
    rides_df["prev_time"] = rides_df.groupby("driver_id")["ride_time"].shift(1)

    rides_df["time_diff"] = (
        (rides_df["ride_time"] - rides_df["prev_time"])
        .dt.total_seconds() / 60
    )

    rapid = rides_df[rides_df["time_diff"] <= 2]

    for _, row in rapid.iterrows():
        anomalies.append({
            "ride_id": row["ride_id"],
            "driver_id": row["driver_id"],
            "reason": "RAPID_RIDES",
            "fare_amount": row["fare_amount"],
            "ride_time": row["ride_time"],
            "time_diff_minutes": row["time_diff"]
        })

    return anomalies
