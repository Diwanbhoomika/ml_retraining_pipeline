# dags/ml_retrain_dag.py

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from train_model import train_model
from check_new_data import check_data_exists

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 1, 1),
    'retries': 1
}

def skip_if_no_data():
    if not check_data_exists():
        raise ValueError("Data has not changed. Skipping retraining.")

with DAG('ml_retrain_pipeline',
         default_args=default_args,
         schedule_interval='*/5 * * * *', 
         catchup=False) as dag:

    check_data = PythonOperator(
        task_id='check_new_data',
        python_callable=skip_if_no_data
    )

    retrain_model = PythonOperator(
        task_id='train_model',
        python_callable=train_model
    )

    check_data >> retrain_model
