from loader import load_drivers, load_rides
from validator import validate_drivers, validate_rides
from anomaly_engine import detect_anomalies
from performance_engine import calculate_driver_performance
from logger import setup_logger

import pandas as pd
import logging


def main():
    setup_logger()
    logging.info("🚀 Ride Engine Started")

    try:
        drivers = load_drivers("../data/drivers.csv")
        rides = load_rides("../data/rides.csv")
        logging.info("Data loaded successfully")

        valid_drivers = validate_drivers(drivers)
        valid_driver_ids = valid_drivers["driver_id"].tolist()
        logging.info(f"Valid drivers: {len(valid_driver_ids)}")

        valid_rides = validate_rides(rides, valid_driver_ids)
        logging.info(f"Valid rides: {len(valid_rides)}")

        anomalies = detect_anomalies(valid_rides)
        anomaly_df = pd.DataFrame(anomalies)

        performance = calculate_driver_performance(valid_rides)

        performance.to_csv("../outputs/driver_performance.csv", index=False)
        anomaly_df.to_csv("../outputs/anomaly_report.csv", index=False)

        logging.info("Outputs saved successfully ✅")

    except Exception as e:
        logging.error(f"Error occurred: {e}", exc_info=True)


if __name__ == "__main__":
    main()
