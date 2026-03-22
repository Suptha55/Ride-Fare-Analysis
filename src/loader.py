import pandas as pd
import logging

def load_drivers(path):
    logging.info("Loading drivers data")
    return pd.read_csv(path)

def load_rides(path):
    logging.info("Loading rides data")
    return pd.read_csv(path)
