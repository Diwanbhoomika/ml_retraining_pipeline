# scripts/check_new_data.py

import os
import pandas as pd

def check_data_exists():
    data_path = '/opt/airflow/data/new_data.csv'
    model_path = '/opt/airflow/model/model.pkl'

    if not os.path.exists(data_path):
        raise ValueError("Data file not found!")

    if not os.path.exists(model_path):
        print("No existing model found. Proceeding with training.")
        return True

    data_time = os.path.getmtime(data_path)
    model_time = os.path.getmtime(model_path)

    if data_time > model_time:
        print("New data is newer than model. Retraining required.")
        return True
    else:
        raise ValueError("Data has not changed. Skipping retraining.")
