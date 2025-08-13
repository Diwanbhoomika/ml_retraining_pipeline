import requests
from requests.auth import HTTPBasicAuth

def trigger_airflow_dag():
    url = "http://localhost:8081/api/v1/dags/ml_retrain_pipeline/dagRuns"

    response = requests.post(
        url,
        auth=HTTPBasicAuth("admin", "admin"),  
        json={"conf": {}}
    )

    if response.status_code == 200:
        print("DAG triggered successfully!")
    else:
        print("Failed to trigger DAG:", response.text)
