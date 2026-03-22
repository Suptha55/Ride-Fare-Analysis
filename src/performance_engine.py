def calculate_driver_performance(rides_df):
    performance = rides_df.groupby("driver_id").agg(
        total_rides=("ride_id", "count"),
        total_earnings=("fare_amount", "sum"),
        avg_fare=("fare_amount", "mean"),
        max_fare=("fare_amount", "max"),
        min_fare=("fare_amount", "min"),
        first_ride_time=("ride_time", "min"),
        last_ride_time=("ride_time", "max")
    ).reset_index()

    # High fare count
    high_fare_counts = rides_df[rides_df["fare_amount"] > 500] \
        .groupby("driver_id").size().reset_index(name="high_fare_rides")

    # Rapid ride count
    rides_df = rides_df.sort_values(by=["driver_id", "ride_time"])
    rides_df["prev_time"] = rides_df.groupby("driver_id")["ride_time"].shift(1)
    rides_df["time_diff"] = (
        (rides_df["ride_time"] - rides_df["prev_time"])
        .dt.total_seconds() / 60
    )

    rapid_counts = rides_df[rides_df["time_diff"] <= 2] \
        .groupby("driver_id").size().reset_index(name="rapid_ride_flags")

    # Merge all
    performance = performance.merge(high_fare_counts, on="driver_id", how="left")
    performance = performance.merge(rapid_counts, on="driver_id", how="left")

    performance["high_fare_rides"] = performance["high_fare_rides"].fillna(0)
    performance["rapid_ride_flags"] = performance["rapid_ride_flags"].fillna(0)

    return performance
