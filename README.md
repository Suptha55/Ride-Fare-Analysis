# Ride Fare Analytics & Driver Performance Engine

## Overview
This project processes ride and driver data to:
- Validate records
- Detect anomalies
- Analyze driver performance
- Provide a passenger-facing booking interface

It simulates a real-world ride analytics and recommendation system.

---

## Features

### Data Processing
- Load drivers and rides data using pandas
- Validate drivers (only ACTIVE drivers considered)
- Filter invalid rides:
  - Invalid driver IDs
  - BLOCKED drivers
  - Negative or zero fares
  - Invalid timestamps
  - Non-completed rides

### Anomaly Detection
- High Fare Detection (fare > 500)
- Rapid Ride Detection (multiple rides within 2 minutes)

### Driver Performance Metrics
- Total rides
- Total earnings
- Average fare
- Max and Min fare
- First and Last ride timestamps
- High fare ride count
- Rapid ride flags

### Advanced Features
- Risk Score Calculation
- Driver Ranking
- Driver Categorization:
  - HIGH_RISK
  - TOP_DRIVER
  - NORMAL

### Web Application (Streamlit)
- View drivers
- Filter low-risk drivers
- Book rides
- Estimate fares (distance-based)
- Recommended driver selection

---

## Key Logic

### Risk Score
risk_score = (high_fare_rides * 20) + (rapid_ride_flags * 30)

### Driver Categorization
if risk_score >= 30:
    HIGH_RISK
elif total_earnings > 500:
    TOP_DRIVER
else:
    NORMAL

### Recommendation Score
score = (total_earnings * 0.3) - (risk_score * 0.7)

---

## Project Structure

ride_engine/
│
├── data/
│   ├── drivers.csv
│   ├── rides.csv
│
├── src/
│   ├── loader.py
│   ├── validator.py
│   ├── anomaly_engine.py
│   ├── performance_engine.py
│   ├── main.py
│   ├── logger.py
│
├── outputs/
│   ├── driver_performance.csv
│   ├── anomaly_report.csv
│
├── tests/
│   ├── test_engine.py
│
├── logs/
│   ├── app.log
│
├── app.py
├── README.md
├── .gitignore

---

Install dependencies
pip install pandas streamlit

---

## Running the Project

Run data pipeline
cd src
python main.py

This generates:
- outputs/driver_performance.csv
- outputs/anomaly_report.csv

Run web app
python -m streamlit run app.py

Open in browser:
http://localhost:8501

Run unit tests
python -m unittest discover -s tests

---

## Outputs

driver_performance.csv
Contains driver metrics, risk score, rank, and category

anomaly_report.csv
Contains ride-level anomalies and reasons

---

## Unit Tests

- test_invalid_driver_rejected
- test_blocked_driver_rejected
- test_negative_fare_ignored
- test_high_fare_flag
- test_rapid_rides_flag
- test_driver_earnings_calculation
- test_risk_score_calculation
- test_driver_ranking
- test_high_risk_category
- test_top_driver_category
- test_normal_category

---

## Logging

Logs are stored in logs/app.log

Tracks:
- Data loading
- Validation
- Anomaly detection
- Errors

---

## Future Enhancements

- Real-time ride tracking
- Map integration
- Driver ratings system
- Advanced pricing (surge, demand-based)
- Dashboard visualizations

---

## Summary

This project demonstrates:
- Data processing and validation
- Anomaly detection techniques
- Business logic implementation
- Driver scoring and recommendation system
- Basic full-stack application using Streamlit
