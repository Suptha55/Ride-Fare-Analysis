def calculate_driver_performance(rides_df):

    # Base aggregation
    performance = rides_df.groupby("driver_id").agg(
        total_rides=("ride_id", "count"),
        total_earnings=("fare_amount", "sum"),
        avg_fare=("fare_amount", "mean"),
        max_fare=("fare_amount", "max"),
        min_fare=("fare_amount", "min")
    ).reset_index()

    # Time-based stats
    if "ride_time" in rides_df.columns:
        time_stats = rides_df.groupby("driver_id").agg(
            first_ride_time=("ride_time", "min"),
            last_ride_time=("ride_time", "max")
        ).reset_index()

        performance = performance.merge(time_stats, on="driver_id", how="left")

    # High fare count
    if "fare_amount" in rides_df.columns:
        high_fare_counts = (
            rides_df[rides_df["fare_amount"] > 500]
            .groupby("driver_id")
            .size()
            .reset_index(name="high_fare_rides")
        )

        performance = performance.merge(high_fare_counts, on="driver_id", how="left")

    # Rapid ride detection
    if "ride_time" in rides_df.columns:
        temp_df = rides_df.sort_values(by=["driver_id", "ride_time"]).copy()

        temp_df["prev_time"] = temp_df.groupby("driver_id")["ride_time"].shift(1)
        temp_df["time_diff"] = (
            (temp_df["ride_time"] - temp_df["prev_time"])
            .dt.total_seconds() / 60
        )

        rapid_counts = (
            temp_df[temp_df["time_diff"] <= 2]
            .groupby("driver_id")
            .size()
            .reset_index(name="rapid_ride_flags")
        )

        performance = performance.merge(rapid_counts, on="driver_id", how="left")

    # Fill missing values safely
    if "high_fare_rides" in performance.columns:
        performance["high_fare_rides"] = performance["high_fare_rides"].fillna(0)
    else:
        performance["high_fare_rides"] = 0

    if "rapid_ride_flags" in performance.columns:
        performance["rapid_ride_flags"] = performance["rapid_ride_flags"].fillna(0)
    else:
        performance["rapid_ride_flags"] = 0

    # Risk Score
    performance["risk_score"] = (
        performance["high_fare_rides"] * 20 +
        performance["rapid_ride_flags"] * 30
    )

    # Ranking (based on earnings)
    performance["rank"] = performance["total_earnings"] \
        .rank(method="dense", ascending=False)

    # Driver Category
    def classify_driver(row):
     if row["risk_score"] >= 30:
        return "HIGH_RISK"
     elif row["total_earnings"] > 500 and row["risk_score"] < 20:
        return "TOP_DRIVER"
     else:
        return "NORMAL"


    performance["category"] = performance.apply(classify_driver, axis=1)

    return performance
