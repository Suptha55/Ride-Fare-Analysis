import unittest
import pandas as pd

from src.validator import validate_drivers, validate_rides
from src.anomaly_engine import detect_anomalies
from src.performance_engine import calculate_driver_performance


class TestRideEngine(unittest.TestCase):

    def test_invalid_driver_rejected(self):
        rides = pd.DataFrame({
            "driver_id": [1, 2],
            "fare_amount": [100, 200],
            "ride_status": ["COMPLETED", "COMPLETED"],
            "ride_time": ["2024-01-01", "2024-01-01"]
        })

        result = validate_rides(rides, [1])
        self.assertEqual(result["driver_id"].tolist(), [1])

    def test_blocked_driver_rejected(self):
        drivers = pd.DataFrame({
            "driver_id": [1, 2],
            "status": ["ACTIVE", "BLOCKED"]
        })

        result = validate_drivers(drivers)
        self.assertEqual(result["driver_id"].tolist(), [1])

    def test_negative_fare_ignored(self):
        rides = pd.DataFrame({
            "driver_id": [1],
            "fare_amount": [-100],
            "ride_status": ["COMPLETED"],
            "ride_time": ["2024-01-01"]
        })

        result = validate_rides(rides, [1])
        self.assertTrue(result.empty)

    def test_high_fare_flag(self):
        rides = pd.DataFrame({
            "ride_id": [1],
            "driver_id": [1],
            "fare_amount": [600],
            "ride_status": ["COMPLETED"],
            "ride_time": ["2024-01-01"]
        })

        rides["ride_time"] = pd.to_datetime(rides["ride_time"])
        anomalies = detect_anomalies(rides)

        self.assertEqual(anomalies[0]["reason"], "HIGH_FARE")

    def test_rapid_rides_flag(self):
        rides = pd.DataFrame({
            "ride_id": [1, 2],
            "driver_id": [1, 1],
            "fare_amount": [100, 120],
            "ride_status": ["COMPLETED", "COMPLETED"],
            "ride_time": ["2024-01-01 10:00:00", "2024-01-01 10:01:00"]
        })

        rides["ride_time"] = pd.to_datetime(rides["ride_time"])
        anomalies = detect_anomalies(rides)

        reasons = [a["reason"] for a in anomalies]
        self.assertIn("RAPID_RIDES", reasons)

    def test_driver_earnings_calculation(self):
        rides = pd.DataFrame({
            "driver_id": [1, 1],
            "ride_id": [1, 2],
            "fare_amount": [100, 200]
        })

        result = calculate_driver_performance(rides)
        self.assertEqual(result["total_earnings"].iloc[0], 300)


if __name__ == "__main__":
    unittest.main()
