import pandas as pd
import logging

def validate_drivers(drivers_df):
    before = len(drivers_df)

    drivers_df = drivers_df.dropna(subset=["driver_id"])
    drivers_df = drivers_df[drivers_df["status"] == "ACTIVE"]

    after = len(drivers_df)
    logging.info(f"Drivers filtered: {before - after} removed")

    return drivers_df


def validate_rides(rides_df, valid_driver_ids):
    before = len(rides_df)

    rides_df = rides_df.dropna(subset=["driver_id"])

    rides_df = rides_df[
        (rides_df["driver_id"].isin(valid_driver_ids)) &
        (rides_df["fare_amount"] > 0) &
        (rides_df["ride_status"] == "COMPLETED")
    ]

    rides_df["ride_time"] = pd.to_datetime(rides_df["ride_time"], errors="coerce")
    rides_df = rides_df.dropna(subset=["ride_time"])

    after = len(rides_df)
    logging.info(f"Rides filtered: {before - after} removed")

    return rides_df
