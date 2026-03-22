def calculate_driver_performance(rides_df):

    
    agg_dict = {
        "ride_id": ("ride_id", "count"),
        "fare_amount": [
            ("total_earnings", "sum"),
            ("avg_fare", "mean"),
            ("max_fare", "max"),
            ("min_fare", "min")
        ]
    }

    
    performance = rides_df.groupby("driver_id").agg(
        total_rides=("ride_id", "count"),
        total_earnings=("fare_amount", "sum"),
        avg_fare=("fare_amount", "mean"),
        max_fare=("fare_amount", "max"),
        min_fare=("fare_amount", "min")
    ).reset_index()

    
    if "ride_time" in rides_df.columns:
        time_stats = rides_df.groupby("driver_id").agg(
            first_ride_time=("ride_time", "min"),
            last_ride_time=("ride_time", "max")
        ).reset_index()

        performance = performance.merge(time_stats, on="driver_id", how="left")

   
    if "fare_amount" in rides_df.columns:
        high_fare_counts = rides_df[rides_df["fare_amount"] > 500] \
            .groupby("driver_id").size().reset_index(name="high_fare_rides")

        performance = performance.merge(high_fare_counts, on="driver_id", how="left")

   
    if "ride_time" in rides_df.columns:
        temp_df = rides_df.sort_values(by=["driver_id", "ride_time"]).copy()

        temp_df["prev_time"] = temp_df.groupby("driver_id")["ride_time"].shift(1)
        temp_df["time_diff"] = (
            (temp_df["ride_time"] - temp_df["prev_time"])
            .dt.total_seconds() / 60
        )

        rapid_counts = temp_df[temp_df["time_diff"] <= 2] \
            .groupby("driver_id").size().reset_index(name="rapid_ride_flags")

        performance = performance.merge(rapid_counts, on="driver_id", how="left")

    
    if "high_fare_rides" in performance.columns:
     performance["high_fare_rides"] = performance["high_fare_rides"].fillna(0)
    else:
     performance["high_fare_rides"] = 0

    if "rapid_ride_flags" in performance.columns:
     performance["rapid_ride_flags"] = performance["rapid_ride_flags"].fillna(0)
    else:
     performance["rapid_ride_flags"] = 0

    return performance
